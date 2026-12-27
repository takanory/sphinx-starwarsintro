# sphinx-starwarsintro

A Sphinx extension that shows a Star Wars-style opening crawl in Sphinx
documents and [sphinx-revealjs](https://github.com/attakei/sphinx-revealjs)
slides.

The effect comes from
[starwarsintro.css](https://goboldlyforward.github.io/starwarsintro/), which is
loaded from a CDN. No JavaScript is needed.

## Installation

The package is not on PyPI yet. Install it from GitHub:

```bash
pip install git+https://github.com/takanory/sphinx-starwarsintro.git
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
   :subtitle: A New Release

   It is a period of **documentation**. Rebel writers, striking
   from a hidden repository, have won their first victory.
```

See [the documentation](docs/index.md) for all options, Markdown, slides and
configuration.

## Development

```bash
python3 -m venv .venv
.venv/bin/pip install -e '.[docs,test]'
.venv/bin/pytest
```

Build the documentation, then the example slides that it embeds:

```bash
.venv/bin/sphinx-build docs docs/_build/html
.venv/bin/sphinx-build -b revealjs docs/slides docs/_build/html/slides
```

## License

[MIT](LICENSE). starwarsintro.css is made by
[Go Boldly Forward](https://github.com/GoBoldlyForward/starwarsintro) and is
also under the MIT License.

This is an unofficial fan project. It is not affiliated with or endorsed by
Lucasfilm or Disney. Star Wars is a trademark of Lucasfilm Ltd.
