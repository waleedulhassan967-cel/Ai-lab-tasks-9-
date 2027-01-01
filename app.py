"""Lab 12: Flask app that serves the Lab 11 Linear Regression model."""
import math
from pathlib import Path

import joblib
import pandas as pd
from flask import Flask, render_template, request

app = Flask(__name__)
model = joblib.load(Path(__file__).with_name("model.pkl"))  # loaded once at start

REGIONS = ["northeast", "northwest", "southeast", "southwest"]
# name: (label, type, min, max) taken from the training data
NUMBERS = {
    "age": ("Age", int, 18, 64),
    "bmi": ("BMI", float, 15.96, 53.13),
    "children": ("Children", int, 0, 5),
}
CHOICES = {
    "sex": ("Sex", {"female": 0, "male": 1}),
    "smoker": ("Smoker", {"no": 0, "yes": 1}),
    "region": ("Region", {r: r for r in REGIONS}),
}


def read_form(form):
    """Validate the form and return (feature values, error messages)."""
    values, errors = {}, []
    for name, (label, kind, low, high) in NUMBERS.items():
        try:
            number = kind(form.get(name, "").strip())
            if not math.isfinite(number) or not low <= number <= high:
                raise ValueError
            values[name] = number
        except ValueError:
            whole = "a whole number" if kind is int else "a number"
            errors.append(f"{label} must be {whole} from {low} to {high}.")
    for name, (label, options) in CHOICES.items():
        choice = form.get(name, "")
        if choice in options:
            values[name] = options[choice]
        else:
            errors.append(f"Please choose a valid {label.lower()}.")
    return values, errors


@app.route("/", methods=["GET", "POST"])
def index():
    prediction, errors = None, []
    if request.method == "POST":
        values, errors = read_form(request.form)
        if not errors:
            region = values.pop("region")
            for r in REGIONS:
                values[f"region_{r}"] = int(r == region)
            # same column order as during training
            row = pd.DataFrame([values])[list(model.feature_names_in_)]
            prediction = float(model.predict(row)[0])
    return render_template("index.html", numbers=NUMBERS, choices=CHOICES,
                           form=request.form, prediction=prediction, errors=errors)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
