import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("survey_lung_cancer.csv")

df = df.drop_duplicates()
df = df.dropna()

df["LUNG_CANCER"] = df["LUNG_CANCER"].str.strip().str.upper()

positive = df[df["LUNG_CANCER"] == "YES"]
negative = df[df["LUNG_CANCER"] == "NO"]

print("Positive:", len(positive))
print("Negative:", len(negative))

plt.hist(positive["AGE"], bins=10, edgecolor="black")
pda

counts = positive["GENDER"].value_counts()
plt.bar(counts.index, counts.values)
plt.xlabel("Gender")
plt.ylabel("Count")
plt.title("Gender Distribution")
plt.show()

counts_pie = df["LUNG_CANCER"].value_counts()
plt.pie(counts_pie.values , labels = counts_pie.index , autopct="%1.1f%%")
plt.title("Lung Cancer Distribution")
plt.show()

sns.boxplot(x="LUNG_CANCER" ,y="AGE" , data = df)
plt.title("Age vs Lung Cancer")
plt.show()

plt.scatter(df["AGE"] , df["SMOKING"])
plt.xlabel("Age")
plt.ylabel("Smoking")
plt.title("Age vs Smoking")
plt.show()

plt.figure(figsize=(12,8))
sns.heatmap(df.corr(numeric_only = True) , annot=True , cmap = "coolwarm")
plt.title("Correlation Heatmap")
plt.show()

df.groupby("LUNG_CANCER")["AGE"].mean().plot(kind="bar")
plt.xlabel("Lung Cancer")
plt.ylabel("Average Age")
plt.title("Average Age by Lung Cancer Status")
plt.show()