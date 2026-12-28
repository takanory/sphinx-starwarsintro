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
| [`class`](#class-and-name) | Additional CSS classes | none |
| [`name`](#class-and-name) | Reference name | none |

## Introductory text

`intro-text` is the blue text shown before the logo and the crawl.

::::{tab-set}
:sync-group: markup

:::{tab-item} Markdown
:sync: md

````markdown
```{star-wars-intro}
:intro-text: A long time ago in a galaxy far, far away....

It is a period of documentation.
```
````
:::

:::{tab-item} reStructuredText
:sync: rst

```rst
.. star-wars-intro::
   :intro-text: A long time ago in a galaxy far, far away....

   It is a period of documentation.
```
:::
::::

:::::{div} demo
:style: "--at: 1s"

::::{div}
```{star-wars-intro}
:intro-text: A long time ago in a galaxy far, far away....

It is a period of documentation. Rebel writers, striking
from a hidden repository, have won their first victory.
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

````markdown
```{star-wars-intro}
:logo: SPHINX DOCS

It is a period of documentation.
```
````
:::

:::{tab-item} reStructuredText
:sync: rst

```rst
.. star-wars-intro::
   :logo: SPHINX DOCS

   It is a period of documentation.
```
:::
::::

:::::{div} demo
:style: "--at: 2.6s"

::::{div}
```{star-wars-intro}
:logo: SPHINX DOCS

It is a period of documentation. Rebel writers, striking
from a hidden repository, have won their first victory.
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

````markdown
```{star-wars-intro}
:logo: SPHINX STAR WARS INTRO
:logo-image: images/logo.svg

It is a period of documentation.
```
````
:::

:::{tab-item} reStructuredText
:sync: rst

```rst
.. star-wars-intro::
   :logo: SPHINX STAR WARS INTRO
   :logo-image: images/logo.svg

   It is a period of documentation.
```
:::
::::

:::::{div} demo
:style: "--at: 2.6s"

::::{div}
```{star-wars-intro}
:logo: SPHINX STAR WARS INTRO
:logo-image: images/logo.svg

It is a period of documentation. Rebel writers, striking
from a hidden repository, have won their first victory.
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

````markdown
```{star-wars-intro}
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
   :episode: Episode IV
   :subtitle: A New Release

   It is a period of documentation. Rebel writers, striking
   from a hidden repository, have won their first victory.
```
:::
::::

:::::{div} demo demo-2
:style: "--at: 12s"

::::{div}
Both

```{star-wars-intro}
:episode: Episode IV
:subtitle: A New Release

It is a period of documentation. Rebel writers, striking
from a hidden repository, have won their first victory.
```
::::

::::{div}
Only `subtitle`

```{star-wars-intro}
:subtitle: A New Release

It is a period of documentation. Rebel writers, striking
from a hidden repository, have won their first victory.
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

````markdown
```{star-wars-intro}
:duration: 60

It is a period of documentation. Rebel writers, striking
from a hidden repository, have won their first victory.
```
````
:::

:::{tab-item} reStructuredText
:sync: rst

```rst
.. star-wars-intro::
   :duration: 60

   It is a period of documentation. Rebel writers, striking
   from a hidden repository, have won their first victory.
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

It is a period of documentation. Rebel writers, striking
from a hidden repository, have won their first victory.
```
::::

::::{div}
Default

```{star-wars-intro}

It is a period of documentation. Rebel writers, striking
from a hidden repository, have won their first victory.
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

````markdown
```{star-wars-intro}
:height: 300px

It is a period of documentation. Rebel writers, striking
from a hidden repository, have won their first victory.
```
````
:::

:::{tab-item} reStructuredText
:sync: rst

```rst
.. star-wars-intro::
   :height: 300px

   It is a period of documentation. Rebel writers, striking
   from a hidden repository, have won their first victory.
```
:::
::::

:::::{div} demo demo-2
:style: "--at: 9s"

::::{div}
`:height: 300px`

```{star-wars-intro}
:height: 300px

It is a period of documentation. Rebel writers, striking
from a hidden repository, have won their first victory.
```
::::

::::{div}
Default (`480px`)

```{star-wars-intro}

It is a period of documentation. Rebel writers, striking
from a hidden repository, have won their first victory.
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

````markdown
```{star-wars-intro}
:align: center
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
   :align: center
   :episode: Episode IV
   :subtitle: A New Release

   It is a period of documentation. Rebel writers, striking
   from a hidden repository, have won their first victory.
```
:::
::::

:::::{div} demo demo-3
:style: "--at: 18s"

::::{div}
`left`

```{star-wars-intro}
:align: left
:episode: Episode IV
:subtitle: A New Release

It is a period of documentation. Rebel writers, striking
from a hidden repository, have won their first victory.
```
::::

::::{div}
`center`

```{star-wars-intro}
:align: center
:episode: Episode IV
:subtitle: A New Release

It is a period of documentation. Rebel writers, striking
from a hidden repository, have won their first victory.
```
::::

::::{div}
`justify` (default)

```{star-wars-intro}
:align: justify
:episode: Episode IV
:subtitle: A New Release

It is a period of documentation. Rebel writers, striking
from a hidden repository, have won their first victory.
```
::::
:::::

## Class and name

`class` adds CSS classes, and `name` lets you link to the crawl.

::::{tab-set}
:sync-group: markup

:::{tab-item} Markdown
:sync: md

````markdown
```{star-wars-intro}
:class: small-text
:name: opening

It is a period of documentation. Rebel writers, striking
from a hidden repository, have won their first victory.
```

See [the opening](#opening).
````
:::

:::{tab-item} reStructuredText
:sync: rst

```rst
.. star-wars-intro::
   :class: small-text
   :name: opening

   It is a period of documentation. Rebel writers, striking
   from a hidden repository, have won their first victory.

See :ref:`the opening <opening>`.
```
:::
::::

For example, this CSS makes the scrolling text of that crawl smaller. The text is
80px, or 35px on screens up to 720px wide, so the CSS leaves small screens as they
are:

```css
@media screen and (min-width: 721px) {
  .star-wars-intro.small-text .main-content {
    font-size: 48px;
  }
}
```

Save it as `_static/custom.css` and add it in `conf.py`:

```python
html_static_path = ["_static"]
html_css_files = ["custom.css"]
```

:::::{div} demo demo-2
:style: "--at: 14s"

::::{div}
`:class: small-text`

```{star-wars-intro}
:class: small-text

It is a period of documentation. Rebel writers, striking
from a hidden repository, have won their first victory.
```
::::

::::{div}
Default

```{star-wars-intro}

It is a period of documentation. Rebel writers, striking
from a hidden repository, have won their first victory.
```
::::
:::::

For slides, use `revealjs_static_path` and `revealjs_css_files` instead.
