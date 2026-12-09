# A3 (DM-1) · Plan · Gruppe 051

**A = Philipp Fischer (12217908) · B = Hanno Kügler (12318979)**, Rollen wie bei A1.
Datensatz: Airbnb Prices in European Cities (Gyódi & Nawaro 2021), Zenodo [10.5281/zenodo.4446043](https://doi.org/10.5281/zenodo.4446043), CC BY 4.0, im TUWEL-Wiki eingetragen (mit GR047).
Aufgabe: Regression von `realSum` (Preis für 2 Personen, 2 Nächte, EUR) bzw. `log_price`.

| Frist | Was | Datum |
|---|---|---|
| **Zwischenabgabe** | Abschnitte 1–3 | **Fr 11.12.2026 23:55** (TUWEL zeigt 23:59, wir nehmen 23:55) |
| **Unser Freeze Zwischenabgabe** | ZIP fertig und gegengelesen | **Do 10.12. 20:00** |
| **Endabgabe** | Report komplett + alles | **Mo 11.01.2027 23:55** |
| Unser Freeze Endabgabe | | So 10.01.2027 |

Spätabgabe: +1 Woche mit −20 %.

## Aufteilung (ca. 50/50, wie A1: B baut die Basis vor, A übernimmt dafür mehr Inhalt)

| # | Aufgabe | Wer | Frist | Aufwand | Status |
|---|---|---|---|---|---|
| 1 | Repo-Ordner, T4B-Zeichnung, Notebook-Export (`export_notebook.py`), Daten | B | ZA | 3 h | ✅ |
| 2 | **Abschnitt 1 Business Understanding:** Karten in der Zeichnung prüfen/anpassen (Entwurf von B), Texte 1a–f für den Report | **A** | ZA | 2 h | ✅ Karten unverändert übernommen; Report-Text + Tabelle 1 |
| 3 | **Abschnitt 2 Data Understanding:** Zelle `01_dataUnderstanding` unter dem Loader, 2a–2g als `s.note()`, Plots, Report-Text | **A** | ZA | 4 h | ✅ 14 Notizen + Run-Grund, `sc:variableMeasured` je Spalte, Abb. `fig_du_*.png`, Tabelle 2 |
| 4 | **Abschnitt 3 Data Preparation:** `02_dataCleaning`, `03_featureEngineering` mit allen Notizen 3a–3d, Abbildung, Report-Text | **B** | ZA | 4 h | ✅ |
| 5 | Report-Gerüst (ACM, LaTeX), ZIP-Skript, Gegenlesen | B | ZA | 2 h | ✅ |
| 6 | **Erst nach #3:** finaler Lauf für die Zwischenabgabe (**nicht Run All:** von oben bis inkl. `03_featureEngineering`, dann die Zelle „Compile results“; 04–08 brauchen das Modell, 06 würde sonst abbrechen und als Fehllauf in `provenance/` landen) (Abschnitt 3 baut auf 2 auf), ohne `BEAM_TRIPLESTORE=off`, Commit vorher pushen, damit `beam:gitCommit` den A3-Stand trägt; (mit Senden an den Triplestore), ZIP bauen, Upload | **A** | ZA | 0,5 h | 🟡 Lauf `56ce3e5b3801` gesendet, ZIP gebaut; Push + Upload offen |
| 7 | **Abschnitt 4 Modeling:** `04_dataSplitting` (4c), `05_modelTraining` (4a, b, d–g), Tuning-Plot | **A** | EA | 6 h | ⏳ |
| 8 | **Abschnitt 5 Evaluation:** `06_modelEvaluation`, `07_biasAnalysis`, Messwerte im Results-Cell (Code steht, läuft sobald das Modell da ist), Literatur 5b(i), Report-Text | **B** | EA | 4 h | 🟡 Code fertig, Text nach Modell |
| 9 | **Abschnitt 6 Deployment:** `08_deploymentReview` (6a–d) | A+B | EA | 2 h | ⏳ |
| 10 | **Abschnitt 7 Summary** + Report zusammenbauen, finaler Lauf, ZIP, Upload | A+B (B führt) | EA | 3 h | ⏳ |

Summe ca. A 14,5 h · B 13 h + gemeinsam. Im Review muss jede:r alles erklären können, also vor der Endabgabe 30 min gemeinsam durchgehen.

## Schnittstelle zwischen A und B (wichtig für Abschnitt 4 ↔ 5)

- `feature_table` (aus `03_featureEngineering`): Ziel `TARGET = "log_price"`. **Modell-Inputs = alle Spalten außer `NOT_FEATURES`** (`realSum`, `log_price`, `city`, `room_type`, `listing_id`; die zwei Textspalten bleiben nur als Gruppen-Label für die Bias-Analyse drin, die Städte und Zimmertypen stecken als Dummies `city_*`, `room_*` drin).
- `04_dataSplitting` muss `train_data`, `validation_data`, `test_data` als DataFrames mit **allen** Spalten von `feature_table` liefern (Evaluation braucht `realSum`, `city`, `room_type`). Fester `random_state`.
- **Split gruppiert nach `listing_id`** (z. B. `GroupShuffleSplit`): 38.862 Zeilen gehören zu Inseraten, die doppelt vorkommen (Wochentag + Wochenende). Ein Zufalls-Split schiebt Fast-Duplikate in die Testdaten; im Test mit einem Platzhalter-Modell war R² (log) dann 0,77 statt 0,74. Das ist der Kern von 4c („dependencies between data instances“).
- `price_model`: sklearn-Regressor, **auf einem DataFrame** gefittet (damit `feature_names_in_` existiert), sagt `log_price` vorher, am Ende auf train + validation neu trainiert (4g).
- Die Evaluation berührt `test_data` genau einmal.

## Anforderungs-Checkliste (Angabe Assignment 3)

Punkte je Abschnitt stehen nicht in der Angabe ❓ (bekannt: A3 = 50 P gesamt, Interim im Gradebook als eigener Posten 0–100). Benotung vor allem über Provenance + Notizen, dazu der Report.

| Abschn. | Anforderung | Nachweis | Wer | Stand |
|---|---|---|---|---|
| 0 | Datensatz: Klassifikation/Regression, ≥ 1000 Instanzen, ≥ 15 Attribute, ≥ 4 Klassen (nur Klassifikation), nicht künstlich, interpretierbare Features | 51.707 Zeilen, 19 Attribute + `city`, `day_type` aus den Dateinamen = 21; Regression, also keine Klassenregel; echte Inserate (Gyódi & Nawaro) | – | ✅ |
| 0 | Datensatz im TUWEL-Wiki, max. 2 Gruppen | GR051 + GR047 | A | ✅ |
| 0 | Person A/B im Notebook als Wurzel der Provenance, beide als Stakeholder im T4B-Download-Formular | Formular: Student A 12217908, B 12318979; im Notebook `res:student_a`/`res:student_b`. ❓ Angabe nennt `res:<given>_<family>`, Manual/Tool vom 06.12. erzwingen `res:student_a/b` (andere IRIs werden verworfen) → wir folgen dem Tool | B | ✅ |
| 0 | Jede Zelle: `s.associatedWith(...)` wer es gemacht hat | in allen B-Zellen inkl. Initial data collection; A trägt in seinen Zellen `res:student_a` ein | A+B | 🟡 |
| 0 | Neuläufe mit `s.note()` begründen (warum wurde neu gerechnet) · Alle Läufe dokumentiert, auch fehlgeschlagene; nichts aus `provenance/` löschen; Begründungen per `s.note()` | Ordner `provenance/<run id>/` wird mitcommittet | A+B | 🟡 |
| 0 | Notebook in Git-Repo mit Lizenz + PID, per `s.add()` in der Provenance | `LICENSE.md` (Code MIT, Text/Abb. CC BY 4.0); Repo-URL + Lizenz per `s.add` im Loader. Seit 09.12. eigenes Repo nur für A3: `b3luga11/BI_2026_A3_051` (privat, wird öffentlich, sobald fertig; A3-Historie übernommen, Commit-Hashes neu). Das alte Repo `BI_2026_DWH1_051` bleibt privat als Archiv; die Zwischenabgabe-Läufe verweisen noch darauf (Commit 1dbb00f) | A (Owner) | 🟡 |
| 1a–e | Datenquelle + Szenario, Business Objectives, Business Success Criteria, DM Goals, DM Success Criteria | T4B-Karten (Entwurf B) → Business-Understanding-Zelle; Text im Report | **A** | ✅ |
| 1f | AI-Risiken + Kriterien, wie man sie vermeidet | Risk-Karten „Unequal errors across cities“, „Implausible prices“ mit Success Criteria + Metrik; weitere Risiken (Preisspirale, Automation Bias, veraltete Daten, Privatsphäre) nur im Report | **A** | ✅ |
| 2a–d | Attributtypen/Einheiten/Semantik, Statistik + Korrelationen, Datenqualität, Visualisierung | Data Profile automatisch (8 Statistiken angehakt) + `s.note()` in `01_dataUnderstanding`, `sc:variableMeasured` je Spalte, 3 Abbildungen | **A** | ✅ |
| 2e–g | Ethisch sensible Attribute, Minderheiten, Bias-Risiken, Fragen an Expert:innen, nötige Vorbereitung | `s.note()` in `01_dataUnderstanding` | **A** | ✅ |
| 3a | Vorverarbeitung reproduzierbar | `02_dataCleaning` (Ausreißer-Regel, Spalten), `03_featureEngineering` (log-Ziel, Dummies, is_weekend) | **B** | ✅ |
| 3b | Erwogen, aber nicht angewendet + Grund | `s.note("Considered, not applied …")` | **B** | ✅ |
| 3c | Abgeleitete Attribute analysiert | `s.note("Derived attributes considered …")` | **B** | ✅ |
| 3d | Externe Datenquellen (hypothetisch) | `s.note("External data …")` | **B** | ✅ |
| 4a–g | Algorithmus + Begründung, Hyperparameter + Tuning, Split (4c), Training, Metriken + Tuning-Plot, Modellwahl, Retraining auf train+val | `04_dataSplitting`, `05_modelTraining` | **A** | ⏳ |
| 5a | Finales Modell auf Testdaten | `06_modelEvaluation` | **B** | 🟡 Code fertig |
| 5b | (i) State of the Art aus Literatur, (ii) triviale Baseline | (ii) Median-Baseline + Stadt×Zimmertyp-Median im Code; (i) Literatur als `s.note()` + Report | **B** | 🟡 |
| 5c | Vergleich mit Benchmark/Baseline, auch je Teilbereich | Tabelle Modell vs. Baselines, Fehler je Preis-Quintil, Abbildung | **B** | 🟡 Code fertig |
| 5d | Vergleich mit Success Criteria | Results-Cell: Messwerte automatisch aus den Variablen | **B** | 🟡 |
| 5e | Protected Attribute + Bias | `07_biasAnalysis`: `city` (kein personenbezogenes Merkmal im Datensatz, daher Ausweichregel „Subgruppe“), dazu room_type, superhost | **B** | 🟡 Code fertig |
| 6a–d | Deployment-Empfehlung, Ethik/Risiken mit Bezug auf 1f/2e, Monitoring + Trigger, Reproduzierbarkeit | `08_deploymentReview` | A+B | ⏳ |
| 7a–c | Kommentare, Fazit + Lessons Learned, (optional) Feedback | nur im Report | A+B | ⏳ |
| Format | Ein ZIP `BI2026_gr051_12217908_12318979.zip` mit Report-PDF (gleicher Name), Notebook, `.boxology`, `provenance/`, Hilfsdateien | `python build_zip.py` | B | ✅ Skript |
| Format | ACM 2-spaltig, Namen + Gruppe + Matrikelnr. als Autoren, A/B klar, alle Abbildungen/Tabellen nummeriert und im Text erklärt, Struktur wie Angabe | `report/` (acmart sigconf) | B | 🟡 Gerüst |
| ❓ | Was genau zur Zwischenabgabe gehört (nur PDF oder alles)? Q&A-Frage vom 06.12. unbeantwortet | Wir geben das volle ZIP ab (Obermenge) | – | ❓ |

### Offen für die Endabgabe (Provenance-Check gegen die Tutorial-Folien, 08.12.)

Zwischenabgabe erfüllt die Checkliste der Folien (S. 41) bis auf Punkt 10; offen bleibt nur, was erst mit dem Modell geht:

1. **Alle 5 Metriken mit Messwert** (Folien-Checkliste Punkt 10): `metric_values` in der Compile-results-Zelle hat erst `shareOfPlausiblePrices` (99,87 %); `R2 Log Price`, `MdAPE`, `Share Within 25 Percent`, `City Error Gap` kommen aus `06_modelEvaluation`/`07_biasAnalysis`. → B (5d)
2. **Abstract + Conclusion in der Project-report-Zelle** (`REPORT["abstract"]`, `REPORT["conclusion"]`, laut Folien von uns zu schreiben; derzeit leer, das generierte `report.pdf` hat keins). → A+B im finalen Lauf
3. **`sc:codeRepository` im Loader auf `https://github.com/b3luga11/BI_2026_A3_051` (oder Zenodo-DOI) umstellen**, vor dem finalen Lauf; Repo öffentlich schalten, wenn fertig (siehe Zeile 0 oben, TODO im Code). → A
4. Optional, nicht nötig: System-Karte in der Zeichnung (ohne sie gilt der Seitenname „Airbnb Price Prediction“), eigener Text in der Business-Understanding-Zelle (steht im Report Abschnitt 1).

## Provenance-Läufe bisher

| Run-ID | Wer | Was |
|---|---|---|
| `df20df5c039b` | B | erster Lauf Abschnitt 3, noch ohne `listing_id` |
| `ce3ec730d8f5` | B | Abschnitt 3 mit `listing_id`, Repo-PID und Lizenz per `s.add` |
| `ebe508af5b1d` | B | Abschnitt 3 nach dem Gegenlesen (attr/rest_index bleiben, Notizen präziser, associatedWith in Initial data collection), Commit 977b21f |
| `4d9e6b1983cf` | A | Testlauf Abschnitte 1–3 mit Data Understanding 2a–2g, `BEAM_TRIPLESTORE=off`, Commit cbe281e (A-Code noch nicht committet) |
| `56ce3e5b3801` | A | **finaler Lauf Zwischenabgabe**, an den Kurs-Triplestore gesendet (2953 Tripel), Commit 1dbb00f; Python 3.12.15 in `.venv` (Windows) |

Die ersten vier lokal mit `BEAM_TRIPLESTORE=off`, also nicht im Kurs-Triplestore; `56ce3e5b3801` ist gesendet. Die Evaluation-Zellen wurden außerhalb des Repos mit einem Platzhalter-Modell getestet (nicht Teil der Provenance), damit sie im Jänner sofort laufen.

## Laufen lassen

```bash
cd BI_2026_A3_051
python -m venv .venv && .venv/bin/pip install -r requirements.txt     # einmalig (Windows: .venv\Scripts\pip)
jupyter lab airbnb_price_prediction.ipynb                             # Zwischenabgabe: bis 03_featureEngineering + Compile results; Endabgabe: Run All
```

- **Zwischenabgabe = nur Abschnitte 1–3** (Angabe S. 3 und „Submit Sections 1, 2 and 3 as the interim submission“). Der Report blendet 4–7 per `\interimtrue` aus; für die Endabgabe auf `\interimfalse` stellen. Code für 5 (`06`, `07`) steht schon, wird aber erst im Jänner ausgeführt.

- Testläufe ohne Senden an den Kurs-Triplestore: vorher `BEAM_TRIPLESTORE=off` setzen (Windows: `set BEAM_TRIPLESTORE=off`). **Der finale Lauf vor jeder Abgabe läuft ohne diese Variable**, damit die Spuren im Triplestore landen.
- Zeichnung geändert (Karte, Box)? `BI2026_gr051_airbnb.boxology` in https://t4b.komunitech.id öffnen, ändern, Save, Datei hier ersetzen, dann `python export_notebook.py --keep airbnb_price_prediction.ipynb` (behält unseren Code).
- Abgabe: `python build_zip.py` → prüft und baut das ZIP.

## Entscheidungen (08.12.)

| Thema | Entscheidung | Grund |
|---|---|---|
| Rollen | A Philipp, B Hanno | wie A1; Hanno hat Prüfungswoche, sein Abschnitt 3 ist deshalb schon fertig |
| Datei | die 20 CSVs unverändert in einem ZIP als eine Dataset-Box | T4B kennt pro Box genau eine Datei; Inhalt bleibt byte-gleich (MD5 in `zenodo_md5.txt`) |
| Ziel | `log_price` | Preise stark rechtsschief, Hosts denken in Prozent |
| Ausreißer | 3-IQR-Zäune auf log-Preis je Stadt → 66 Inserate (0,13 %) raus | globale Grenze würde Amsterdam bestrafen; 1,5 IQR wirft echte günstige Zimmer raus |
| Protected Attribute | `city` | keine personenbezogenen Merkmale; Stadt steht für Land und Einkommensniveau |
| Split | gruppiert nach `listing_id` | Wochentag-/Wochenend-Zeilen desselben Inserats sonst auf beiden Seiten |
| SOTA (5b i) | Gyódi & Nawaro 2021 (erklärend, keine Vorhersagefehler) + graue Literatur: Pittala et al. 2024 (arXiv, RF Test-R² 0,759 auf Rohpreis), Gangarapu & Mernedi 2023 (BTH, RF R² 0,70, MAE 63 EUR) | Paper-Tabellen nicht frei lesbar ❓, Details `docs/A3_LITERATURE.md` |
| Triplestore | eigene Testläufe mit `BEAM_TRIPLESTORE=off` | nichts nach außen ohne finalen Lauf |
