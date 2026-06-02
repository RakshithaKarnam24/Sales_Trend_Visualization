import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("sales_data.csv")

# Convert date column
df["Order Date"] = pd.to_datetime(df["Order Date"])

# Monthly sales
monthly_sales = (
    df.groupby(df["Order Date"].dt.month_name())["Sales"]
    .sum()
)

# Arrange months in order
month_order = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]

monthly_sales = monthly_sales.reindex(month_order)

print(monthly_sales)

# Plot chart
monthly_sales.plot(
    kind="line",
    marker="o",
    figsize=(10,5)
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True)

plt.savefig("monthly_sales_trend.png")
plt.show()