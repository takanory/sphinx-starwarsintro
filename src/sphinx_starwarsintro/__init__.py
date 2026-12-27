"""Star Wars-style opening crawl for Sphinx and sphinx-revealjs."""

from __future__ import annotations

import math
import re
from typing import TYPE_CHECKING, Any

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
HEIGHT_PATTERN = re.compile(r"\d+(\.\d+)?(px|em|rem|vh|svh|dvh|vw|%)")


class star_wars_intro(nodes.General, nodes.Element):
    """The whole crawl."""


class star_wars_intro_part(nodes.General, nodes.Element):
    """A ``<div>`` inside the crawl. Other formats render only its children."""


def duration_option(argument: str) -> str:
    """Accept a positive number of seconds."""
    value = directives.unchanged_required(argument).strip()
    try:
        seconds = float(value)
    except ValueError:
        seconds = 0
    if not math.isfinite(seconds) or seconds <= 0:
        raise ValueError(f"must be a positive number of seconds: {value!r}")
    return f"{seconds:g}"


def height_option(argument: str) -> str:
    """Accept a CSS length with a unit."""
    value = directives.unchanged_required(argument).strip()
    if not HEIGHT_PATTERN.fullmatch(value):
        raise ValueError(f"must be a CSS length such as 480px or 75vh: {value!r}")
    return value


def align_option(argument: str) -> str:
    return directives.choice(argument, ("left", "center", "justify"))


class StarWarsIntro(SphinxDirective):
    """The ``star-wars-intro`` directive."""

    has_content = True
    option_spec = {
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
        root = star_wars_intro()
        self.set_source_info(root)
        if "height" in self.options:
            root["style"] = f"height: {self.options['height']}"

        if "intro-text" in self.options:
            root += self.paragraph("intro-text", self.options["intro-text"])

        logo = self.logo()
        if logo is not None:
            root += star_wars_intro_part("", logo, classes=["main-logo"])

        root["classes"] += self.options.get("class", [])

        title = star_wars_intro_part(classes=["title-content"])
        if "duration" in self.options:
            title["style"] = f"animation-duration: {self.options['duration']}s"
        header = [self.options[k] for k in ("episode", "subtitle") if k in self.options]
        if header:
            title += self.paragraph("content-header", *header)
        body = star_wars_intro_part(classes=["content-body"])
        self.state.nested_parse(self.content, self.content_offset, body)
        title += body
        main = star_wars_intro_part("", title, classes=["main-content"])
        if "align" in self.options:
            main["style"] = f"text-align: {self.options['align']}"
        root += main

        self.add_name(root)
        return [root]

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

    def logo(self) -> nodes.Node | None:
        text = self.options.get("logo")
        if "logo-image" in self.options:
            # A regular image node, so Sphinx resolves and copies the file.
            image = nodes.image(uri=self.options["logo-image"], alt=text or "")
            self.set_source_info(image)
            return image
        if text:
            return self.paragraph("logo-text", text)
        return None


def is_animated(translator: Any) -> bool:
    # EPUB shares the HTML visitors, but readers cannot be relied on to animate.
    return translator.builder.name != "epub"


def visit_div(self: Any, node: nodes.Element) -> None:
    if is_animated(self):
        attrs = {"style": node["style"]} if "style" in node else {}
        if isinstance(node, star_wars_intro):
            attrs["CLASS"] = "star-wars-intro"
        self.body.append(self.starttag(node, "div", **attrs))


def depart_div(self: Any, node: nodes.Element) -> None:
    if is_animated(self):
        self.body.append("</div>\n")


def pass_through(self: Any, node: nodes.Element) -> None:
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
    if hasattr(app.builder, "revealjs_context"):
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
    others = {
        name: (pass_through, pass_through)
        for name in ("latex", "text", "man", "texinfo")
    }
    app.add_node(star_wars_intro, html=(visit_div, depart_div), **others)
    app.add_node(star_wars_intro_part, html=(visit_div, depart_div), **others)
    app.add_directive("star-wars-intro", StarWarsIntro)
    app.connect("html-page-context", add_css)
    return {
        "version": __version__,
        "env_version": 1,
        "parallel_read_safe": True,
        "parallel_write_safe": True,
    }
