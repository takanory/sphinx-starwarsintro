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

````markdown
## Opening

```{revealjs-break}
:notitle:
```

```{star-wars-intro}
:episode: Episode IV
:subtitle: A New Release

It is a period of documentation.
```
````
:::

:::{tab-item} reStructuredText
:sync: rst

```rst
Opening
-------

.. revealjs-break::
   :notitle:

.. star-wars-intro::
   :episode: Episode IV
   :subtitle: A New Release

   It is a period of documentation.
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

````markdown
## With a title

```{star-wars-intro}
:height: 580px
:episode: Episode V
:subtitle: The Build Strikes Back

It is a dark time for the documentation.
```
````
:::

:::{tab-item} reStructuredText
:sync: rst

```rst
With a title
------------

.. star-wars-intro::
   :height: 580px
   :episode: Episode V
   :subtitle: The Build Strikes Back

   It is a dark time for the documentation.
```
:::
::::

Set `height` as well if you changed the slide height in `revealjs_script_conf`.

## When the crawl starts

The crawl starts when its slide is shown. It starts again from the beginning each
time you return to the slide.
