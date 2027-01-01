# Lab 11 Short Report

- Dataset: processed insurance data from Lab 10 (1337 rows), https://www.kaggle.com/datasets/mirichoi0218/insurance
- Target: charges (regression). Features: 9 columns.
- Split: 80/20, random_state=42 (train 1069, test 268)
- Model: scikit-learn LinearRegression, saved as insurance_model.joblib

| Data | MAE | RMSE | R-squared |
|---|---|---|---|
| Training | 4181.90 | 6081.11 | 0.7299 |
| Test | 4177.05 | 5956.34 | 0.8069 |
| Baseline on test (training mean) | 9861.80 | 13612.43 | -0.0084 |

## Interpretation
- On average a test prediction is off by about 4177 (MAE).
- RMSE is higher than MAE, so some cases have large errors.
- The model explains about 81% of the variation in test charges and does much better than the mean baseline.
- Test R-squared is higher than training R-squared. This can happen with a small test set and one particular split; it does not mean the model will always score 0.81 on new data.

## Limitation and improvement
A linear model without interaction terms may miss combined effects, such as smoking together with high BMI.
An interaction feature or a tree-based model could be compared using cross-validation on the training data only.
The data is also small.
