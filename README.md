# sphinx-starwarsintro

English | [日本語](https://github.com/takanory/sphinx-starwarsintro/blob/main/README.ja.md)

[![PyPI][pypi-badge]][pypi-link]
[![Python versions][versions-badge]][pypi-link]
[![CI][ci-badge]][ci-link]
[![Documentation status][rtd-badge]][rtd-link]
[![PyPI - Downloads][downloads-badge]][downloads-link]
[![License][license-badge]][license-link]

[pypi-badge]: https://img.shields.io/pypi/v/sphinx-starwarsintro.svg
[pypi-link]: https://pypi.org/project/sphinx-starwarsintro/
[versions-badge]: https://img.shields.io/pypi/pyversions/sphinx-starwarsintro.svg
[ci-badge]: https://github.com/takanory/sphinx-starwarsintro/actions/workflows/ci.yml/badge.svg?branch=main
[ci-link]: https://github.com/takanory/sphinx-starwarsintro/actions/workflows/ci.yml
[rtd-badge]: https://readthedocs.org/projects/sphinx-starwarsintro/badge/?version=latest
[rtd-link]: https://sphinx-starwarsintro.readthedocs.io/
[downloads-badge]: https://img.shields.io/pypi/dm/sphinx-starwarsintro.svg
[downloads-link]: https://pypistats.org/packages/sphinx-starwarsintro
[license-badge]: https://img.shields.io/pypi/l/sphinx-starwarsintro.svg
[license-link]: https://github.com/takanory/sphinx-starwarsintro/blob/main/LICENSE

A Sphinx extension that shows a Star Wars-style opening crawl in Sphinx
documents and [sphinx-revealjs](https://github.com/attakei/sphinx-revealjs)
slides.

The effect comes from
[starwarsintro.css](https://goboldlyforward.github.io/starwarsintro/), which is
loaded from a CDN. No JavaScript is needed.

**2027 marks 50 years of Star Wars!** Join fans around the world and roll an
opening crawl in your documents and slides.

![The introductory text appears, the logo shrinks into the distance, and the text scrolls away among the stars](https://raw.githubusercontent.com/takanory/sphinx-starwarsintro/main/docs/images/crawl.gif)

## Install

The extension requires Python 3.11 or later and Sphinx 8 or later.

```bash
pip install sphinx-starwarsintro
```

To write in Markdown, also install
[MyST Parser](https://myst-parser.readthedocs.io/). To make slides, also install
[sphinx-revealjs](https://sphinx-revealjs.readthedocs.io/):

```bash
pip install myst-parser sphinx-revealjs
```

## Enable the extension

Add the extensions you use to `conf.py`:

```python
extensions = [
    "myst_parser",  # only for Markdown
    "sphinx_revealjs",  # only for slides
    "sphinx_starwarsintro",
]
```

## Write a crawl

Use the `star-wars-intro` directive.

Markdown:

````markdown
```{star-wars-intro}
:intro-text: A long time ago in a galaxy far, far away....
:logo-image: logo.svg
:episode: Episode IV
:subtitle: A New Extension

It is a period of writing. Rebel writers, typing from a hidden repository,
have published their first page against the evil Galactic Empire Web.

During the sprint, ...
```
````

reStructuredText:

```rst
.. star-wars-intro::
   :intro-text: A long time ago in a galaxy far, far away....
   :logo-image: logo.svg
   :episode: Episode IV
   :subtitle: A New Extension

   It is a period of writing. Rebel writers, typing from a hidden repository,
   have published their first page against the evil Galactic Empire Web.

   During the sprint, ...
```

See [the documentation](https://sphinx-starwarsintro.readthedocs.io/) for all
options, examples of slides, and configuration.

## Build

Build HTML documents or slides with the `Makefile` that `sphinx-quickstart`
creates:

```bash
make html
make revealjs
```

## Development

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e '.[docs,test]'
pytest
```

Build the documentation, then the example slides that it embeds:

```bash
cd docs
make html
make revealjs
```

Open `docs/_build/html/index.html` to see the result.

The images for social media, `docs/_static/og-*.png`, are made from
`docs/og/card.html` with Google Chrome. After changing the card or the logo, update
them on macOS, which has the fonts, and commit them:

```bash
make og-images
```

## Release

1. Update `__version__` in `src/sphinx_starwarsintro/__init__.py` and
   `CHANGELOG.md`, and merge them into `main`.
2. Publish a GitHub release with the tag `v` + version, such as `v0.1.0`. The
   release workflow uploads the package to PyPI.

## License

[MIT][license-link].
starwarsintro.css is made by
[Go Boldly Forward](https://github.com/GoBoldlyForward/starwarsintro) and is
also under the MIT License.

The MIT License does not cover the logo, `docs/images/logo.svg`, or the images
that contain it. Its lettering is converted from the freeware font [Star
Jedi](https://www.dafont.com/star-jedi.font) by Boba Fonts, and "STAR WARS"
reproduces the Star Wars logo, which belongs to its owner.

This is an unofficial fan project. It is not affiliated with or endorsed by
Lucasfilm or Disney. Star Wars is a trademark of Lucasfilm Ltd.

**May the Force be with you.**
