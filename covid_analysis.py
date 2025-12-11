import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("covid.csv")

df["date"] = pd.to_datetime(df["date"])
daily = df.groupby("date")[["cases", "deaths"]].sum()

daily["moving_avg"] = daily["cases"].rolling(7).mean()

print(daily.head())

plt.figure(figsize=(9, 4))
plt.plot(daily.index, daily["cases"], label="Daily Cases")
plt.plot(daily.index, daily["moving_avg"], label="7 Day Avg")
plt.title("COVID-19 Case Trend")
plt.legend()
plt.tight_layout()
plt.show()
