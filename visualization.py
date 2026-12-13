
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("sales_analysis_data.csv")

# Convert date column
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Set graph style
sns.set_theme(style="whitegrid")


# GRAPH 1: Monthly Sales Trend

df["Month"] = df["Order_Date"].dt.strftime("%B")

monthly_sales = df.groupby("Month")["Revenue"].sum()

month_order = ["January", "February", "March"]
monthly_sales = monthly_sales.reindex(month_order)

plt.figure(figsize=(8, 5))
monthly_sales.plot(kind="line", marker="o")

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (₹)")
plt.tight_layout()
plt.show()


# GRAPH 2: Category-wise Revenue

category_sales = df.groupby("Category")["Revenue"].sum()

plt.figure(figsize=(7, 5))
category_sales.plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Category-wise Revenue")
plt.ylabel("")
plt.tight_layout()
plt.show()


# GRAPH 3: Top 5 Products

top_products = (
    df.groupby("Product")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

plt.figure(figsize=(8, 5))
sns.barplot(x=top_products.index, y=top_products.values)

plt.title("Top 5 Selling Products")
plt.xlabel("Products")
plt.ylabel("Quantity Sold")
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()


# GRAPH 4: City-wise Revenue

city_sales = (
    df.groupby("City")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(8, 5))
sns.barplot(x=city_sales.index, y=city_sales.values)

plt.title("City-wise Revenue")
plt.xlabel("City")
plt.ylabel("Revenue (₹)")
plt.tight_layout()
plt.show()


# GRAPH 5: Customer Spending

customer_spending = (
    df.groupby("Customer_Name")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

plt.figure(figsize=(8, 5))
sns.barplot(
    x=customer_spending.index,
    y=customer_spending.values
)

plt.title("Top 5 Customers by Spending")
plt.xlabel("Customer")
plt.ylabel("Spending (₹)")
plt.tight_layout()
plt.show()

print("All 5 Graphs Created Successfully!")
