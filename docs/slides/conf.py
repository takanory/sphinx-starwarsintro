project = "sphinx-starwarsintro slides"
author = "Takanori Suzuki"

extensions = ["myst_parser", "sphinx_revealjs", "sphinx_starwarsintro"]
exclude_patterns = ["_build"]

revealjs_style_theme = "night"
# Go through every slide with the left and right keys.
revealjs_script_conf = {"navigationMode": "linear"}
