import pandas as pd

data = pd.read_csv("startup_data.csv")
data["Funding_Date"] = pd.date_range(
    start="2024-01-01",
    periods=len(data),
    freq="7D"
)

investors = [
    "Alpha Ventures",
    "Bright Capital",
    "NextGen Investors",
    "Growth Partners",
    "Future Fund"
]

data["Investors_Name"] = [
    investors[i % len(investors)] for i in range(len(data))
]

investment_types = [
    "Seed Funding",
    "Angel Investment",
    "Venture Capital",
    "Private Equity"
]

data["Investment_Type"] = [
    investment_types[i % len(investment_types)]
    for i in range(len(data))
]

startup_prefix = {
    "Technology": "TechBox",
    "Food": "FoodBox",
    "Education": "EduPoint",
    "Finance": "MoneyBox"
}

data["Startup_Name"] = (
    data["Industry"].map(startup_prefix)
    + " "
    + data.groupby("Industry").cumcount().add(1).astype(str).str.zfill(2)
)

startup_names = {
    "Technology": ["TechBox", "SmartTech", "AppZone", "WebWorld", "TechPoint"],
    "Food": ["FoodBox", "FreshBite", "TastyMeal", "QuickFood", "DailyFresh"],
    "Education": ["EduPoint", "StudyHub", "LearnNow", "SmartStudy", "BookWorld"],
    "Finance": ["MoneyBox", "EasyPay", "CashPoint", "MoneyCare", "FinPoint"]
}

industry_count = data.groupby("Industry").cumcount()

data["Startup_Name"] = [
    startup_names[industry][i % len(startup_names[industry])]
    + " " + str(i // len(startup_names[industry]) + 1).zfill(2)
    for industry, i in zip(data["Industry"], industry_count)
]

data.to_csv("startup_data.csv", index=False)

print(data.head())
print(data.shape)
print(data.columns)
print(data["Startup_Name"])
print(data["Industry"])
print(data["Industry"].value_counts())
print(data["City"].value_counts())
print(data["Funding_Cr"].sum())
print(data["Funding_Cr"].max())
print(data["Funding_Cr"].min())
print(data["Funding_Cr"].mean())
print(data.sort_values(by="Funding_Cr"))
print(data.sort_values(by="Funding_Cr",ascending=False))
print(data.nlargest(5, "Funding_Cr"))
print(data.groupby("Industry")["Funding_Cr"].sum())
industry_funding = data.groupby("Industry")["Funding_Cr"].sum().reset_index()
print(industry_funding)
industry_funding = data.groupby("Industry")["Funding_Cr"].sum().reset_index()

industry_funding = industry_funding.sort_values(
    by="Funding_Cr", ascending=False
)

print(industry_funding)
import matplotlib.pyplot as plt
plt.figure(figsize=(8, 5))
bars = plt.bar(
    
    industry_funding["Industry"],
    industry_funding["Funding_Cr"],
    color=["skyblue", "orange", "lightgreen", "pink"]
)

plt.bar_label(bars)
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.title("Industry-wise Startup Funding")
plt.xlabel("Industry")
plt.ylabel("Funding (Crores)")

plt.savefig("industry_funding_chart.png")
plt.show()