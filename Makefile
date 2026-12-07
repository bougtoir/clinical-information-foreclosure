# Single entry point: `make all` (public build + QC). Private letters: `make private PRIVATE_DIR=... PRIVATE_OUT=...`
PY ?= python3
PRIVATE_DIR_ABS := $(abspath $(PRIVATE_DIR))
PRIVATE_OUT_ABS := $(abspath $(PRIVATE_OUT))
all: qc
build:
	cd scripts && $(PY) fig.py && $(PY) build.py && $(PY) blacken.py ../output/MANUSCRIPT_JAMIA_FINAL.docx
qc: build
	cd scripts && $(PY) qc_synthetic_median.py && $(PY) qc_docx.py && $(PY) qc_ledger.py && PRIVATE_OUT= $(PY) qc_ai_disclosure.py
refcheck: build
	cd scripts && $(PY) qc_crossref.py
private: build
	test -f scripts/cover.py -a -f scripts/response.py || (echo "private scripts are not distributed in the public mirror"; exit 1)
	test -f "$(PRIVATE_DIR_ABS)/REVIEWS_ORIGINAL.txt" || (echo "PRIVATE_DIR must contain REVIEWS_ORIGINAL.txt"; exit 1)
	cd scripts && PRIVATE_DIR="$(PRIVATE_DIR_ABS)" PRIVATE_OUT="$(PRIVATE_OUT_ABS)" $(PY) cover.py && PRIVATE_DIR="$(PRIVATE_DIR_ABS)" PRIVATE_OUT="$(PRIVATE_OUT_ABS)" $(PY) response.py
	cd scripts && $(PY) blacken.py "$(PRIVATE_OUT_ABS)/COVER_LETTER_JAMIA_FINAL.docx" "$(PRIVATE_OUT_ABS)/RESPONSE_TO_PREVIOUS_REVIEWERS.docx"
	cd scripts && PRIVATE_OUT="$(PRIVATE_OUT_ABS)" $(PY) qc_ai_disclosure.py
.PHONY: all build qc refcheck private
