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
:subtitle: A New Extension
:duration: 60

It is a period of writing. Rebel writers, typing from a
hidden repository, have published their first page
against the evil Galactic Empire Web.

During the sprint, Rebel developers managed to fork the
secret code of the Empire's ultimate generator, the
DEATH SPHINX, a tool with enough power to build an
entire website.

Pursued by the Empire's sinister deadlines, Princess
Layer races home with her laptop, custodian of the forked
code that can save her people and restore freedom to the
galaxy....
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

It is a dark time for Rebel writers. Although the
Death Sphinx has been deprecated, Imperial troops ...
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

   It is a dark time for Rebel writers. Although the
   Death Sphinx has been deprecated, Imperial troops ...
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

It is a dark time for Rebel writers. Although the
Death Sphinx has been deprecated, Imperial troops have
driven the Rebel writers from their hidden repository
and pursued them across the galaxy.

Evading the dreaded Broken Links, a group of
contributors led by Luke Skywriter has established a new
secret branch on the remote server of Hoth.

The evil lord Darth Builder, obsessed with finding young
Skywriter, has dispatched thousands of error messages
into the far reaches of the terminal....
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

Luke Skywriter has returned to his home repository of
Tatooine in an attempt to rescue his friend Font Solo
from the clutches of the vile gangster Javadoc the Hutt.

Little does Luke know ...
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

   Luke Skywriter has returned to his home repository of
   Tatooine in an attempt to rescue his friend Font Solo
   from the clutches of the vile gangster Javadoc the Hutt.

   Little does Luke know ...
```

### Final episode

```{star-wars-intro}
:height: 580px
:logo: SPHINX STAR WARS INTRO
:logo-image: ../images/logo.svg
:episode: Episode VI
:subtitle: Return of the Docs

Luke Skywriter has returned to his home repository of
Tatooine in an attempt to rescue his friend Font Solo
from the clutches of the vile gangster Javadoc the Hutt.

Little does Luke know that the GALACTIC EMPIRE WEB has
secretly begun development on a new generator even more
powerful than the first dreaded Death Sphinx.

When completed, this ultimate generator will spell
certain doom for the small band of Rebel writers
struggling to restore freedom to the galaxy....
```

## Learn more

See the documentation for all options:\
<a href="https://sphinx-starwarsintro.readthedocs.io/" target="_blank">sphinx-starwarsintro.readthedocs.io</a>

If you like it, please star it on GitHub ⭐

<a class="github-button" href="https://github.com/takanory/sphinx-starwarsintro" data-icon="octicon-star" data-size="large" data-show-count="true" aria-label="Star takanory/sphinx-starwarsintro on GitHub">Star</a>

<script async src="https://buttons.github.io/buttons.js"></script>
