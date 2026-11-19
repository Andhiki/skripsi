# Build the proposal with latexmk (TinyTeX) and preview in SumatraPDF.
# Run from the repository root inside WSL.

# Put TinyTeX on PATH for the recipes (no-op if latexmk is already there).
TINYTEX_BIN := $(firstword $(wildcard $(HOME)/.TinyTeX/bin/*))
ifneq ($(TINYTEX_BIN),)
export PATH := $(TINYTEX_BIN):$(PATH)
endif

LATEXMK := latexmk
TEX     := content/proposal/main.tex
PDF     := content/proposal/main.pdf
PROG    := content/progress/main.tex
PROGPDF := content/progress/main.pdf
FLAGS   := -cd -pdf -synctex=1 -interaction=nonstopmode -file-line-error
SUMATRA := /mnt/c/Users/LENOVO/AppData/Local/SumatraPDF/SumatraPDF.exe
MDDIR   := tmp/markdown

.PHONY: help build rebuild watch view progress markdown publish-pdf install-hooks clean

help:
	@echo "make build   - compile the proposal once (latexmk -pdf)"
	@echo "make view    - open the PDF in SumatraPDF (reuses the window)"
	@echo "make watch   - recompile on save (latexmk -pvc), Ctrl+C to stop"
	@echo "make progress- build the progress report (content/progress)"
	@echo "make markdown- convert proposal/progress to Markdown (needs pandoc)"
	@echo "make publish-pdf - copy PDFs to docs/pdf for GitHub review"
	@echo "make install-hooks - aktifkan pre-push build check"
	@echo "make rebuild - clean then build (use when latexmk refuses to retry)"
	@echo "make clean   - remove build artifacts"

build:
	$(LATEXMK) $(FLAGS) $(TEX)

rebuild:
	$(LATEXMK) -cd -C $(TEX)
	$(LATEXMK) $(FLAGS) $(TEX)

progress:
	$(LATEXMK) $(FLAGS) $(PROG)

markdown:
	mkdir -p $(MDDIR)
	python3 scripts/build_markdown.py $(TEX) $(MDDIR)/proposal.md
	python3 scripts/build_markdown.py $(PROG) $(MDDIR)/progress.md

publish-pdf: build progress
	mkdir -p docs/pdf
	cp $(PDF) docs/pdf/proposal.pdf
	cp $(PROGPDF) docs/pdf/progress.pdf
	@echo "PDF review copies updated: docs/pdf/"

install-hooks:
	git config core.hooksPath .githooks
	chmod +x .githooks/pre-push
	@echo "Git hooks aktif: .githooks/pre-push"

view:
	$(SUMATRA) -reuse-instance "$$(wslpath -w $(abspath $(PDF)))"

watch:
	$(LATEXMK) -pvc -view=none $(FLAGS) $(TEX)

clean:
	$(LATEXMK) -cd -C $(TEX)
	$(LATEXMK) -cd -C $(PROG)
	rm -f content/proposal/main.nlo content/proposal/main.nls
	rm -rf $(MDDIR)
