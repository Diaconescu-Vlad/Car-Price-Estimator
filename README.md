Markdown
# Car Price Estimator

Aplicație web (Flask + Scikit-Learn) care estimează prețul de piață al mașinilor second-hand pe baza a 7 caracteristici (`make`, `model`, `first_registration_year`, `mileage_km`, `power_hp`, `fuel_type`, `transmission`).

## Rezultate Model (`HistGradientBoostingRegressor`)
- **R²:** 0.929
- **MAE:** 2,925 €
- **Eroare mediană:** 1,761 €
- **MAPE:** 15.0% (~70% dintre predicții în marja de ±15%)

## Rulare locală
```bash
pip install -r requirements.txt
python app.py