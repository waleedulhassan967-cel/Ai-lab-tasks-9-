"""Lab 13: Titanic survival estimate using the saved scikit-learn pipeline."""
import math
from pathlib import Path

import joblib
import pandas as pd
from flask import Flask, render_template, request

app = Flask(__name__)
pipeline = joblib.load(Path(__file__).with_name("best_pipeline.joblib"))

NUMBERS = {"Age": (float, 0.42, 80), "SibSp": (int, 0, 8),
           "Parch": (int, 0, 6), "Fare": (float, 0, 513)}
CHOICES = {"Pclass": ["1", "2", "3"], "Sex": ["female", "male"], "Embarked": ["C", "Q", "S"]}


@app.route("/", methods=["GET", "POST"])
def index():
    result, errors = None, []
    if request.method == "POST":
        row = {}
        for name, (kind, low, high) in NUMBERS.items():
            try:
                value = kind(request.form.get(name, "").strip())
                if not math.isfinite(value) or not low <= value <= high:
                    raise ValueError
                row[name] = value
            except ValueError:
                whole = "a whole number" if kind is int else "a number"
                errors.append(f"{name} must be {whole} from {low} to {high}.")
        for name, options in CHOICES.items():
            value = request.form.get(name, "")
            if value in options:
                row[name] = int(value) if name == "Pclass" else value
            else:
                errors.append(f"Please choose a valid {name}.")
        if not errors:
            survived = pipeline.predict(pd.DataFrame([row]))[0]
            result = "Survived" if survived == 1 else "Did not survive"
    return render_template("index.html", numbers=NUMBERS, choices=CHOICES,
                           form=request.form, result=result, errors=errors)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
