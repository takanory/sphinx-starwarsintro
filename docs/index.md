---
og:description: A Sphinx extension that shows a Star Wars-style opening crawl in Sphinx documents and sphinx-revealjs slides.
ogp_description_length: 111
og:image: _static/og-en.png
og:image:alt: The SPHINX STAR WARS INTRO logo above a description in the style of an opening crawl
myst:
  html_meta:
    "twitter:card": summary_large_image
---

# sphinx-starwarsintro

```{hint}
For documentation in Japanese, see {doc}`japanese`.

日本語の説明は{doc}`japanese`を参照してください。
```

A Sphinx extension that shows a Star Wars-style opening crawl in Sphinx
documents and [sphinx-revealjs](https://github.com/attakei/sphinx-revealjs)
slides.

```{admonition} "A long time ago..." was 50 years ago
Star Wars turns 50 in 2027. Celebrate by starting your own documents and slides
with an opening crawl.
```

```{star-wars-intro}
:intro-text: A long time ago in a galaxy far, far away....
:logo-image: images/logo.svg
:episode: Episode IV
:subtitle: A New Extension

It is a period of writing. Rebel writers, typing from a hidden repository,
have published their first page against the evil Galactic Empire Web.

During the sprint, Rebel developers managed to fork the secret code of the
Empire's ultimate generator, the DEATH SPHINX, a tool with enough power to
build an entire website.

Pursued by the Empire's sinister deadlines, Princess Layer races home with
her laptop, custodian of the forked code that can save her people and restore
freedom to the galaxy....
```

Reload the page to play the crawl above again.

:::::{dropdown} Source of the crawl above

::::{tab-set}
:sync-group: markup

:::{tab-item} Markdown
:sync: md

````{code-block} markdown
```{star-wars-intro}
:intro-text: A long time ago in a galaxy far, far away....
:logo-image: images/logo.svg
:episode: Episode IV
:subtitle: A New Extension

It is a period of writing. Rebel writers, typing from a hidden repository,
have published their first page against the evil Galactic Empire Web.

During the sprint, Rebel developers managed to fork the secret code of the
Empire's ultimate generator, the DEATH SPHINX, a tool with enough power to
build an entire website.

Pursued by the Empire's sinister deadlines, Princess Layer races home with
her laptop, custodian of the forked code that can save her people and restore
freedom to the galaxy....
```
````
:::

:::{tab-item} reStructuredText
:sync: rst

```{code-block} rst
.. star-wars-intro::
   :intro-text: A long time ago in a galaxy far, far away....
   :logo-image: images/logo.svg
   :episode: Episode IV
   :subtitle: A New Extension

   It is a period of writing. Rebel writers, typing from a hidden repository,
   have published their first page against the evil Galactic Empire Web.

   During the sprint, Rebel developers managed to fork the secret code of the
   Empire's ultimate generator, the DEATH SPHINX, a tool with enough power to
   build an entire website.

   Pursued by the Empire's sinister deadlines, Princess Layer races home with
   her laptop, custodian of the forked code that can save her people and restore
   freedom to the galaxy....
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
changelog
japanese
```

## Getting started

### Install

The extension requires Python 3.11 or later and Sphinx 8 or later.

```{code-block} bash
pip install sphinx-starwarsintro
```

To write in Markdown, also install
[MyST Parser](https://myst-parser.readthedocs.io/). To make slides, also install
[sphinx-revealjs](https://sphinx-revealjs.readthedocs.io/):

```{code-block} bash
pip install myst-parser sphinx-revealjs
```

### Enable the extension

Add the extensions you use to `conf.py`:

```{code-block} python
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

````{code-block} markdown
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
:::

:::{tab-item} reStructuredText
:sync: rst

```{code-block} rst
.. star-wars-intro::
   :intro-text: A long time ago in a galaxy far, far away....
   :logo-image: logo.svg
   :episode: Episode IV
   :subtitle: A New Extension

   It is a period of writing. Rebel writers, typing from a hidden repository,
   have published their first page against the evil Galactic Empire Web.

   During the sprint, ...
```
:::
::::

The body is required. It can contain the usual markup, such as several
paragraphs and links. Everything else is set with {doc}`options <options>`.

In HTML documents, the crawl starts when the page is loaded, not when it is
scrolled into view. Put it near the top of the page, and use only one on each page.
In slides, it starts when its slide is shown.

### Build

Build HTML documents or slides with the `Makefile` that `sphinx-quickstart`
creates:

```{code-block} bash
make html
make revealjs
```

---

This is an unofficial fan project. It is not affiliated with or endorsed by
Lucasfilm or Disney. Star Wars is a trademark of Lucasfilm Ltd.

**May the Force be with you.**
