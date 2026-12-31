---
og:description: All options of the star-wars-intro directive, with examples in reStructuredText and Markdown.
---

# Options

All options of the `star-wars-intro` directive can be omitted. The crawls on this
page show one moment of the animation. Press **Play** to see them from the
beginning.

| Option | Description | Default |
| --- | --- | --- |
| [`intro-text`](#introductory-text) | Blue text shown first | not shown |
| [`logo`](#logo) | Logo text, or the alternative text of the image | not shown |
| [`logo-image`](#logo) | Path to a logo image | not shown |
| [`episode`](#heading) | First line of the heading | not shown |
| [`subtitle`](#heading) | Second line of the heading | not shown |
| [`duration`](#speed) | Seconds the text takes to scroll | `120` |
| [`height`](#height) | Height of the crawl | `480px`, or `700px` in slides |
| [`align`](#alignment) | Alignment of the text | `justify` |
| [`lang`](#language) | Language of the text | language of the page |
| [`class`](#class-and-name) | Additional CSS classes | none |
| [`name`](#class-and-name) | Reference name | none |

## Introductory text

`intro-text` is the blue text shown before the logo and the crawl.

::::{tab-set}
:sync-group: markup

:::{tab-item} Markdown
:sync: md

````{code-block} markdown
```{star-wars-intro}
:intro-text: A long time ago in a galaxy far, far away....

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

   It is a period of writing. Rebel writers, typing from a hidden repository,
   have published their first page against the evil Galactic Empire Web.

   During the sprint, ...
```
:::
::::

:::::{div} demo
:style: "--at: 1s"

::::{div}
```{star-wars-intro}
:intro-text: A long time ago in a galaxy far, far away....

It is a period of writing. Rebel writers, typing from a hidden repository,
have published their first page against the evil Galactic Empire Web.

During the sprint, Rebel developers managed to fork the secret code of the
Empire's ultimate generator, the DEATH SPHINX, a tool with enough power to
build an entire website.

Pursued by the Empire's sinister deadlines, Princess Layer races home with
her laptop, custodian of the forked code that can save her people and restore
freedom to the galaxy....
```
::::
:::::

## Logo

The logo shrinks into the distance before the text scrolls. `logo` shows text.
Each word that is separated by a space can go on its own line, and long words
are made smaller to fit the width.

::::{tab-set}
:sync-group: markup

:::{tab-item} Markdown
:sync: md

````{code-block} markdown
```{star-wars-intro}
:logo: STARWARS INTRO
:episode: Episode V
:subtitle: The Build Strikes Back

It is a dark time for Rebel writers. Although the Death Sphinx has been
deprecated, Imperial troops have driven the Rebel writers from their hidden
repository and pursued them across the galaxy.

Evading the dreaded Broken Links, ...
```
````
:::

:::{tab-item} reStructuredText
:sync: rst

```{code-block} rst
.. star-wars-intro::
   :logo: STARWARS INTRO
   :episode: Episode V
   :subtitle: The Build Strikes Back

   It is a dark time for Rebel writers. Although the Death Sphinx has been
   deprecated, Imperial troops have driven the Rebel writers from their hidden
   repository and pursued them across the galaxy.

   Evading the dreaded Broken Links, ...
```
:::
::::

:::::{div} demo
:style: "--at: 2.6s"

::::{div}
```{star-wars-intro}
:logo: STARWARS INTRO
:episode: Episode V
:subtitle: The Build Strikes Back

It is a dark time for Rebel writers. Although the Death Sphinx has been
deprecated, Imperial troops have driven the Rebel writers from their hidden
repository and pursued them across the galaxy.

Evading the dreaded Broken Links, a group of contributors led by Luke
Skywriter has established a new secret branch on the remote server of Hoth.

The evil lord Darth Builder, obsessed with finding young Skywriter, has
dispatched thousands of error messages into the far reaches of the
terminal....
```
::::
:::::

`logo-image` shows an image instead. The path works as in the `image` directive:
it is relative to the document, or to the source directory if it starts with
`/`. Set `logo` as well to give the image an alternative text.

::::{tab-set}
:sync-group: markup

:::{tab-item} Markdown
:sync: md

````{code-block} markdown
```{star-wars-intro}
:logo: SPHINX STAR WARS INTRO
:logo-image: images/logo.svg
:episode: Episode VI
:subtitle: Return of the Docs

Luke Skywriter has returned to his home repository of Tatooine in an attempt
to rescue his friend Font Solo from the clutches of the vile gangster Javadoc
the Hutt.

Little does Luke know ...
```
````
:::

:::{tab-item} reStructuredText
:sync: rst

```{code-block} rst
.. star-wars-intro::
   :logo: SPHINX STAR WARS INTRO
   :logo-image: images/logo.svg
   :episode: Episode VI
   :subtitle: Return of the Docs

   Luke Skywriter has returned to his home repository of Tatooine in an attempt
   to rescue his friend Font Solo from the clutches of the vile gangster Javadoc
   the Hutt.

   Little does Luke know ...
```
:::
::::

:::::{div} demo
:style: "--at: 2.6s"

::::{div}
```{star-wars-intro}
:logo: SPHINX STAR WARS INTRO
:logo-image: images/logo.svg
:episode: Episode VI
:subtitle: Return of the Docs

Luke Skywriter has returned to his home repository of Tatooine in an attempt
to rescue his friend Font Solo from the clutches of the vile gangster Javadoc
the Hutt.

Little does Luke know that the GALACTIC EMPIRE WEB has secretly begun
development on a new generator even more powerful than the first dreaded
Death Sphinx.

When completed, this ultimate generator will spell certain doom for the small
band of Rebel writers struggling to restore freedom to the galaxy....
```
::::
:::::

Use a wide image. A tall one can be cut off at the top and bottom.

## Heading

`episode` and `subtitle` are the two centered lines above the text. You can use
only one of them.

::::{tab-set}
:sync-group: markup

:::{tab-item} Markdown
:sync: md

````{code-block} markdown
```{star-wars-intro}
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
   :episode: Episode IV
   :subtitle: A New Extension

   It is a period of writing. Rebel writers, typing from a hidden repository,
   have published their first page against the evil Galactic Empire Web.

   During the sprint, ...
```
:::
::::

:::::{div} demo demo-2
:style: "--at: 12s"

::::{div}
Both

```{star-wars-intro}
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
::::

::::{div}
Only `subtitle`

```{star-wars-intro}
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
::::
:::::

## Speed

`duration` is the time the text takes to scroll, in whole seconds. A smaller
number is faster. The default is 120 seconds, or 100 seconds on screens up to
720px wide.

::::{tab-set}
:sync-group: markup

:::{tab-item} Markdown
:sync: md

````{code-block} markdown
```{star-wars-intro}
:duration: 60
:episode: Episode V
:subtitle: The Build Strikes Back

It is a dark time for Rebel writers. Although the Death Sphinx has been
deprecated, Imperial troops have driven the Rebel writers from their hidden
repository and pursued them across the galaxy.

Evading the dreaded Broken Links, ...
```
````
:::

:::{tab-item} reStructuredText
:sync: rst

```{code-block} rst
.. star-wars-intro::
   :duration: 60
   :episode: Episode V
   :subtitle: The Build Strikes Back

   It is a dark time for Rebel writers. Although the Death Sphinx has been
   deprecated, Imperial troops have driven the Rebel writers from their hidden
   repository and pursued them across the galaxy.

   Evading the dreaded Broken Links, ...
```
:::
::::

Both crawls are shown at the same moment:

:::::{div} demo demo-2
:style: "--at: 10s"

::::{div}
`:duration: 60`

```{star-wars-intro}
:duration: 60
:episode: Episode V
:subtitle: The Build Strikes Back

It is a dark time for Rebel writers. Although the Death Sphinx has been
deprecated, Imperial troops have driven the Rebel writers from their hidden
repository and pursued them across the galaxy.

Evading the dreaded Broken Links, a group of contributors led by Luke
Skywriter has established a new secret branch on the remote server of Hoth.

The evil lord Darth Builder, obsessed with finding young Skywriter, has
dispatched thousands of error messages into the far reaches of the
terminal....
```
::::

::::{div}
Default

```{star-wars-intro}
:episode: Episode V
:subtitle: The Build Strikes Back

It is a dark time for Rebel writers. Although the Death Sphinx has been
deprecated, Imperial troops have driven the Rebel writers from their hidden
repository and pursued them across the galaxy.

Evading the dreaded Broken Links, a group of contributors led by Luke
Skywriter has established a new secret branch on the remote server of Hoth.

The evil lord Darth Builder, obsessed with finding young Skywriter, has
dispatched thousands of error messages into the far reaches of the
terminal....
```
::::
:::::

## Height

`height` is the height of the crawl. Always write a unit, such as `px`; a number
without a unit has no effect. The width always fills the space available.

::::{tab-set}
:sync-group: markup

:::{tab-item} Markdown
:sync: md

````{code-block} markdown
```{star-wars-intro}
:height: 300px
:episode: Episode VI
:subtitle: Return of the Docs

Luke Skywriter has returned to his home repository of Tatooine in an attempt
to rescue his friend Font Solo from the clutches of the vile gangster Javadoc
the Hutt.

Little does Luke know ...
```
````
:::

:::{tab-item} reStructuredText
:sync: rst

```{code-block} rst
.. star-wars-intro::
   :height: 300px
   :episode: Episode VI
   :subtitle: Return of the Docs

   Luke Skywriter has returned to his home repository of Tatooine in an attempt
   to rescue his friend Font Solo from the clutches of the vile gangster Javadoc
   the Hutt.

   Little does Luke know ...
```
:::
::::

:::::{div} demo demo-2
:style: "--at: 14s"

::::{div}
`:height: 300px`

```{star-wars-intro}
:height: 300px
:episode: Episode VI
:subtitle: Return of the Docs

Luke Skywriter has returned to his home repository of Tatooine in an attempt
to rescue his friend Font Solo from the clutches of the vile gangster Javadoc
the Hutt.

Little does Luke know that the GALACTIC EMPIRE WEB has secretly begun
development on a new generator even more powerful than the first dreaded
Death Sphinx.

When completed, this ultimate generator will spell certain doom for the small
band of Rebel writers struggling to restore freedom to the galaxy....
```
::::

::::{div}
Default (`480px`)

```{star-wars-intro}
:episode: Episode VI
:subtitle: Return of the Docs

Luke Skywriter has returned to his home repository of Tatooine in an attempt
to rescue his friend Font Solo from the clutches of the vile gangster Javadoc
the Hutt.

Little does Luke know that the GALACTIC EMPIRE WEB has secretly begun
development on a new generator even more powerful than the first dreaded
Death Sphinx.

When completed, this ultimate generator will spell certain doom for the small
band of Rebel writers struggling to restore freedom to the galaxy....
```
::::
:::::

## Alignment

`align` is `left`, `center` or `justify`. It applies to the text; the heading
stays centered.

::::{tab-set}
:sync-group: markup

:::{tab-item} Markdown
:sync: md

````{code-block} markdown
```{star-wars-intro}
:align: center
:episode: Episode V
:subtitle: The Build Strikes Back

It is a dark time for Rebel writers. Although the Death Sphinx has been
deprecated, Imperial troops have driven the Rebel writers from their hidden
repository and pursued them across the galaxy.

Evading the dreaded Broken Links, ...
```
````
:::

:::{tab-item} reStructuredText
:sync: rst

```{code-block} rst
.. star-wars-intro::
   :align: center
   :episode: Episode V
   :subtitle: The Build Strikes Back

   It is a dark time for Rebel writers. Although the Death Sphinx has been
   deprecated, Imperial troops have driven the Rebel writers from their hidden
   repository and pursued them across the galaxy.

   Evading the dreaded Broken Links, ...
```
:::
::::

:::::{div} demo demo-3
:style: "--at: 18s"

::::{div}
`left`

```{star-wars-intro}
:align: left
:episode: Episode V
:subtitle: The Build Strikes Back

It is a dark time for Rebel writers. Although the Death Sphinx has been
deprecated, Imperial troops have driven the Rebel writers from their hidden
repository and pursued them across the galaxy.

Evading the dreaded Broken Links, a group of contributors led by Luke
Skywriter has established a new secret branch on the remote server of Hoth.

The evil lord Darth Builder, obsessed with finding young Skywriter, has
dispatched thousands of error messages into the far reaches of the
terminal....
```
::::

::::{div}
`center`

```{star-wars-intro}
:align: center
:episode: Episode V
:subtitle: The Build Strikes Back

It is a dark time for Rebel writers. Although the Death Sphinx has been
deprecated, Imperial troops have driven the Rebel writers from their hidden
repository and pursued them across the galaxy.

Evading the dreaded Broken Links, a group of contributors led by Luke
Skywriter has established a new secret branch on the remote server of Hoth.

The evil lord Darth Builder, obsessed with finding young Skywriter, has
dispatched thousands of error messages into the far reaches of the
terminal....
```
::::

::::{div}
`justify` (default)

```{star-wars-intro}
:align: justify
:episode: Episode V
:subtitle: The Build Strikes Back

It is a dark time for Rebel writers. Although the Death Sphinx has been
deprecated, Imperial troops have driven the Rebel writers from their hidden
repository and pursued them across the galaxy.

Evading the dreaded Broken Links, a group of contributors led by Luke
Skywriter has established a new secret branch on the remote server of Hoth.

The evil lord Darth Builder, obsessed with finding young Skywriter, has
dispatched thousands of error messages into the far reaches of the
terminal....
```
::::
:::::

## Language

`lang` is the language code of the text, such as `ja`. Set it if the crawl is not
in the `language` of `conf.py`. For example, Firefox does not justify Japanese text
in a page marked as English, so the text looks off to the left.

::::{tab-set}
:sync-group: markup

:::{tab-item} Markdown
:sync: md

````{code-block} markdown
```{star-wars-intro}
:lang: ja
:episode: エピソード4
:subtitle: 新たなる拡張

時はライティングの時代。...
```
````
:::

:::{tab-item} reStructuredText
:sync: rst

```{code-block} rst
.. star-wars-intro::
   :lang: ja
   :episode: エピソード4
   :subtitle: 新たなる拡張

   時はライティングの時代。...
```
:::
::::

## Class and name

`class` adds CSS classes, and `name` lets you link to the crawl.

::::{tab-set}
:sync-group: markup

:::{tab-item} Markdown
:sync: md

````{code-block} markdown
```{star-wars-intro}
:class: small-text
:name: opening
:episode: Episode VI
:subtitle: Return of the Docs

Luke Skywriter has returned to his home repository of Tatooine in an attempt
to rescue his friend Font Solo from the clutches of the vile gangster Javadoc
the Hutt.

Little does Luke know ...
```

See [the opening](#opening).
````
:::

:::{tab-item} reStructuredText
:sync: rst

```{code-block} rst
.. star-wars-intro::
   :class: small-text
   :name: opening
   :episode: Episode VI
   :subtitle: Return of the Docs

   Luke Skywriter has returned to his home repository of Tatooine in an attempt
   to rescue his friend Font Solo from the clutches of the vile gangster Javadoc
   the Hutt.

   Little does Luke know ...

See :ref:`the opening <opening>`.
```
:::
::::

For example, this CSS makes the scrolling text of that crawl smaller. The text is
80px, or 35px on screens up to 720px wide, so the CSS leaves small screens as they
are:

```{code-block} css
@media screen and (min-width: 721px) {
  .star-wars-intro.small-text .main-content {
    font-size: 48px;
  }
}
```

Save it as `_static/custom.css` and add it in `conf.py`:

```{code-block} python
html_static_path = ["_static"]
html_css_files = ["custom.css"]
```

:::::{div} demo demo-2
:style: "--at: 14s"

::::{div}
`:class: small-text`

```{star-wars-intro}
:class: small-text
:episode: Episode VI
:subtitle: Return of the Docs

Luke Skywriter has returned to his home repository of Tatooine in an attempt
to rescue his friend Font Solo from the clutches of the vile gangster Javadoc
the Hutt.

Little does Luke know that the GALACTIC EMPIRE WEB has secretly begun
development on a new generator even more powerful than the first dreaded
Death Sphinx.

When completed, this ultimate generator will spell certain doom for the small
band of Rebel writers struggling to restore freedom to the galaxy....
```
::::

::::{div}
Default

```{star-wars-intro}
:episode: Episode VI
:subtitle: Return of the Docs

Luke Skywriter has returned to his home repository of Tatooine in an attempt
to rescue his friend Font Solo from the clutches of the vile gangster Javadoc
the Hutt.

Little does Luke know that the GALACTIC EMPIRE WEB has secretly begun
development on a new generator even more powerful than the first dreaded
Death Sphinx.

When completed, this ultimate generator will spell certain doom for the small
band of Rebel writers struggling to restore freedom to the galaxy....
```
::::
:::::

For slides, use `revealjs_static_path` and `revealjs_css_files` instead.
