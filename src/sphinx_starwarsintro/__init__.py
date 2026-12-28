"""Star Wars-style opening crawl for Sphinx and sphinx-revealjs."""

from __future__ import annotations

import posixpath
from typing import TYPE_CHECKING, Any, ClassVar

from docutils import nodes
from docutils.parsers.rst import directives
from sphinx.util.docutils import SphinxDirective

if TYPE_CHECKING:
    from sphinx.application import Sphinx

__version__ = "0.1.0"

DEFAULT_CSS_URL = (
    "https://cdn.jsdelivr.net/npm/"
    "@goboldlyforward/starwarsintro@1.1.0/starwarsintro.css"
)
DEFAULT_HEIGHT = "480px"
DEFAULT_SLIDE_HEIGHT = "700px"  # The default slide height of sphinx-revealjs.
# Center the logo in the crawl. starwarsintro.css sizes and places it by the
# surrounding text and the window, so it overflows in slides and narrow pages.
LOGO_STYLE = (
    "display: flex; align-items: center; justify-content: center; "
    "width: auto; margin: 0"
)
# Center the introductory text in the crawl and size it by the width, so "A long
# time ago in a galaxy far," fits on a line. starwarsintro.css doubles the size.
INTRO_STYLE = (
    "position: absolute; inset: 0 14.5%; font-size: 2.5cqw; "
    "display: flex; align-items: center; justify-content: center"
)
# starwarsintro.css centers the lines. A style attribute cannot be set on the <p>.
INTRO_CSS = ".star-wars-intro > div > p.intro-text { text-align: left }"
# Leave a blank line between the heading and the body.
BODY_STYLE = "margin-top: 1lh"
SLIDE_CSS = """
/* Start the crawl when its slide is shown. Reveal.js prepares slides in advance. */
.reveal section:not(.present) .star-wars-intro * { animation: none }
/* Extend the stars beyond the slide to the whole screen, behind the slide title. */
.reveal .star-wars-intro { overflow: visible; z-index: -1 }
.reveal .star-wars-intro::before {
  content: ""; position: absolute; inset: -200% -100%;
  background: inherit; background-size: auto;
}
.reveal section:has(> .star-wars-intro) { color: #fff; --r-heading-color: #fff }
/* Let the text enter from the bottom of the screen, not of the slide. */
.reveal .star-wars-intro .main-content {
  bottom: calc((100% - var(--viewport-height) / var(--slide-scale)) / 2);
}
"""


class star_wars_intro(nodes.General, nodes.Element):
    """A ``<div>`` of the crawl. Other formats render only its children."""


class StarWarsIntro(SphinxDirective):
    """The ``star-wars-intro`` directive."""

    has_content = True
    option_spec: ClassVar[dict[str, Any]] = {
        "intro-text": directives.unchanged_required,
        "logo": directives.unchanged_required,
        "logo-image": directives.uri,
        "episode": directives.unchanged_required,
        "subtitle": directives.unchanged_required,
        "duration": directives.positive_int,
        "height": directives.length_or_percentage_or_unitless,
        "align": lambda arg: directives.choice(arg, ("left", "center", "justify")),
        "class": directives.class_option,
        "name": directives.unchanged,
    }

    def run(self) -> list[nodes.Node]:
        self.assert_has_content()
        root = star_wars_intro(
            classes=["star-wars-intro", *self.options.get("class", [])]
        )
        self.set_source_info(root)
        if "height" in self.options:
            root["height"] = self.options["height"]
        if "intro-text" in self.options:
            text = self.options["intro-text"]
            intro = nodes.paragraph(text, text, classes=["intro-text"])
            self.set_source_info(intro)
            root += star_wars_intro("", intro, style=INTRO_STYLE)
        root += self.logo()
        root += self.main_content()
        self.add_name(root)
        return [root]

    def logo(self) -> list[nodes.Node]:
        """Build the logo from an image or text, if either is given."""
        text = self.options.get("logo", "")
        if "logo-image" in self.options:
            # A regular image node, so Sphinx resolves and copies the file.
            content = nodes.image(uri=self.options["logo-image"], alt=text)
            style = f"inset: 0 19%; {LOGO_STYLE}"
        elif text:
            content = nodes.paragraph(text, text)
            # Shrink the text until its longest word fits, at 1em per character.
            size = min(15, 90 / max(map(len, text.split())))
            style = f"inset: 0; font-size: {size:.3g}cqw; {LOGO_STYLE}"
        else:
            return []
        self.set_source_info(content)
        return [star_wars_intro("", content, classes=["main-logo"], style=style)]

    def main_content(self) -> nodes.Element:
        """Build the scrolling part: the heading and the body."""
        title = star_wars_intro(classes=["title-content"])
        if "duration" in self.options:
            title["style"] = f"animation-duration: {self.options['duration']}s"
        lines = [self.options[k] for k in ("episode", "subtitle") if k in self.options]
        if lines:
            title += self.header(lines)
        body = star_wars_intro(classes=["content-body"])
        if lines:
            body["style"] = BODY_STYLE
        self.state.nested_parse(self.content, self.content_offset, body)
        title += body
        main = star_wars_intro("", title, classes=["main-content"])
        if "align" in self.options:
            main["style"] = f"text-align: {self.options['align']}"
        return main

    def header(self, lines: list[str]) -> nodes.line_block:
        """Build the heading, which keeps its lines in every output format."""
        block = nodes.line_block(classes=["content-header"])
        for text in lines:
            line = nodes.line(text, text)
            self.set_source_info(line)
            block += line
        return block


def is_revealjs(builder: Any) -> bool:
    return builder.name in ("revealjs", "dirrevealjs")


def visit_div(self: Any, node: star_wars_intro) -> None:
    # EPUB shares the HTML visitors, but readers cannot be relied on to animate.
    if self.builder.name != "epub":
        style = node.get("style")
        if "star-wars-intro" in node["classes"]:
            # Chosen here because builders share the parsed document.
            slide = is_revealjs(self.builder)
            default = DEFAULT_SLIDE_HEIGHT if slide else DEFAULT_HEIGHT
            # The container makes cqw units relative to the width of the crawl.
            style = (
                f"container-type: inline-size; height: {node.get('height', default)}"
            )
        attrs = {"style": style} if style else {}
        self.body.append(self.starttag(node, "div", **attrs))


def depart_div(self: Any, node: star_wars_intro) -> None:
    if self.builder.name != "epub":
        self.body.append("</div>\n")


def pass_through(self: Any, node: star_wars_intro) -> None:
    """Render only the children."""


def add_css(
    app: Sphinx,
    pagename: str,
    templatename: str,
    context: dict[str, Any],
    doctree: nodes.document | None,
) -> None:
    """Load the styles only on pages that contain a crawl."""
    if doctree is None or app.builder.name == "epub":
        return
    if not any(doctree.findall(star_wars_intro)):
        return
    context["metatags"] += f"<style>{INTRO_CSS}</style>"
    url = app.config.starwarsintro_css_url
    if is_revealjs(app.builder):
        # sphinx-revealjs copies the stylesheet list before Sphinx resets it for
        # the next page, so app.add_css_file() would leak into later pages.
        if "://" not in url:
            url = posixpath.join("_static", url)
        context["css_files"].append(url)
        context["metatags"] += f"<style>{SLIDE_CSS}</style>"
    else:
        app.add_css_file(url, priority=900)


def setup(app: Sphinx) -> dict[str, Any]:
    app.add_config_value("starwarsintro_css_url", DEFAULT_CSS_URL, "html")
    app.add_node(
        star_wars_intro,
        html=(visit_div, depart_div),
        latex=(pass_through, pass_through),
        text=(pass_through, pass_through),
        man=(pass_through, pass_through),
        texinfo=(pass_through, pass_through),
    )
    app.add_directive("star-wars-intro", StarWarsIntro)
    app.connect("html-page-context", add_css)
    return {
        "version": __version__,
        "parallel_read_safe": True,
        "parallel_write_safe": True,
    }
