SPHINXBUILD ?= sphinx-build
SPHINXOPTS  ?=
BUILDDIR    ?= _build
CHROME      ?= /Applications/Google Chrome.app/Contents/MacOS/Google Chrome

.PHONY: html revealjs og-images clean

html:
	$(SPHINXBUILD) -b html $(SPHINXOPTS) . $(BUILDDIR)/html

# The HTML documentation embeds the slides, so build them inside it.
revealjs:
	$(SPHINXBUILD) -b revealjs $(SPHINXOPTS) slides $(BUILDDIR)/html/slides

# Run this after changing og/card.html or the logo, and commit the images.
og-images:
	for lang in en ja; do \
		"$(CHROME)" --headless --hide-scrollbars --force-device-scale-factor=1 \
			--window-size=1200,630 --screenshot="$(CURDIR)/_static/og-$$lang.png" \
			"file://$(CURDIR)/og/card.html?$$lang" || exit 1; \
	done

clean:
	rm -rf $(BUILDDIR)
