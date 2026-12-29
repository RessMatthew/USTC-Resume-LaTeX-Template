PYTHON ?= python3
SKILL := skills/ustc-resume
PAGES ?= 1

.PHONY: check test template
check:
	$(PYTHON) $(SKILL)/scripts/build_and_check.py $(if $(SOURCE),"$(SOURCE)") --pages "$(PAGES)"

test:
	$(PYTHON) -m unittest discover -s tests -v

# Keep the archive flat so online editors find resume.tex at its root.
template:
	mkdir -p build
	cd $(SKILL)/assets/template && $(PYTHON) -m zipfile -c ../../../../build/ustc-resume.zip \
		resume.tex cls sty image ../../LICENSE
