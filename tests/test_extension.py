import pytest
from sphinx.testing.util import SphinxTestApp

from sphinx_starwarsintro import CSS_FILE, DEFAULT_CSS_URL

FULL = """\
Title
=====

.. star-wars-intro::
   :intro-text: A long time ago
   :logo: SPHINX
   :logo-image: logo.png
   :episode: Episode IV
   :subtitle: A New Release
   :duration: 60
   :height: 600px
   :align: left
   :lang: ja
   :class: extra
   :name: opening

   It is a period of **documentation**.

.. toctree::

   plain
"""
MINIMAL = "Title\n=====\n\n.. star-wars-intro::\n\n   Story.\n"


@pytest.fixture
def build(tmp_path):
    def _build(source, builder, **config):
        src = tmp_path / "src"
        src.mkdir()
        (src / "conf.py").write_text(
            "extensions = ['sphinx_revealjs', 'sphinx_starwarsintro']\n"
        )
        (src / "index.rst").write_text(source)
        (src / "plain.rst").write_text("Plain\n=====\n\nNo crawl.\n")
        (src / "logo.png").touch()
        app = SphinxTestApp(
            builder, srcdir=src, builddir=tmp_path / "out", confoverrides=config
        )
        app.build()
        app.cleanup()
        return app.outdir

    return _build


@pytest.mark.parametrize("builder", ["html", "revealjs"])
def test_all_options(build, builder):
    outdir = build(FULL, builder)
    html = (outdir / "index.html").read_text()
    for expected in (
        '<div class="star-wars-intro extra" id="opening"',
        'lang="ja"',
        "height: 600px",
        '<p class="intro-text">A long time ago</p>',
        '<img alt="SPHINX" src="_images/logo.png"',
        '<div class="line">Episode IV</div>\n<div class="line">A New Release</div>',
        "animation-duration: 60s",
        "text-align: left",
        "<strong>documentation</strong>",
        DEFAULT_CSS_URL,
    ):
        assert expected in html
    assert (outdir / "_images/logo.png").exists()
    # Pages without a crawl do not load the stylesheets.
    plain = (outdir / "plain.html").read_text()
    assert DEFAULT_CSS_URL not in plain
    assert CSS_FILE not in plain


@pytest.mark.parametrize("builder", ["html", "revealjs"])
def test_defaults(build, builder):
    outdir = build(MINIMAL, builder, starwarsintro_css_url="crawl.css")
    html = (outdir / "index.html").read_text()
    # The stylesheet of the extension overrides the one before it.
    first = html.index('href="_static/crawl.css')
    assert first < html.index(f'href="_static/{CSS_FILE}')
    assert (outdir / "_static" / CSS_FILE).exists()
    for absent in ("intro-text", "main-logo", "content-header"):
        assert absent not in html


def test_long_text_logo_is_smaller(build):
    source = MINIMAL.replace("::\n", "::\n   :logo: STARWARSINTRO\n")
    html = (build(source, "html") / "index.html").read_text()
    assert "font-size: 6.92cqw" in html
    assert "<p>STARWARSINTRO</p>" in html


@pytest.mark.parametrize(
    ("builder", "file"), [("text", "index.txt"), ("epub", "index.xhtml")]
)
def test_other_formats_have_only_the_text(build, builder, file):
    output = (build(FULL, builder) / file).read_text()
    assert "Episode IV" in output
    assert "star-wars-intro" not in output
