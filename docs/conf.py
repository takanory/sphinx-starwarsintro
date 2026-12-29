import sys

from sphinx_starwarsintro import __version__

project = "sphinx-starwarsintro"
author = "Takanori Suzuki"
copyright = "2026, Takanori Suzuki"
version = release = __version__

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
html_title = f"{project} {release}"  # Shown below the logo in the sidebar.
html_static_path = ["_static"]
html_css_files = ["demo.css"]
html_js_files = ["demo.js"]
html_logo = "images/logo.svg"
html_favicon = "images/favicon.png"
html_last_updated_fmt = "%Y-%m-%d"

ogp_site_name = project
ogp_description_length = 200
# Cards generated for each page. They need a font with Japanese characters.
ogp_social_cards = {
    "image": "images/logo.png",  # SVG is not supported.
    "font": "Noto Sans CJK JP",
}
if sys.platform == "darwin":
    ogp_social_cards["font"] = "Hiragino Maru Gothic Pro"
elif sys.platform == "win32":
    ogp_social_cards["font"] = "MS Gothic"
