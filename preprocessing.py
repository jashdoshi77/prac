import pandas as pd
import numpy as np
from matplotlib import pyplot as plt
import seaborn as sns

df = pd.read_csv("survey_lung_cancer.csv")
print(df.columns)
df.info()
print(df.describe())
df = df.drop_duplicates()
print(df.duplicated().sum())
print(df.shape)
df["AGE"] = df["AGE"].fillna(df["AGE"].mean())
df["SMOKING"] = df["SMOKING"].fillna(df["SMOKING"].mode()[0])
df["GENDER"] = df["GENDER"].fillna(df["GENDER"].mode()[0])
print(df.isnull().sum())
sns.heatmap(df.isnull() , cbar=False)
plt.title("Missing Values")
plt.show()
df["GENDER"] = df["GENDER"].map({"M": 0 , "F": 1}
df["lUNG_CANCER"] = df["LUNG_CANCER"].map({"YES": 1 , "NO": 0})
print(df.head())
df["AGE"] = (df["AGE"] - df["AGE"].min()) / (df["AGE"].max() - df["AGE"].min())
df1 = pd.DataFrame({
    "ID": [1, 2, 3],
    "Name": ["Amit", "Rahul", "Priya"]
})
p
result = pd.merge(df1, df2, on="ID")
print(result)
df.to_csv("cleaned_data_exp1.csv", index=False)
