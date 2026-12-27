---
og:description: A Star Wars-style opening crawl in a Sphinx HTML document, with its source in reStructuredText and Markdown.
---

# HTML example

```{star-wars-intro}
:intro-text: A long time ago in a galaxy far, far away....
:logo: SPHINX DOCS
:logo-image: images/logo.svg
:episode: Episode IV
:subtitle: A New Release
:duration: 60

It is a period of **documentation**. Rebel writers, striking
from a hidden repository, have won their first victory.

During the battle, they managed to publish the secret plans
to the ultimate [extension](https://www.sphinx-doc.org/).
```

Reload the page to play the crawl again. It is written like this:

::::{tab-set}
:sync-group: markup

:::{tab-item} reStructuredText
:sync: rst

```rst
.. star-wars-intro::
   :intro-text: A long time ago in a galaxy far, far away....
   :logo: SPHINX DOCS
   :logo-image: images/logo.svg
   :episode: Episode IV
   :subtitle: A New Release
   :duration: 60

   It is a period of **documentation**. Rebel writers, striking
   from a hidden repository, have won their first victory.

   During the battle, they managed to publish the secret plans
   to the ultimate `extension <https://www.sphinx-doc.org/>`_.
```
:::

:::{tab-item} Markdown
:sync: md

````markdown
```{star-wars-intro}
:intro-text: A long time ago in a galaxy far, far away....
:logo: SPHINX DOCS
:logo-image: images/logo.svg
:episode: Episode IV
:subtitle: A New Release
:duration: 60

It is a period of **documentation**. Rebel writers, striking
from a hidden repository, have won their first victory.

During the battle, they managed to publish the secret plans
to the ultimate [extension](https://www.sphinx-doc.org/).
```
````
:::
::::

## Where to put it

The crawl starts when the page is loaded, not when it is scrolled into view. Put
it near the top of the page, and use only one on each page.
