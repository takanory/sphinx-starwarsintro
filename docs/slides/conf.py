from typing import ClassVar

from docutils import nodes
from pygments.lexer import RegexLexer, bygroups
from pygments.token import Generic, Name, Operator, Punctuation, Text
from sphinx.writers.html5 import HTML5Translator

project = "sphinx-starwarsintro slides"
author = "Takanori Suzuki"

extensions = ["myst_parser", "sphinx_revealjs", "sphinx_starwarsintro"]
exclude_patterns = ["_build"]
pygments_style = "monokai"

revealjs_style_theme = "night"
revealjs_static_path = ["_static"]
revealjs_css_files = ["pygments.css", "slides.css"]
# Go through every slide with the left and right keys.
revealjs_script_conf = {"navigationMode": "linear"}


class MystLexer(RegexLexer):
    """Highlight MyST directives, which the Markdown lexer of Pygments does not know."""

    tokens: ClassVar = {
        "root": [
            (r"^#+ .*", Generic.Heading),
            (r"^(```\{)(.+)(\})", bygroups(Punctuation, Operator.Word, Punctuation)),
            (r"^:[\w-]+:", Name.Class),
            (r".+?|\n", Text),
        ]
    }


def setup(app):
    app.add_lexer("myst", MystLexer)
    # Highlight code with Pygments, as in HTML documents. sphinx-revealjs leaves it
    # to a Reveal.js plugin, which does not support reStructuredText.
    app.add_node(
        nodes.literal_block,
        override=True,
        revealjs=(HTML5Translator.visit_literal_block, None),
    )
