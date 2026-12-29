project = "sphinx-starwarsintro slides"
author = "Takanori Suzuki"

extensions = ["myst_parser", "sphinx_revealjs", "sphinx_starwarsintro"]
exclude_patterns = ["_build"]
html_favicon = "../images/favicon.png"

revealjs_style_theme = "black"
revealjs_static_path = ["_static"]
revealjs_css_files = ["revealjs/plugin/highlight/monokai.css", "slides.css"]
revealjs_script_plugins = [
    {"name": "RevealHighlight", "src": "revealjs/plugin/highlight/highlight.js"},
]
