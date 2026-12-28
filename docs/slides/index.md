# sphinx-starwarsintro

## Overview

**sphinx-starwarsintro** is a Sphinx extension that shows a Star Wars-style
opening crawl in your documents and slides.

These slides are an example of using it with
<a href="https://sphinx-revealjs.readthedocs.io/" target="_blank">sphinx-revealjs</a>.

```{revealjs-break}
:notitle:
```

```{star-wars-intro}
:intro-text: A long time ago in a galaxy far, far away....
:logo: SPHINX STAR WARS INTRO
:logo-image: ../images/logo.svg
:episode: Episode IV
:subtitle: A New Release
:duration: 60

It is a period of documentation. Rebel writers, striking
from a hidden repository, have won their first victory.

During the battle, they managed to publish the secret plans
to the ultimate extension.
```

## Basic usage<br>(without title)

### Markdown

````{code-block} markdown
## Opening

```{revealjs-break}
:notitle:
```

```{star-wars-intro}
:logo-image: logo.svg
:episode: Episode V
:subtitle: The Build Strikes Back

It is a dark time for the documentation. The build has
failed, ...
```
````

### reStructuredText

```{code-block} rst
Opening
-------

.. revealjs-break::
   :notitle:

.. star-wars-intro::
   :logo-image: logo.svg
   :episode: Episode V
   :subtitle: The Build Strikes Back

   It is a dark time for the documentation. The build has
   failed, ...
```

### Opening

```{revealjs-break}
:notitle:
```

```{star-wars-intro}
:logo: SPHINX STAR WARS INTRO
:logo-image: ../images/logo.svg
:episode: Episode V
:subtitle: The Build Strikes Back

It is a dark time for the documentation. The build has
failed, and countless warnings have driven the writers
from their hidden repository.

Led by a young maintainer, a small group of contributors
has set up a new branch on the remote server of Hoth.

Determined to find them, the broken links have sent
thousands of error messages into the far reaches of
the terminal....
```

## Usage with title

### Markdown

````{code-block} markdown
## Final episode

```{star-wars-intro}
:height: 580px
:logo-image: logo.svg
:episode: Episode VI
:subtitle: Return of the Docs

The writers have returned to their repository, on a
mission ...
```
````

### reStructuredText

```{code-block} rst
Final episode
-------------

.. star-wars-intro::
   :height: 580px
   :logo-image: logo.svg
   :episode: Episode VI
   :subtitle: Return of the Docs

   The writers have returned to their repository, on a
   mission ...
```

### Final episode

```{star-wars-intro}
:height: 580px
:logo: SPHINX STAR WARS INTRO
:logo-image: ../images/logo.svg
:episode: Episode VI
:subtitle: Return of the Docs

The writers have returned to their repository, on a
mission to rescue the pages that were lost in the
great migration.

Little do they know that a new and even larger table
of contents is under construction. When completed, it
will bring order to every document in the galaxy.

Only one task remains before the final release: to
fix the last warning and build the docs once more....
```

## Learn more

See the documentation for all options:\
<a href="https://sphinx-starwarsintro.readthedocs.io/" target="_blank">sphinx-starwarsintro.readthedocs.io</a>

If you like it, please star it on GitHub ⭐

<a class="github-button" href="https://github.com/takanory/sphinx-starwarsintro" data-icon="octicon-star" data-size="large" data-show-count="true" aria-label="Star takanory/sphinx-starwarsintro on GitHub">Star</a>

<script async src="https://buttons.github.io/buttons.js"></script>
