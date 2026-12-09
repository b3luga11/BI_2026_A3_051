# Airbnb price prediction · BI 2026 Assignment 3 · Group 051

TU Wien 188.429 Business Intelligence, Assignment 3 (Data Analytics).
Student A: Philipp Fischer (12217908) · Student B: Hanno Kügler (12318979)

We predict the price of an Airbnb listing for two guests and two nights (`realSum`, EUR) in ten European cities. Data: Gyódi & Nawaro (2021), doi:10.5281/zenodo.4446043, CC BY 4.0.

## Files

- `BI2026_gr051_airbnb.boxology`: the pipeline drawn in Tool4Boxology (https://t4b.komunitech.id)
- `airbnb_price_prediction.ipynb`: the notebook exported from the drawing, our code between the YOUR CODE markers
- `airbnb_price_prediction.ttl`, `beam-core.ttl`, `bi-course.ttl`: project model and vocabularies from the export
- `airbnb_prices_european_cities.zip`: the 20 original CSV files, unchanged (checksums in `zenodo_md5.txt`)
- `provenance/<run id>/`: the PROV-O trace of every run
- `figures/`, `report/`: figures and the ACM report
- `export_notebook.py`: re-exports the notebook after the drawing changed, keeping our code
- `build_zip.py`: builds the submission ZIP

## Running

`pip install -r requirements.txt`, then open the notebook.
Interim submission (sections 1 to 3): run from the top through `03_featureEngineering`, then the Compile-results cell. Cells 04 to 08 need the model and follow for the final submission.
Test runs with `BEAM_TRIPLESTORE=off`, so nothing is sent to the course triplestore. The final run before a submission runs without it.

## License

Code MIT, text, figures, drawing and traces CC BY 4.0, data CC BY 4.0. See `LICENSE.md`.
