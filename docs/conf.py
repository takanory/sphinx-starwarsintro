project = "sphinx-starwarsintro"
author = "Takanori Suzuki"
copyright = "2026, Takanori Suzuki"

extensions = [
    "myst_parser",
    "sphinx_copybutton",
    "sphinx_design",
    "sphinxext.opengraph",
    "sphinx_starwarsintro",
]
# The slides are a separate project, built into the "slides" directory.
exclude_patterns = ["_build", "slides"]

myst_enable_extensions = ["colon_fence", "deflist"]
myst_heading_anchors = 3

html_theme = "furo"
html_title = project
html_static_path = ["_static"]
html_css_files = ["demo.css"]
html_js_files = ["demo.js"]
html_logo = "images/logo.svg"
html_theme_options = {"sidebar_hide_name": True}  # The logo shows the name.

ogp_site_name = project
ogp_description_length = 200
