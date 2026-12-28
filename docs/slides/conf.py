from docutils import nodes
from sphinx.writers.html5 import HTML5Translator

project = "sphinx-starwarsintro slides"
author = "Takanori Suzuki"

extensions = ["myst_parser", "sphinx_revealjs", "sphinx_starwarsintro"]
exclude_patterns = ["_build"]
pygments_style = "dracula"

revealjs_style_theme = "dracula"
revealjs_css_files = ["pygments.css"]


def setup(app):
    # Highlight code with Pygments, as in HTML documents. sphinx-revealjs leaves it
    # to a Reveal.js plugin, which does not support reStructuredText.
    app.add_node(
        nodes.literal_block,
        override=True,
        revealjs=(HTML5Translator.visit_literal_block, None),
    )
