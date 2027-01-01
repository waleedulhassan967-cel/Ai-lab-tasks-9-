# Lab 10 Preprocessing Log

Dataset (same as Lab 9): https://www.kaggle.com/datasets/mirichoi0218/insurance
CSV copy from: https://github.com/stedy/Machine-Learning-with-R-datasets
Target: charges. Raw file is unchanged in data/raw/.

| Step | Change | Reason |
|---|---|---|
| Duplicates | Removed 1 exact duplicate (1338 to 1337 rows) | All 7 values match. There is no person ID, so two similar people are possible; we treat it as a repeated entry. |
| Missing values | Median (numeric) and mode (text) rule; 0 values changed | No missing values exist. The rule keeps the script reusable. |
| Data types | sex, smoker, region converted to category | They hold a fixed set of labels. |
| Encoding | sex: female 0, male 1. smoker: no 0, yes 1 | Two categories each. |
| Encoding | region one-hot into 4 columns | Regions have no natural order. For linear regression, one column can be dropped later. |
| Outliers | Kept (bmi: 9, charges: 139 by IQR rule) | The values are plausible, and high charges matter for prediction. |
| Scaling | Not done | It depends on the model and should be fitted on training data only. |

## EDA summary
- 1338 rows, 7 columns: 4 numeric (age, bmi, children, charges) and 3 text (sex, smoker, region).
- charges is right-skewed: mean about 13270, median about 9382.
- Average charges: smokers about 32050, non-smokers about 8434. This is an association, not proof of cause.
