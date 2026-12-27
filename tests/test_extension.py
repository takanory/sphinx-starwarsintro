from __future__ import annotations

import re

import pytest
from sphinx.testing.util import SphinxTestApp

import sphinx_starwarsintro as swi

FULL = """\
Title
=====

.. star-wars-intro::
   :intro-text: A long time ago
   :logo: SPHINX
   :logo-image: logo.png
   :episode: Episode IV
   :subtitle: A <New> Release
   :duration: 60
   :height: 75vh
   :align: left
   :class: extra
   :name: opening

   It is a period of **documentation**.
"""
MINIMAL = "Title\n=====\n\n.. star-wars-intro::\n\n   Story.\n"
HTML_BUILDERS = ["html", "dirhtml", "singlehtml", "revealjs", "dirrevealjs"]


@pytest.fixture
def build(tmp_path):
    def _build(source, builder="html", **config):
        src = tmp_path / "src"
        src.mkdir()
        (src / "conf.py").write_text(
            "extensions = ['sphinx_revealjs', 'sphinx_starwarsintro']\n"
        )
        (src / "index.rst").write_text(source + "\n.. toctree::\n\n   plain\n")
        (src / "plain.rst").write_text("Plain\n=====\n\nNo crawl.\n")
        (src / "logo.png").write_bytes(b"\x89PNG\r\n\x1a\n")
        app = SphinxTestApp(
            builder, srcdir=src, builddir=tmp_path / "out", confoverrides=config
        )
        try:
            app.build()
        finally:
            app.cleanup()
        return app

    return _build


@pytest.mark.parametrize("builder", HTML_BUILDERS)
def test_html_output(build, builder):
    app = build(FULL, builder)
    html = (app.outdir / "index.html").read_text()
    root = re.search(r'<div class="([^"]*star-wars-intro[^"]*)"[^>]*>', html)
    assert {"star-wars-intro", "swi-align-left", "extra"} <= set(root[1].split())
    assert 'id="opening"' in root[0]
    assert "height: 75vh" in root[0]
    assert '<p class="intro-text">A long time ago</p>' in html
    assert re.search(r'main-logo">\s*<img alt="SPHINX" src="[^"]*logo.png"', html)
    assert "<span>Episode IV</span>\n<span>A &lt;New&gt; Release</span>" in html
    assert "animation-duration: 60s" in html
    assert "<strong>documentation</strong>" in html
    assert (app.outdir / "_images" / "logo.png").exists()
    assert (app.outdir / "_static" / swi.CSS_FILE).exists()
    # The adjustments must come after the stylesheet they adjust.
    assert html.count(swi.DEFAULT_CSS_URL) == 1
    assert html.count(swi.CSS_FILE) == 1
    assert html.index(swi.DEFAULT_CSS_URL) < html.index(swi.CSS_FILE)
    assert app.warning.getvalue() == ""


@pytest.mark.parametrize("builder", ["html", "revealjs"])
def test_css_only_on_pages_with_a_crawl(build, builder):
    app = build(MINIMAL, builder)
    assert "starwarsintro" not in (app.outdir / "plain.html").read_text()


def test_minimal(build):
    html = (build(MINIMAL).outdir / "index.html").read_text()
    assert "swi-no-intro" in html and "swi-no-logo" in html
    for absent in ("intro-text", "main-logo", "content-header", "animation-duration"):
        assert absent not in html


@pytest.mark.parametrize("option", ["episode", "subtitle"])
def test_single_header_line(build, option):
    source = MINIMAL.replace("intro::\n", f"intro::\n   :{option}: One\n")
    html = (build(source).outdir / "index.html").read_text()
    assert '<p class="content-header">One</p>' in html


@pytest.mark.parametrize("builder", ["html", "revealjs"])
@pytest.mark.parametrize(
    ("url", "expected"),
    [
        ("vendor/crawl.css", '"_static/vendor/crawl.css'),
        ("https://example.com/c.css", '"https://example.com/c.css"'),
    ],
)
def test_css_url(build, builder, url, expected):
    app = build(MINIMAL, builder, starwarsintro_css_url=url)
    html = (app.outdir / "index.html").read_text()
    assert expected in html
    assert "cdn.jsdelivr.net/npm/@goboldlyforward" not in html


@pytest.mark.parametrize(
    "option",
    ["duration: 0", "duration: fast", "duration: nan", "height: 1px;color:red", "align: up"],
)
def test_invalid_options(build, option):
    app = build(MINIMAL.replace("intro::\n", f"intro::\n   :{option}\n"))
    assert "invalid option value" in app.warning.getvalue()


@pytest.mark.parametrize(
    ("builder", "pattern"),
    [("text", "*.txt"), ("latex", "*.tex"), ("man", "*.1"), ("texinfo", "*.texi"), ("epub", "index.xhtml")],
)
def test_other_formats_keep_the_text(build, builder, pattern):
    app = build(FULL, builder)
    output = "".join(p.read_text() for p in app.outdir.glob(pattern))
    assert "Episode IV" in output and "documentation" in output
    assert "star-wars-intro" not in output
