import pandas as pd, joblib
from pathlib import Path
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score

CSV = Path(__file__).with_name("train.csv")
OUT = Path(__file__).with_name("titanic_pipeline.joblib")

df = pd.read_csv(CSV)

features = ["Pclass","Sex","Age","SibSp","Parch","Fare","Embarked"]
target = "Survived"
X, y = df[features], df[target]

num = ["Age","SibSp","Parch","Fare"]
cat = ["Pclass","Sex","Embarked"]

prep = ColumnTransformer([
  ("num", Pipeline([("imp", SimpleImputer(strategy="median"))]), num),
  ("cat", Pipeline([("imp", SimpleImputer(strategy="most_frequent")),
                    ("oh", OneHotEncoder(handle_unknown="ignore"))]), cat)
])

pipe = Pipeline([("prep", prep), ("clf", LogisticRegression(max_iter=1000))])
pipe.fit(X, y)
print("Train AUC:", round(roc_auc_score(y, pipe.predict_proba(X)[:,1]), 3))

joblib.dump({"pipeline": pipe, "feature_order": features}, OUT)
print("Saved ->", OUT)
