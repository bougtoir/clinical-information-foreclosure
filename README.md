# Who may discard clinical information?

Source, build code, and audits for a Perspective on irreversible reduction of captured clinical information (monitor waveforms, unprocessed mammograms, CT raw data) and a foreclosure assessment with Necessity, Proportionality, and Authority & Accountability tests. There is no empirical analysis; statistical reproduction is not applicable.

## Reproduce
```
pip install -r requirements.txt   # Python 3.10+
make all        # figure, manuscript TXT/DOCX, counts, QC
make refcheck   # Crossref / official-URL reference audit (network)
```
Inputs: `src/manuscript_src.md` (text with `[@key]` citations), `src/refs.py` (references, Tables 1–2, legend, alt text).
Outputs (`output/`): `MANUSCRIPT_JAMIA_FINAL.{docx,txt}`, `FIGURE_1.{svg,png}`, `counts.json` (word, abstract, table, figure, reference counts computed by `build.py`, which asserts the journal limits), `order.txt`.
QC (`qc/`): `docx_qc.json` (run newlines, fonts, colours, OMML, tables, citation order, DOCX/TXT agreement), `synthetic_median_test.json` (synthetic illustration that a 5-sample median is many-to-one; not clinical data), `LEDGER_VERIFICATION.csv`, `REFERENCE_AUDIT.csv`.

## Evidence
`evidence/ACQUISITION_LEDGER.csv` lists each source with URL, retrieval time (UTC), size, and SHA-256. Source files are not redistributed (manufacturer documents and journal pages are copyrighted); `qc_ledger.py` verifies a local copy when `EVIDENCE_DIR` is set and otherwise reports `NOT_AVAILABLE_LOCALLY`.

## Private material
The cover letter, the response to previous reviews, and the review text are not part of this repository.
