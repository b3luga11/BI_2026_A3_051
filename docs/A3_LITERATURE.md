# Literatur für 5b(i) State of the Art

Recherche 08.12.2026. Nur Zahlen, die in der Quelle selbst gelesen wurden.

| Quelle | Art | Modell | Ziel, Split | Ergebnis |
|---|---|---|---|---|
| Gyódi & Nawaro 2021, Tourism Management 86, 104319, doi:10.1016/j.tourman.2021.104319 | peer-reviewed, Originalstudie zum Datensatz | OLS, SAR, SEM, SDM u. a. (hedonisch, erklärend) | log-Preis, keine Vorhersage-Validierung | keine Vorhersagefehler; R²-Tabellen ❓ nicht gelesen (Verlag 403), vor dem Zitieren im Volltext prüfen |
| Pittala, Meleti, Vasireddy 2024, arXiv:2407.01555 | Preprint | Random Forest, MLR, Polynom, Lasso | Rohpreis, Train/Test (Verhältnis und Seed nicht angegeben) | RF Test-R² 0,759, RMSE 140,7 EUR; MLR R² 0,337, RMSE 233,3 EUR |
| Gangarapu & Mernedi 2023, BTH, Bachelorarbeit, diva2:1777746 | Abschlussarbeit | RF, GB, DT, Lasso, Ridge, SVR | Rohpreis, Zufalls-Split 70/15/15 | RF Test-R² 0,70, RMSE 154,9 EUR, MAE 63,1 EUR |
| Lathouwers 2023, Tilburg, Bachelorarbeit | Abschlussarbeit | XGBoost (Klassifikation von Preisklassen) | nicht vergleichbar | F1 0,58 |

Vorbehalte: beide Vorhersage-Quellen nutzen Zufalls-Splits auf Zeilen, also mit dem Leck „gleiches Inserat Wochentag + Wochenende“ (siehe `A3_PLAN.md`), und den Rohpreis statt log-Preis. Deshalb vergleichen wir mit unserem R² auf EUR, RMSE und MAE, nicht mit R² auf log-Preis.

```bibtex
@article{gyodi2021determinants,
  author={Gy{\'o}di, Krist{\'o}f and Nawaro, {\L}ukasz},
  title={Determinants of {Airbnb} prices in {European} cities: A spatial econometrics approach},
  journal={Tourism Management}, volume={86}, pages={104319}, year={2021},
  doi={10.1016/j.tourman.2021.104319}}
@misc{gyodi2021data,
  author={Gy{\'o}di, Krist{\'o}f and Nawaro, {\L}ukasz},
  title={Determinants of {Airbnb} prices in {European} cities: A spatial econometrics approach (Supplementary Material)},
  year={2021}, publisher={Zenodo}, doi={10.5281/zenodo.4446043}}
@misc{pittala2024unveiling,
  author={Pittala, Trinath Sai Subhash Reddy and Meleti, Uma Maheswara R. and Vasireddy, Hemanth},
  title={Unveiling Patterns in {European} {Airbnb} Prices: A Comprehensive Analytical Study Using Machine Learning Techniques},
  year={2024}, eprint={2407.01555}, archivePrefix={arXiv}}
@misc{gangarapu2023predicting,
  author={Gangarapu, Shalini and Mernedi, Venkata Surya Akash},
  title={Predicting {Airbnb} Prices in {European} Cities Using Machine Learning},
  howpublished={Bachelor thesis, Blekinge Institute of Technology}, year={2023},
  note={DiVA diva2:1777746}}
```
