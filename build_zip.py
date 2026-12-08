"""Build and check the TUWEL archive: python build_zip.py  ->  BI2026_gr051_12217908_12318979.zip"""
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAME = "BI2026_gr051_12217908_12318979"
FILES = ["airbnb_price_prediction.ipynb", "airbnb_price_prediction.ttl", "beam-core.ttl", "bi-course.ttl",
         "BI2026_gr051_airbnb.boxology", "airbnb_prices_european_cities.zip", "zenodo_md5.txt", "export_notebook.py",
         "requirements.txt", "LICENSE.md", "README.md", f"report/{NAME}.pdf"]
FOLDERS = ["provenance", "figures"]

problems = [f"missing: {f}" for f in FILES if not (HERE / f).is_file()]
runs = [d for d in (HERE / "provenance").glob("*") if d.is_dir()]
if not any((d / "execution_bundle.ttl").is_file() for d in runs):
    problems.append("provenance/ has no run with an execution_bundle.ttl (run the notebook to the end)")
if problems:
    raise SystemExit("NOT READY\n  " + "\n  ".join(problems))

with zipfile.ZipFile(HERE / f"{NAME}.zip", "w", zipfile.ZIP_DEFLATED) as archive:
    archive.write(HERE / f"report/{NAME}.pdf", f"{NAME}.pdf")          # report at the top, same name as the zip
    for f in FILES[:-1]:
        archive.write(HERE / f, f)
    for folder in FOLDERS:
        for p in sorted((HERE / folder).rglob("*")):
            if p.is_file() and p.name != ".DS_Store" and "__pycache__" not in p.parts:
                archive.write(p, p.relative_to(HERE).as_posix())
print(f"READY: {NAME}.zip, {len(runs)} provenance run(s)")
