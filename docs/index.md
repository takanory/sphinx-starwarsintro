---
og:description: A Sphinx extension that shows a Star Wars-style opening crawl in Sphinx documents and sphinx-revealjs slides.
---

# sphinx-starwarsintro

```{star-wars-intro}
:intro-text: A long time ago in a galaxy far, far away....
:logo: SPHINX STAR WARS INTRO
:logo-image: images/logo.svg
:episode: Episode IV
:subtitle: A New Release
:duration: 60

It is a period of documentation. Rebel writers, striking
from a hidden repository, have won their first victory.

During the battle, they managed to publish the secret plans
to the ultimate extension.
```

A Sphinx extension that shows a Star Wars-style opening crawl in Sphinx
documents and [sphinx-revealjs](https://github.com/attakei/sphinx-revealjs)
slides. Reload the page to play the crawl above again.

:::::{dropdown} Source of the crawl above

::::{tab-set}
:sync-group: markup

:::{tab-item} Markdown
:sync: md

````markdown
```{star-wars-intro}
:intro-text: A long time ago in a galaxy far, far away....
:logo: SPHINX STAR WARS INTRO
:logo-image: images/logo.svg
:episode: Episode IV
:subtitle: A New Release
:duration: 60

It is a period of documentation. Rebel writers, striking
from a hidden repository, have won their first victory.

During the battle, they managed to publish the secret plans
to the ultimate extension.
```
````
:::

:::{tab-item} reStructuredText
:sync: rst

```rst
.. star-wars-intro::
   :intro-text: A long time ago in a galaxy far, far away....
   :logo: SPHINX STAR WARS INTRO
   :logo-image: images/logo.svg
   :episode: Episode IV
   :subtitle: A New Release
   :duration: 60

   It is a period of documentation. Rebel writers, striking
   from a hidden repository, have won their first victory.

   During the battle, they managed to publish the secret plans
   to the ultimate extension.
```
:::
::::
:::::

- Write the crawl with one directive, in reStructuredText or Markdown.
- Use the same directive in HTML documents and slides.
- No JavaScript is needed. The effect comes from
  [starwarsintro.css](https://goboldlyforward.github.io/starwarsintro/).

See {doc}`options` for what you can change, and {doc}`slides-example` for the crawl
in slides.

```{toctree}
:hidden:

options
slides-example
configuration
```

## Getting started

### Install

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

### Enable the extension

Add the extensions you use to `conf.py`:

```python
extensions = [
    "myst_parser",  # only for Markdown
    "sphinx_revealjs",  # only for slides
    "sphinx_starwarsintro",
]
```

### Write a crawl

Use the `star-wars-intro` directive:

::::{tab-set}
:sync-group: markup

:::{tab-item} Markdown
:sync: md

````markdown
```{star-wars-intro}
:logo: SPHINX
:episode: Episode IV
:subtitle: A New Release

It is a period of documentation. Rebel writers, striking
from a hidden repository, have won their first victory.
```
````
:::

:::{tab-item} reStructuredText
:sync: rst

```rst
.. star-wars-intro::
   :logo: SPHINX
   :episode: Episode IV
   :subtitle: A New Release

   It is a period of documentation. Rebel writers, striking
   from a hidden repository, have won their first victory.
```
:::
::::

The body is required. It can contain the usual markup, such as several
paragraphs, emphasis and links. Everything else is set with {doc}`options
<options>`.

In HTML documents, the crawl starts when the page is loaded, not when it is
scrolled into view. Put it near the top of the page, and use only one on each page.
In slides, it starts when its slide is shown.

### Build

Build HTML documents or slides with the `Makefile` that `sphinx-quickstart`
creates:

```bash
make html
make revealjs
```

---

This is an unofficial fan project. It is not affiliated with or endorsed by
Lucasfilm or Disney. Star Wars is a trademark of Lucasfilm Ltd.
