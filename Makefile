# Build the proposal with latexmk (TinyTeX) and preview in SumatraPDF.
# Run from the repository root inside WSL.

# Put TinyTeX on PATH for the recipes (no-op if latexmk is already there).
TINYTEX_BIN := $(firstword $(wildcard $(HOME)/.TinyTeX/bin/*))
ifneq ($(TINYTEX_BIN),)
export PATH := $(TINYTEX_BIN):$(PATH)
endif

# Cari kelas resmi tanpa menulis path relatif di \documentclass, agar tidak
# memicu warning "requested class ... but the class provides ...".
TEXINPUTS := $(abspath template/cls):$(TEXINPUTS)
export TEXINPUTS

LATEXMK := latexmk
TEX     := content/proposal/main.tex
PDF     := content/proposal/main.pdf
PROG    := content/progress/main.tex
PROGPDF := content/progress/main.pdf
SKRIPSI := content/skripsi/main.tex
SKRIPSIPDF := content/skripsi/main.pdf
FLAGS   := -cd -pdf -synctex=1 -interaction=nonstopmode -file-line-error
SUMATRA := /mnt/c/Users/LENOVO/AppData/Local/SumatraPDF/SumatraPDF.exe
MDDIR   := tmp/markdown

.PHONY: help build rebuild watch view progress skripsi presentation presentation-proposal slides markdown publish-pdf install-hooks clean

help:
	@echo "make build   - compile the proposal once (latexmk -pdf)"
	@echo "make view    - open the PDF in SumatraPDF (reuses the window)"
	@echo "make watch   - recompile on save (latexmk -pvc), Ctrl+C to stop"
	@echo "make progress- build the progress report (content/progress)"
	@echo "make skripsi - build the thesis (content/skripsi/main.tex)"
	@echo "make presentation - build the Seminar Hasil deck (presentation/skripsi)"
	@echo "make presentation-proposal - build the Seminar Proposal deck (presentation/proposal)"
	@echo "make slides  - build all available presentation decks"
	@echo "make markdown- convert proposal/progress/skripsi to Markdown (needs pandoc)"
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

skripsi:
	@if [ ! -f "$(SKRIPSI)" ]; then \
		echo "content/skripsi/main.tex belum ada."; \
		exit 1; \
	fi
	$(LATEXMK) $(FLAGS) $(SKRIPSI)

presentation:
	$(MAKE) -C presentation/skripsi build

presentation-proposal:
	$(MAKE) -C presentation/proposal build

slides:
	$(MAKE) -C presentation/proposal build
	$(MAKE) -C presentation/skripsi build
	@if [ -f presentation/sidang/main.tex ]; then \
		$(MAKE) -C presentation/sidang build; \
	else \
		echo "presentation/sidang belum ada; deck sidang dilewati."; \
	fi

markdown:
	mkdir -p $(MDDIR)
	python3 scripts/build_markdown.py $(TEX) $(MDDIR)/proposal.md
	python3 scripts/build_markdown.py $(PROG) $(MDDIR)/progress.md
	@if [ -f "$(SKRIPSI)" ]; then \
		python3 scripts/build_markdown.py $(SKRIPSI) $(MDDIR)/skripsi.md; \
	else \
		echo "content/skripsi/main.tex belum ada; skripsi.md dilewati"; \
	fi

publish-pdf: build progress
	mkdir -p docs/pdf
	cp $(PDF) docs/pdf/proposal.pdf
	cp $(PROGPDF) docs/pdf/progress.pdf
	@if [ -f "$(SKRIPSI)" ]; then \
		$(MAKE) skripsi; \
		cp $(SKRIPSIPDF) docs/pdf/skripsi.pdf; \
	else \
		echo "content/skripsi/main.tex belum ada; skripsi.pdf dilewati"; \
	fi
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
	@if [ -f "$(SKRIPSI)" ]; then $(LATEXMK) -cd -C $(SKRIPSI); fi
	$(MAKE) -C presentation/skripsi clean
	$(MAKE) -C presentation/proposal clean
	@if [ -f presentation/sidang/Makefile ]; then $(MAKE) -C presentation/sidang clean; fi
	rm -f content/proposal/main.nlo content/proposal/main.nls
	rm -rf $(MDDIR)
