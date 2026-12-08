"""Export the CRISP-DM notebook from our T4B drawing, without clicking through the website.

Does the same as Export -> CRISP-DM notebook in https://t4b.komunitech.id:
sends the drawing and the download form to the T4B server and unpacks the zip here.

    python export_notebook.py                      # first export
    python export_notebook.py --keep <notebook>    # drawing changed: keep our code ("Keep my code")
"""
import argparse, io, json, zipfile
from pathlib import Path
import requests

HERE = Path(__file__).resolve().parent
DRAWING = HERE / "BI2026_gr051_airbnb.boxology"
API = "https://t4b.komunitech.id/api/crisp-dm/notebook"
PROCESS_TYPES = {"Process", "Transform", "Engineer", "Train", "Deduce", "Data", "Model"}

args = argparse.ArgumentParser()
args.add_argument("--keep", help="notebook whose code should be kept")
args = args.parse_args()

drawing = json.loads(DRAWING.read_text())
nodes = drawing["nodeDataArray"]
cards = {n["key"]: n for n in nodes if n.get("category") == "beamCard"}
annotation = lambda n: {k: n[k] for k in ("key", "name", "label", "subtext", "contextType", "props") if k in n}
links = drawing["linkDataArray"]
boxology = {
    "id": drawing["modelData"]["boxologyId"],
    "label": drawing["modelData"]["boxologyLabel"],
    "annotations": [annotation(n) for n in cards.values()],
    "annotationLinks": [{"from": l["from"], "to": l["to"],
                         "fromType": cards[l["from"]]["type"], "toType": cards[l["to"]]["type"],
                         "fromIsAnnotation": True, "toIsAnnotation": True}
                        for l in links if l.get("category") == "annotation"],
    "workflowLinks": [{"from": l["from"], "to": l["to"]} for l in links if l.get("category") != "annotation"],
    "nodeDataArray": [n for n in nodes if n["type"] in PROCESS_TYPES],
}
form = drawing["modelData"]["crispDm"]

files = {"notebook": open(args.keep, "rb")} if args.keep else None
reply = requests.post(API, data={"payload": json.dumps({"boxology": boxology, "form": form})}, files=files, timeout=60)
if reply.status_code != 200:
    raise SystemExit(f"T4B refused the drawing ({reply.status_code}): {reply.text[:500]}")
zipfile.ZipFile(io.BytesIO(reply.content)).extractall(HERE)
print("Exported:", ", ".join(zipfile.ZipFile(io.BytesIO(reply.content)).namelist()))
print("Cells that could not be placed:", reply.headers.get("X-Unplaced-Cells", "0"))
