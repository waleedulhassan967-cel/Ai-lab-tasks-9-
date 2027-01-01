# Prompt for the AI coding agent

Create a single-page Python Flask app.
- Dataset: Medical Cost Personal Dataset (https://www.kaggle.com/datasets/mirichoi0218/insurance)
- Task: regression. Target: charges.
- Model: scikit-learn LinearRegression saved with joblib as model.pkl. Load it once at start; do not retrain.
- Model features in order: age (int), sex (female=0, male=1), bmi (float), children (int), smoker (no=0, yes=1),
  region_northeast, region_northwest, region_southeast, region_southwest (0/1).
- Page: inputs for age, sex, bmi, children, smoker, region (dropdown), a Predict button and a clear result.
- Validation: age 18 to 64, bmi 15.96 to 53.13, children 0 to 5, only listed choices. Show a helpful error for missing or invalid values.
- Label the result as a model estimate. No API keys or personal data.
- Give requirements.txt and the run command (python app.py). Test two valid inputs and one invalid input.
