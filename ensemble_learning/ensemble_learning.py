import numpy as np
import pandas as pd
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import BaggingClassifier, StackingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.base import BaseEstimator, ClassifierMixin, clone
from sklearn.utils import resample

# 1. Load data (Pima Indians Diabetes: noisy, so models differ more)
df = pd.read_csv(
    "/Users/MAC/FlutterProjects/Python/python_workspace/ensemble_learning/diabetes.csv"
)

# In this dataset a 0 in these columns really means "missing"
missing_cols = ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"]
df[missing_cols] = df[missing_cols].replace(0, np.nan)

X = df.drop(columns="Outcome")
y = df["Outcome"]

# 2. Bootstrap: train copies of a model on resampled data, then majority vote
class BootstrapVote(BaseEstimator, ClassifierMixin):
    def __init__(self, base=None, n=30):
        self.base, self.n = base, n
    def fit(self, X, y):
        X, y = np.asarray(X), np.asarray(y)
        self.models_ = []
        for i in range(self.n):
            Xb, yb = resample(X, y, random_state=i)  # sample with replacement
            self.models_.append(clone(self.base).fit(Xb, yb))
        self.classes_ = np.unique(y)
        return self
    def predict(self, X):
        preds = np.array([m.predict(X) for m in self.models_])
        return pd.DataFrame(preds).mode().iloc[0].values

base = KNeighborsClassifier(n_neighbors=3)

models = {
    "Single Model (KNN)": base,
    "Bootstrap (manual)": BootstrapVote(base=base),
    "Bagging": BaggingClassifier(estimator=base, n_estimators=30, random_state=42),
    "Stacking": StackingClassifier(
        estimators=[("logreg", LogisticRegression(max_iter=1000)),
                    ("knn", KNeighborsClassifier()),
                    ("svm", SVC())],
        final_estimator=LogisticRegression(max_iter=1000)),
}

# 3. Compare with 5-fold cross-validation
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
print("5-fold CV accuracy (mean +- std):")
for name, model in models.items():
    pipe = make_pipeline(SimpleImputer(strategy="median"), StandardScaler(), model)
    scores = cross_val_score(pipe, X, y, cv=cv)
    print(f"{name:20s} {scores.mean():.4f} +- {scores.std():.4f}")