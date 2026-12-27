# sphinx-starwarsintro

A Sphinx extension that shows a Star Wars-style opening crawl in Sphinx
documents and [sphinx-revealjs](https://github.com/attakei/sphinx-revealjs)
slides.

The effect comes from
[starwarsintro.css](https://goboldlyforward.github.io/starwarsintro/), which is
loaded from a CDN. No JavaScript is needed.

## Installation

The package is not on PyPI yet. Install it from GitHub:

```bash
pip install git+https://github.com/takanory/sphinx-starwarsintro.git
```

It requires Python 3.9 or later and Sphinx 7 or later.

## Usage

Add the extension to `conf.py`:

```python
extensions = [
    "sphinx_revealjs",  # only if you make slides
    "sphinx_starwarsintro",
]
```

Then use the `star-wars-intro` directive:

```rst
.. star-wars-intro::
   :intro-text: A long time ago in a galaxy far, far away....
   :logo: SPHINX
   :episode: Episode IV
   :subtitle: A New Release

   It is a period of **documentation**. Rebel writers, striking
   from a hidden repository, have won their first victory.
```

The body is required and is parsed as normal reStructuredText.

### Options

All options can be omitted.

| Option | Description | Default |
| --- | --- | --- |
| `:intro-text:` | Blue text shown first | not shown |
| `:logo:` | Logo text, or the alternative text when `:logo-image:` is set | not shown |
| `:logo-image:` | Path to a logo image, resolved like the `image` directive | not shown |
| `:episode:` | First line of the heading | not shown |
| `:subtitle:` | Second line of the heading | not shown |
| `:duration:` | Whole seconds the text takes to scroll; smaller is faster | `120` (`100` on screens up to 720px wide) |
| `:height:` | Height, such as `480px`; the unit defaults to `px` | `480px`, or `700px` in slides |
| `:align:` | `left`, `center` or `justify` | `justify` |
| `:class:` | Additional CSS classes | none |
| `:name:` | Reference name | none |

### Slides

The crawl may start before its slide is shown, because Reveal.js prepares nearby
slides in advance. To show it without the section title, put it after a `revealjs-break`:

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

If you keep the section title, the bottom of the crawl is cut off at the default
height. Set `:height: 580px` to fit both on the slide. Set `:height:` as well if
you changed the slide height in `revealjs_script_conf`.

### Configuration

| Name | Description |
| --- | --- |
| `starwarsintro_css_url` | URL of `starwarsintro.css`. The default is version 1.1.0 on jsDelivr. |

To work offline, put `starwarsintro.css` and its `img/stars-bg.jpg` in a static
directory (`html_static_path`, or `revealjs_static_path` for slides), keeping
their relative paths, and set the path inside that directory:

```python
starwarsintro_css_url = "starwarsintro.css"
```

## Notes

- In HTML documents the crawl starts when the page is loaded, so place it near
  the top of the page.
- LaTeX, text, man, Texinfo and EPUB output contains the text without the
  effect.

## Development

```bash
python3 -m venv .venv
.venv/bin/pip install -e '.[test]'
.venv/bin/pytest
.venv/bin/sphinx-build -b revealjs example example/_build/revealjs
```

## License

[MIT](LICENSE). starwarsintro.css is made by
[Go Boldly Forward](https://github.com/GoBoldlyForward/starwarsintro) and is
also under the MIT License.

This is an unofficial fan project. It is not affiliated with or endorsed by
Lucasfilm or Disney. Star Wars is a trademark of Lucasfilm Ltd.
