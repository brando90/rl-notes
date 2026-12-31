PYTHON ?= python3
LATEXMK ?= latexmk
PAPER := paper_latex_and_notes
AUTHOR := $(PAPER)/author_edition/00_main.tex
AUTHOR_CHECK := $(PYTHON) $(PAPER)/support/check_notation.py
MEGA_CHECK := $(PYTHON) $(PAPER)/support/check_mega_report.py
MAIN := $(PAPER)/rl_notes/00_main.tex
READERS := $(PYTHON) $(PAPER)/support/readers.py
.PHONY: all book check test clean examples check-readers author-edition check-author check-author-readers mega-report check-mega-report
COMPANION := $(PYTHON) $(PAPER)/support/check_companion.py
VERIFY := experiments/08_anarres_verifier_denominators_start_30Dec2026/expt_v1/verify_numbers.py
.PHONY: companion compile-companion check-companion
TUTORIAL := $(PYTHON) $(PAPER)/support/tutorial.py
CREDIT := experiments/09_one_reward_tutorial_start_30Dec2026/expt_v1/verify_numbers.py
.PHONY: compile-tutorial tutorial check-tutorial
all: book

compile-tutorial:
	$(LATEXMK) -cd -pdf -interaction=nonstopmode -halt-on-error -file-line-error -outdir=../../build/tutorial $(PAPER)/notes/one-reward.tex

tutorial: compile-tutorial
	$(TUTORIAL) --publish

check-tutorial:
	$(TUTORIAL) --check
	$(PYTHON) $(CREDIT)

compile-companion:
	$(LATEXMK) -cd -pdf -interaction=nonstopmode -halt-on-error -file-line-error -outdir=../../build/companion $(PAPER)/notes/verifier-denominators.tex

companion: compile-companion
	$(COMPANION) --publish

check-companion: compile-companion
	$(COMPANION)
	$(COMPANION) --built
	$(PYTHON) $(VERIFY)

book:
	$(LATEXMK) -cd -pdf -interaction=nonstopmode -halt-on-error -file-line-error -outdir=../../build $(MAIN)
	$(READERS)

author-edition:
	$(LATEXMK) -cd -pdf -interaction=nonstopmode -halt-on-error -file-line-error -outdir=../../build/author $(AUTHOR)
	$(AUTHOR_CHECK) --publish

check-author-readers:
	$(AUTHOR_CHECK) --check-readers

check-author: author-edition
	$(AUTHOR_CHECK)

test:
	$(PYTHON) -m unittest discover -s tests -v

check-readers:
	$(READERS) --check

mega-report:
	$(MEGA_CHECK) --build

check-mega-report:
	$(MEGA_CHECK)

check:
	$(MAKE) check-tutorial
ifeq ($(GITHUB_ACTIONS),true)
	$(MAKE) check-readers check-author-readers check-mega-report
endif
	$(MAKE) book check-author check-mega-report check-companion test
	# Build the combined reader after both editions have their new PDF hashes.
	$(MAKE) tutorial
	$(PYTHON) $(PAPER)/support/check_book.py
	$(MAKE) check-readers check-author-readers check-tutorial

examples:
	$(PYTHON) src/examples/evaluation.py
	$(PYTHON) src/examples/policy_gradient.py
	$(PYTHON) src/examples/language_environment.py
	$(PYTHON) src/examples/mixed_signal.py

clean:
	$(LATEXMK) -cd -C -outdir=../../build $(MAIN)
	$(LATEXMK) -cd -C -outdir=../../build/author $(AUTHOR)
