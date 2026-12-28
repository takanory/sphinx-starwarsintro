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

## Basic usage (without title)

### Markdown

````myst
## Opening

```{revealjs-break}
:notitle:
```

```{star-wars-intro}
:episode: Episode V
:subtitle: The Build Strikes Back

It is a dark time for the documentation.
```
````

### reStructuredText

```rst
Opening
-------

.. revealjs-break::
   :notitle:

.. star-wars-intro::
   :episode: Episode V
   :subtitle: The Build Strikes Back

   It is a dark time for the documentation.
```

### Opening

```{revealjs-break}
:notitle:
```

```{star-wars-intro}
:episode: Episode V
:subtitle: The Build Strikes Back

It is a dark time for the documentation.
```

## Usage with title

### Markdown

````myst
## Final episode

```{star-wars-intro}
:height: 580px
:episode: Episode VI
:subtitle: Return of the Docs

The writers have returned to their repository.
```
````

### reStructuredText

```rst
Final episode
-------------

.. star-wars-intro::
   :height: 580px
   :episode: Episode VI
   :subtitle: Return of the Docs

   The writers have returned to their repository.
```

### Final episode

```{star-wars-intro}
:height: 580px
:episode: Episode VI
:subtitle: Return of the Docs

The writers have returned to their repository.
```

## Learn more

See the documentation for all options:
<a href="https://sphinx-starwarsintro.readthedocs.io/" target="_blank">sphinx-starwarsintro.readthedocs.io</a>

If you like it, please star it on GitHub ⭐

<div class="star-button">
<a class="github-button" href="https://github.com/takanory/sphinx-starwarsintro" data-icon="octicon-star" data-size="large" data-show-count="true" aria-label="Star takanory/sphinx-starwarsintro on GitHub">Star</a>
</div>

<script async src="https://buttons.github.io/buttons.js"></script>
