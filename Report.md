# Lab 13 Report

## Data
Source: https://www.kaggle.com/competitions/titanic (train.csv). This copy was downloaded from
https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv (891 rows, 12 columns).
Use is for coursework; see the competition rules on Kaggle.

## Features and preprocessing
- Target: Survived. Features: Pclass, Sex, Age, SibSp, Parch, Fare, Embarked.
- PassengerId, Name, Ticket and Cabin are excluded (identifiers, high cardinality; Cabin has 687 missing).
- Age (177 missing): median. Embarked (2 missing): most frequent.
- Numeric columns scaled; Pclass, Sex, Embarked one-hot encoded.
- All steps are inside a pipeline fitted on training data only, to avoid leakage. No duplicates found.

## Split and models
test_size=0.2, random_state=42, stratify=y (712 train, 179 test). No tuning.

| Model | Settings | Train | Test |
|---|---|---|---|
| SVM | RBF, C=1.0, gamma=scale | 0.8427 | 0.8156 |
| Logistic Regression | max_iter=1000 | 0.8104 | 0.8045 |
| Decision Tree | random_state=42 | 0.9831 | 0.8045 |
| Random Forest | 100 trees, random_state=42 | 0.9831 | 0.7933 |

## Choice and limitations
- SVM has the highest test accuracy on this split, so its pipeline was saved. The margin over the next two is only 2 of 179 passengers.
- The tree and forest score 0.98 on training but about 0.80 on test, which indicates overfitting.
- SVM made 33 errors: 23 survivors predicted as not surviving and 10 the other way.
- Choosing the model with the test set makes its score slightly optimistic. Cross-validation on training data would be better.
- Historical data; a prediction is not a certain outcome for a real person.

## Application
app.py loads best_pipeline.joblib once, validates the 7 inputs, builds a one-row DataFrame and calls predict().
The pipeline applies the same preprocessing as in training.

Run: `pip install -r requirements.txt`, then `python app.py`, then open http://127.0.0.1:5000

Tests: see output/app_tests.txt and the screenshots (two valid, one invalid).

## Reflection
- Learned: the full workflow from loading to deployment.
- Surprise: the highest training accuracy did not give the highest test accuracy.
- Next time: compare models with cross-validation.
