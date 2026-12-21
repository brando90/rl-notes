PYTHON ?= python3
LATEXMK ?= latexmk
PAPER := paper_latex_and_notes
MAIN := $(PAPER)/rl_notes/00_main.tex
READERS := $(PYTHON) $(PAPER)/support/readers.py
.PHONY: all book check test clean examples check-readers
all: book

book:
	$(LATEXMK) -cd -pdf -interaction=nonstopmode -halt-on-error -file-line-error -outdir=../../build $(MAIN)
	$(READERS)

test:
	$(PYTHON) -m unittest discover -s tests -v

check-readers:
	$(READERS) --check

check:
ifeq ($(GITHUB_ACTIONS),true)
	$(MAKE) check-readers
endif
	$(MAKE) book test
	$(PYTHON) $(PAPER)/support/check_book.py
	$(MAKE) check-readers

examples:
	$(PYTHON) src/examples/evaluation.py
	$(PYTHON) src/examples/policy_gradient.py
	$(PYTHON) src/examples/language_environment.py
	$(PYTHON) src/examples/mixed_signal.py

clean:
	$(LATEXMK) -cd -C -outdir=../../build $(MAIN)
