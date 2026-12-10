from flask import Flask, render_template, request
import joblib
import json
import pandas as pd

app = Flask(__name__)

# Încărcăm modelul (Pipeline-ul complet) și opțiunile pentru dropdown-uri
model = joblib.load("model.pkl")
with open("options.json", "r", encoding="utf-8") as f:
    options = json.load(f)


@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    price_range = None
    form_data = {}

    if request.method == "POST":
        form_data = {
            "make": request.form["make"],
            "model": request.form["model"],
            "first_registration_year": int(request.form["year"]),
            "mileage_km": int(request.form["mileage"]),
            "power_hp": int(request.form["power"]),
            "fuel_type": request.form["fuel_type"],
            "transmission": request.form["transmission"],
        }

        # Creăm un DataFrame cu 1 rând (exact aceleași coloane ca la antrenare)
        df_input = pd.DataFrame([form_data])
        pred = model.predict(df_input)[0]
        prediction = f"{pred:,.0f} €"
        low=pred*0.90
        high=pred*1.10
        price_range= f"{low:,.0f} € – {high:,.0f} €"

    return render_template(
        "index.html",
        options=options,
        prediction=prediction,
        price_range=price_range,
        form_data=form_data,
    )


if __name__ == "__main__":
    app.run(debug=True)