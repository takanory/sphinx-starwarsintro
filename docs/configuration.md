---
og:description: Settings of sphinx-starwarsintro, how to use it offline, and what other output formats contain.
---

# Configuration

## Settings

Set these in `conf.py`:

`starwarsintro_css_url`
: URL of `starwarsintro.css`. The default is version 1.1.0 on
  [jsDelivr](https://www.jsdelivr.com/package/npm/@goboldlyforward/starwarsintro).

The stylesheet is loaded only on pages that contain a crawl.

## Work offline

To avoid the CDN, put the files from
[the package](https://cdn.jsdelivr.net/npm/@goboldlyforward/starwarsintro@1.1.0/)
in your static directory, keeping their relative paths:

```{code-block} text
_static/
├── starwarsintro.css
└── img/
    └── stars-bg.jpg
```

Then set the path inside that directory:

```{code-block} python
html_static_path = ["_static"]
starwarsintro_css_url = "starwarsintro.css"
```

For slides, use `revealjs_static_path` instead of `html_static_path`.

## Other output formats

LaTeX, text, man, Texinfo and EPUB output contains the text without the effect.
