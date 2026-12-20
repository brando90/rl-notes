PYTHON ?= python3
LATEXMK ?= latexmk
.PHONY: all book check test clean examples
all: book

book:
	$(LATEXMK) -cd -pdf -interaction=nonstopmode -halt-on-error -file-line-error -outdir=../build book/main.tex
	cp build/main.pdf rl-notes.pdf

test:
	$(PYTHON) -m unittest discover -s tests -v

check: book test
	$(PYTHON) scripts/check_book.py

examples:
	$(PYTHON) examples/evaluation.py
	$(PYTHON) examples/policy_gradient.py
	$(PYTHON) examples/language_environment.py

clean:
	$(LATEXMK) -cd -C -outdir=../build book/main.tex
