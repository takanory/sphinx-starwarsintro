"""Star Wars-style opening crawl for Sphinx and sphinx-revealjs."""

from __future__ import annotations

import posixpath
from pathlib import Path
from typing import TYPE_CHECKING, Any, ClassVar

from docutils import nodes
from docutils.parsers.rst import directives
from sphinx.util.docutils import SphinxDirective

if TYPE_CHECKING:
    from sphinx.application import Sphinx

__version__ = "0.1.1"

DEFAULT_CSS_URL = (
    "https://cdn.jsdelivr.net/npm/"
    "@goboldlyforward/starwarsintro@1.1.0/starwarsintro.css"
)
CSS_FILE = "sphinx-starwarsintro.css"  # In the static directory.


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
        "lang": directives.unchanged_required,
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
            root["style"] = f"height: {self.options['height']}"
        if "lang" in self.options:
            root["lang"] = self.options["lang"]
        if "intro-text" in self.options:
            text = self.options["intro-text"]
            intro = nodes.paragraph(text, text, classes=["intro-text"])
            self.set_source_info(intro)
            root += intro
        root += self.logo()
        root += self.main_content()
        self.add_name(root)
        return [root]

    def logo(self) -> list[nodes.Node]:
        """Build the logo from an image or text, if either is given."""
        text = self.options.get("logo", "")
        logo = star_wars_intro(classes=["main-logo"])
        if "logo-image" in self.options:
            # A regular image node, so Sphinx resolves and copies the file.
            content = nodes.image(uri=self.options["logo-image"], alt=text)
        elif text:
            content = nodes.paragraph(text, text)
            # Shrink the text until its longest word fits, at 1em per character.
            size = min(15, 90 / max(map(len, text.split())))
            logo["style"] = f"font-size: {size:.3g}cqw"
        else:
            return []
        self.set_source_info(content)
        logo += content
        return [logo]

    def main_content(self) -> nodes.Element:
        """Build the scrolling part: the heading and the body."""
        title = star_wars_intro(classes=["title-content"])
        if "duration" in self.options:
            title["style"] = f"animation-duration: {self.options['duration']}s"
        lines = [self.options[k] for k in ("episode", "subtitle") if k in self.options]
        if lines:
            title += self.header(lines)
        body = star_wars_intro(classes=["content-body"])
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


def visit_div(self: Any, node: star_wars_intro) -> None:
    # EPUB shares the HTML visitors, but readers cannot be relied on to animate.
    if self.builder.name != "epub":
        attrs = {key: node[key] for key in ("lang", "style") if key in node}
        self.body.append(self.starttag(node, "div", **attrs))


def depart_div(self: Any, node: star_wars_intro) -> None:
    if self.builder.name != "epub":
        self.body.append("</div>\n")


def pass_through(self: Any, node: star_wars_intro) -> None:
    """Render only the children."""


def add_static_path(app: Sphinx) -> None:
    """Have the stylesheet copied. sphinx-revealjs also uses this setting."""
    if app.builder.name != "epub":
        app.config.html_static_path.append(str(Path(__file__).parent / "static"))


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
    # CSS_FILE comes last to override the rules of starwarsintro.css.
    for file in (app.config.starwarsintro_css_url, CSS_FILE):
        if app.builder.name in ("revealjs", "dirrevealjs"):
            # sphinx-revealjs copies the stylesheet list before Sphinx resets it for
            # the next page, so app.add_css_file() would leak into later pages.
            url = file if "://" in file else posixpath.join("_static", file)
            context["css_files"].append(url)
        else:
            app.add_css_file(file, priority=900)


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
    app.connect("builder-inited", add_static_path)
    app.connect("html-page-context", add_css)
    return {
        "version": __version__,
        "parallel_read_safe": True,
        "parallel_write_safe": True,
    }
