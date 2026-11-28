import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("ecommerce_sales.csv", parse_dates=["Order_Date"])
df["Revenue"] = df["Quantity"] * df["Unit_Price"]

print("Total Revenue:", df["Revenue"].sum())
print("\\nTop products by revenue:")
print(df.groupby("Product")["Revenue"].sum().sort_values(ascending=False))
print("\\nRevenue by customer segment:")
print(df.groupby("Segment")["Revenue"].sum().sort_values(ascending=False))

monthly = df.groupby(df["Order_Date"].dt.to_period("M"))["Revenue"].sum()
monthly.index = monthly.index.astype(str)
monthly.plot(kind="line", marker="o", title="Monthly Revenue Trend")
plt.ylabel("Revenue (INR)")
plt.tight_layout()
plt.savefig("monthly_revenue.png")
plt.show()

df.groupby("Product")["Revenue"].sum().sort_values().plot(kind="bar", title="Revenue by Product")
plt.ylabel("Revenue (INR)")
plt.tight_layout()
plt.savefig("product_revenue.png")
plt.show()

print("\\nAnalysis completed. Charts saved.")
