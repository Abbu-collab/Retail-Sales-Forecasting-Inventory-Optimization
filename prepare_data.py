import pandas as pd

df = pd.read_csv("data/Walmart.csv")

df.rename(columns={
    "Date": "date",
    "Weekly_Sales": "sales"
}, inplace=True)

df.to_csv("data/retail_sales.csv", index=False)

print("✅ Dataset ready")