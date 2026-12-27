"""Star Wars-style opening crawl for Sphinx and sphinx-revealjs."""

from __future__ import annotations

import math
import re
import unicodedata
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
LOGO_STYLES = {
    "display": "flex",
    "align_items": "center",
    "justify_content": "center",
    "width": "auto",
    "margin": "0",
}
HEIGHT_PATTERN = re.compile(r"\d+(\.\d+)?(px|em|rem|vh|svh|dvh|vw|%)")


class star_wars_intro(nodes.General, nodes.Element):
    """A ``<div>`` of the crawl. Other formats render only its children."""


def duration_option(argument: str) -> str:
    """Accept a positive number of seconds."""
    value = directives.unchanged_required(argument).strip()
    try:
        seconds = float(value)
    except ValueError:
        seconds = 0
    if not math.isfinite(seconds) or seconds <= 0:
        raise ValueError(f"must be a positive number of seconds: {value!r}")
    return f"{seconds:g}s"


def height_option(argument: str) -> str:
    """Accept a CSS length with a unit."""
    value = directives.unchanged_required(argument).strip()
    if not HEIGHT_PATTERN.fullmatch(value):
        raise ValueError(f"must be a CSS length such as 480px or 75vh: {value!r}")
    return value


def align_option(argument: str) -> str:
    """Accept a supported text alignment."""
    return directives.choice(argument, ("left", "center", "justify"))


def logo_font_size(text: str) -> str:
    """Return a size, relative to the crawl width, that fits the longest word."""

    def width(word: str) -> float:
        # Approximate widths in em: full-width characters and bold capitals.
        return sum(
            1 if unicodedata.east_asian_width(char) in "WF" else 0.7 for char in word
        )

    longest = max(width(word) for word in text.split())
    return f"{min(15, 90 / longest):.3g}cqw"


class StarWarsIntro(SphinxDirective):
    """The ``star-wars-intro`` directive."""

    has_content = True
    option_spec: ClassVar[dict[str, Any]] = {
        "intro-text": directives.unchanged_required,
        "logo": directives.unchanged_required,
        "logo-image": directives.uri,
        "episode": directives.unchanged_required,
        "subtitle": directives.unchanged_required,
        "duration": duration_option,
        "height": height_option,
        "align": align_option,
        "class": directives.class_option,
        "name": directives.unchanged,
    }

    def run(self) -> list[nodes.Node]:
        self.assert_has_content()
        root = self.div("star-wars-intro")
        if "height" in self.options:
            root["height"] = self.options["height"]
        root["classes"] += self.options.get("class", [])
        if "intro-text" in self.options:
            root += self.paragraph("intro-text", self.options["intro-text"])
        root += self.logo()
        root += self.main_content()
        self.add_name(root)
        return [root]

    def logo(self) -> list[nodes.Node]:
        """Build the logo from an image or text, if either is given."""
        text = self.options.get("logo", "")
        if "logo-image" in self.options:
            # A regular image node, so Sphinx resolves and copies the file.
            image = nodes.image(uri=self.options["logo-image"], alt=text)
            self.set_source_info(image)
            logo = self.div("main-logo", inset="0 19%", **LOGO_STYLES)
            logo += image
        elif text:
            size = logo_font_size(text)
            logo = self.div("main-logo", inset="0", font_size=size, **LOGO_STYLES)
            logo += self.paragraph("logo-text", text)
        else:
            return []
        return [logo]

    def main_content(self) -> nodes.Element:
        """Build the scrolling part: the heading and the body."""
        title = self.div(
            "title-content", animation_duration=self.options.get("duration")
        )
        header = [self.options[k] for k in ("episode", "subtitle") if k in self.options]
        if header:
            title += self.paragraph("content-header", *header)
        body = self.div("content-body")
        self.state.nested_parse(self.content, self.content_offset, body)
        title += body
        main = self.div("main-content", text_align=self.options.get("align"))
        main += title
        return main

    def div(self, class_name: str, **styles: str | None) -> star_wars_intro:
        """Build a ``<div>`` with an inline style for each value that is given."""
        node = star_wars_intro(classes=[class_name])
        self.set_source_info(node)
        style = "; ".join(
            f"{name.replace('_', '-')}: {value}"
            for name, value in styles.items()
            if value
        )
        if style:
            node["style"] = style
        return node

    def paragraph(self, class_name: str, *lines: str) -> nodes.paragraph:
        """Build a paragraph with a line break between the lines."""
        node = nodes.paragraph("\n".join(lines), classes=[class_name])
        self.set_source_info(node)
        for i, line in enumerate(lines):
            if i:
                node += nodes.raw("", "<br />", format="html")
                node += nodes.Text("\n")
            node += nodes.Text(line)
        return node


def is_revealjs(builder: Any) -> bool:
    return hasattr(builder, "revealjs_context")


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
        if "main-logo" in node["classes"] and isinstance(node[0], nodes.paragraph):
            # Themes add margins to <p>, so write the text directly.
            self.body.append(f"{self.encode(node.astext())}</div>\n")
            raise nodes.SkipNode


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
    """Load the stylesheet only on pages that contain a crawl."""
    if doctree is None or app.builder.name == "epub":
        return
    if next(iter(doctree.findall(star_wars_intro)), None) is None:
        return
    url = app.config.starwarsintro_css_url
    if is_revealjs(app.builder):
        # sphinx-revealjs copies the stylesheet list before Sphinx resets it for
        # the next page, so app.add_css_file() would leak into later pages.
        if "://" not in url and not url.startswith("/"):
            url = f"_static/{url}"
        context["css_files"].append(url)
    else:
        app.add_css_file(url, priority=900)


def setup(app: Sphinx) -> dict[str, Any]:
    app.require_sphinx("7.0")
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
        "env_version": 1,
        "parallel_read_safe": True,
        "parallel_write_safe": True,
    }
