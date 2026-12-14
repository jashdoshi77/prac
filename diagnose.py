import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score , confusion_matrix
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("survey_lung_cancer.csv")
df = df.drop_duplicates()
df = df.dropna()
df["GENDER"] = df["GENDER"].map({"M":1 , "F":0})
df["LUNG_CANCER"] = df["LUNG_CANCER"].str.strip().str.upper()
df["LUNG_CANCER"] = df["LUNG_CANCER"].map({"YES": 1, "NO": 0})
print(df.head())m
X =df.drop("LUNG_CANCER" , axis =1)
y = df["LUNG_CANCER"]
X_train , X_test , y_train , y_test = train_test_split(X , y , test_size = 0.2 , random_state = 42)
model = LogisticRegression(max_iter = 1000)
model.fit(X_train , y_train)
y_pred = model.predict(X_test)
print(y_pred)
print("Actual:", y_test.values)
print("Predicted:", y_pred)
print("Accuracy: " , accuracy_score(y_test, y_pred))
print(confusion_matrix(y_test , y_pred))
p 
patient = X_test.iloc[[0]]
prediction = model.predict(patient)
if prediction[0] == 1:
    print("high disease risk")
else:
    print("low disease risk")
probability = model.predict_proba(patient)
print("Disease risk: " , probability[0][1] * 100 , "%")