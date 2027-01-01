# Lab 12: Flask Web App

Dataset: https://www.kaggle.com/datasets/mirichoi0218/insurance (same as Labs 9 to 11)

## Run
    pip install -r requirements.txt
    python app.py
Open http://127.0.0.1:5000

## How it works
1. app.py loads model.pkl once with joblib.
2. The "/" route reads the form and validates every value.
3. sex and smoker become 0/1, region becomes four 0/1 columns, in the training column order.
4. model.predict() returns the estimated charges, shown on the same page.

## Tests (python test_app.py)
| Case | Input (age, bmi, children, sex, smoker, region) | Result |
|---|---|---|
| Valid 1 | 49, 22.515, 0, male, no, northeast | 8,143.69 |
| Valid 2 | 30, 31.5, 2, female, yes, southeast | 29,697.63 |
| Invalid | age "abc", bmi 500 | Error messages, no prediction |

The invalid screenshot uses age 10 and bmi 500, because the browser's number box does not accept letters.

## Reflection
- Learned: a saved model can serve predictions through a web form.
- Watch out: column order and encoding must match training.
- Limitation: a linear model can give unrealistic (even negative) values for some inputs.

## Viva
- Why not retrain per request? It is slow and unnecessary; the saved model is reused.
- GET shows the form; POST sends the values.
- Why validate on the server? Browser checks can be bypassed.
