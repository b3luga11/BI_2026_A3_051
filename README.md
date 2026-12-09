# A3 (DM-1) · Airbnb price prediction · Group 051

TU Wien 188.429 Business Intelligence, Assignment 3 (Data Analytics, CRISP-DM with provenance).
**Student A: Philipp Fischer (12217908) · Student B: Hanno Kügler (12318979)**

We predict the price of an Airbnb listing for two guests and two nights (`realSum`, EUR) in ten European cities, so that a host-support service can suggest a fair price. Data: Gyódi & Nawaro (2021), [doi:10.5281/zenodo.4446043](https://doi.org/10.5281/zenodo.4446043), CC BY 4.0.

| File | What it is |
|---|---|
| `BI2026_gr051_airbnb.boxology` | our T4B drawing (open in https://t4b.komunitech.id) |
| `airbnb_price_prediction.ipynb` | the notebook exported from the drawing; our code sits between the YOUR CODE markers |
| `airbnb_price_prediction.ttl`, `beam-core.ttl`, `bi-course.ttl` | project model and vocabularies from the export |
| `airbnb_prices_european_cities.zip` | the 20 original CSV files, unchanged (checksums in `zenodo_md5.txt`) |
| `provenance/<run id>/` | PROV-O trace of every run, never delete anything here |
| `figures/` | figures the cells write, used in the report |
| `report/` | ACM report (LaTeX) |
| `docs/A3_PLAN.md` | who does what, deadlines, checklist, decisions |
| `export_notebook.py` | re-export the notebook after the drawing changed, keeping our code |
| `build_zip.py` | build and check the submission ZIP |

Run: `pip install -r requirements.txt`, then open the notebook. **Interim submission (sections 1–3): do not Run All.** Run from the top through `03_featureEngineering`, then the Compile-results cell; cells 04–08 need the model and stay for January (otherwise 06 fails and the failed run lands in `provenance/`). Final submission: Run All. For test runs set `BEAM_TRIPLESTORE=off` (nothing is sent to the course triplestore); the final run before a submission runs without it.

License: code MIT, text/figures/drawing/traces CC BY 4.0, see `LICENSE.md`.

## Working on this repo (group rules)

Roles: **A = Philipp, B = Hanno.** Git: pull → work → pull → push, small commits, English messages.

1. Code only between `# >>> YOUR CODE >>>` and `# <<< YOUR CODE <<<` in the notebook. Drawing changed → `python export_notebook.py --keep airbnb_price_prediction.ipynb`.
2. Every cell states who did it with `s.associatedWith("res:student_a")` or `"res:student_b"`; decisions and interpretations go into `s.note(...)`.
3. Never clean up or delete anything in `provenance/`, failed runs stay too.
4. Test runs with `BEAM_TRIPLESTORE=off`; the final run before a submission runs without it.
