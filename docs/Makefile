SPHINXBUILD ?= sphinx-build
SPHINXOPTS  ?=
BUILDDIR    ?= _build

.PHONY: html revealjs clean

html:
	$(SPHINXBUILD) -b html $(SPHINXOPTS) . $(BUILDDIR)/html

# The HTML documentation embeds the slides, so build them inside it.
revealjs:
	$(SPHINXBUILD) -b revealjs $(SPHINXOPTS) slides $(BUILDDIR)/html/slides

clean:
	rm -rf $(BUILDDIR)
