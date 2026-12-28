# sphinx-starwarsintro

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

## Installation

```bash
pip install sphinx-starwarsintro
```

It requires Python 3.11 or later and Sphinx 8 or later.

## Usage

Add the extension to `conf.py`:

```python
extensions = [
    "sphinx_revealjs",  # only if you make slides
    "sphinx_starwarsintro",
]
```

Then use the `star-wars-intro` directive:

```rst
.. star-wars-intro::
   :intro-text: A long time ago in a galaxy far, far away....
   :logo: SPHINX
   :episode: Episode IV
   :subtitle: A New Extension

   It is a period of writing. Rebel writers, typing from a
   hidden repository, have published their first page
   against the evil Galactic Empire Web.

   During the sprint, ...
```

See [the documentation](https://sphinx-starwarsintro.readthedocs.io/) for all
options, Markdown, slides and configuration.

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

The MIT License does not cover the logo, `docs/images/logo.svg`. Its lettering is
converted from the freeware font
[Star Jedi](https://www.dafont.com/star-jedi.font) by Boba Fonts, and "STAR WARS"
reproduces the Star Wars logo, which belongs to its owner.

This is an unofficial fan project. It is not affiliated with or endorsed by
Lucasfilm or Disney. Star Wars is a trademark of Lucasfilm Ltd.
