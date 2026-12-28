# Star Wars Intro

**sphinx-starwarsintro** shows a Star Wars-style opening crawl in your slides.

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

## Without the title

In Markdown:

````markdown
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

## Without the title

In reStructuredText:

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

## Opening

```{revealjs-break}
:notitle:
```

```{star-wars-intro}
:episode: Episode V
:subtitle: The Build Strikes Back

It is a dark time for the documentation.
```

## With the title

In Markdown:

````markdown
## Final episode

```{star-wars-intro}
:height: 580px
:episode: Episode VI
:subtitle: Return of the Docs

The writers have returned to their repository.
```
````

## With the title

In reStructuredText:

```rst
Final episode
-------------

.. star-wars-intro::
   :height: 580px
   :episode: Episode VI
   :subtitle: Return of the Docs

   The writers have returned to their repository.
```

## Final episode

```{star-wars-intro}
:height: 580px
:episode: Episode VI
:subtitle: Return of the Docs

The writers have returned to their repository.
```

## Learn more

See the documentation for all options:

<a href="https://sphinx-starwarsintro.readthedocs.io/" target="_blank">sphinx-starwarsintro.readthedocs.io</a>

## Give it a star ⭐

If you like it, please star it on GitHub:

<div style="zoom: 2.5">
<a class="github-button" href="https://github.com/takanory/sphinx-starwarsintro" data-icon="octicon-star" data-size="large" aria-label="Star takanory/sphinx-starwarsintro on GitHub" target="_blank">Star</a>
</div>

<script async src="https://buttons.github.io/buttons.js"></script>
