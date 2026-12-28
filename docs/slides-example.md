---
og:description: A Star Wars-style opening crawl in sphinx-revealjs slides, with and without the slide title.
---

# Slides example

<iframe src="slides/index.html" title="Example slides" allowfullscreen
  style="width: 100%; aspect-ratio: 960 / 700; border: 0"></iframe>

Click the slides and use the arrow keys to move, or
<a href="slides/index.html">open them on their own page</a>.

The stars fill the whole screen, whatever its aspect ratio.

## Without the slide title

To give the whole slide to the crawl, put it after a `revealjs-break` with
`:notitle:`. The title is then shown on a slide of its own before the crawl:

::::{tab-set}
:sync-group: markup

:::{tab-item} Markdown
:sync: md

````{code-block} markdown
## Opening

```{revealjs-break}
:notitle:
```

```{star-wars-intro}
:episode: Episode V
:subtitle: The Build Strikes Back

It is a dark time for Rebel writers. Although the
Death Sphinx has been deprecated, Imperial troops have
driven the Rebel writers from their hidden repository
and pursued them across the galaxy.

Evading the dreaded Broken Links, ...
```
````
:::

:::{tab-item} reStructuredText
:sync: rst

```{code-block} rst
Opening
-------

.. revealjs-break::
   :notitle:

.. star-wars-intro::
   :episode: Episode V
   :subtitle: The Build Strikes Back

   It is a dark time for Rebel writers. Although the
   Death Sphinx has been deprecated, Imperial troops have
   driven the Rebel writers from their hidden repository
   and pursued them across the galaxy.

   Evading the dreaded Broken Links, ...
```
:::
::::

## With the slide title

The default height, 700px, is that of the whole slide, so below a title the crawl
is too low and its logo is not centered. Set `height` to fit both:

::::{tab-set}
:sync-group: markup

:::{tab-item} Markdown
:sync: md

````{code-block} markdown
## With a title

```{star-wars-intro}
:height: 580px
:episode: Episode VI
:subtitle: Return of the Docs

Luke Skywriter has returned to his home repository of
Tatooine in an attempt to rescue his friend Font Solo
from the clutches of the vile gangster Javadoc the Hutt.

Little does Luke know ...
```
````
:::

:::{tab-item} reStructuredText
:sync: rst

```{code-block} rst
With a title
------------

.. star-wars-intro::
   :height: 580px
   :episode: Episode VI
   :subtitle: Return of the Docs

   Luke Skywriter has returned to his home repository of
   Tatooine in an attempt to rescue his friend Font Solo
   from the clutches of the vile gangster Javadoc the Hutt.

   Little does Luke know ...
```
:::
::::

Set `height` as well if you changed the slide height in `revealjs_script_conf`.

## When the crawl starts

The crawl starts when its slide is shown. It starts again from the beginning each
time you return to the slide.
