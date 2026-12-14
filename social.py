import pandas as pd
import matplotlib.pyplot as plt
ffodpfre
for post in df["Post"]:
    found = 0
    for word in keywords:
        if word in keywords:
            if word in post.lower():
                found = 1
                break
    result.append(found)
df["Disease_Related"] = result
daily = df.groupby("Date")["Disease_Related"].sum()
print(daily)
for date in daily.index:
    if daily[date] >= 3:
        print(date , "Potential Break")
    else:
        print(date , "Normal")
daily.plot(kind="line", marker="o")
plt.title("Disease Outbreak Trend")
plt.xlabel("Date")
plt.ylabel("Disease Related Posts")
plt.axhline(y=3, color="red", linestyle="--")
plt.show()
daily.plot(kind="bar")
plt.title("Daily Disease Related Posts")
plt.show()