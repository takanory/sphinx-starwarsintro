---
og:description: Install sphinx-starwarsintro, enable it, and write an opening crawl in reStructuredText or Markdown.
---

# Getting started

## Install

The extension requires Python 3.11 or later and Sphinx 8 or later. It is not on
PyPI yet, so install it from GitHub:

```bash
pip install git+https://github.com/takanory/sphinx-starwarsintro.git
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

Use the `star-wars-intro` directive:

::::{tab-set}
:sync-group: markup

:::{tab-item} reStructuredText
:sync: rst

```rst
.. star-wars-intro::
   :logo: SPHINX
   :episode: Episode IV
   :subtitle: A New Release

   It is a period of **documentation**. Rebel writers, striking
   from a hidden repository, have won their first victory.
```
:::

:::{tab-item} Markdown
:sync: md

````markdown
```{star-wars-intro}
:logo: SPHINX
:episode: Episode IV
:subtitle: A New Release

It is a period of **documentation**. Rebel writers, striking
from a hidden repository, have won their first victory.
```
````
:::
::::

The body is required. It can contain the usual markup, such as several
paragraphs, emphasis and links. Everything else is set with {doc}`options
<options>`.

## Build

Build HTML documents or slides as usual:

```bash
sphinx-build -b html . _build/html
sphinx-build -b revealjs . _build/revealjs
```
