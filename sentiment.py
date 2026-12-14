import pandas as pd
from textblob import TextBlob
import matplotlib.pyplot as plt

df = pd.read_csv("clinical_sentiment.csv")
print(df.head())
polarity = []
for note in df["Clinical_Note"]:
    score = TextBlob(note).sentiment.polarity
    polarity.append(score)
df["Polarity"] = polarity
print(df)
sentiment=[]
for score in df["Polarity"]:
    if score >0:
        sentiment.append("Positive")
    elif score <0:
        sentiment.append("Negative")
    else:
        sentiment.append("Neautral")
df["Sentiment"] = sentiment
print(df)
df["Sentiment"].value_counts().plot(kind ="bar")
plt.title("Sentiment Distribution")
plt.xlabel("Sentiment")
plt.ylabel("Count")
plt.show()
df["Sentiment"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.title("Sentiment Distribution")
plt.show()