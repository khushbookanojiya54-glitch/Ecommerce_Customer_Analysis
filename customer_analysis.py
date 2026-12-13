
import pandas as pd

# Load sales analysis dataset
df = pd.read_csv("sales_analysis_data.csv")

# Calculate customer spending
customer_spending = df.groupby("Customer_Name")["Revenue"].sum()

# Top 5 customers
top_customers = customer_spending.sort_values(
    ascending=False
).head(5)

print("========== CUSTOMER ANALYSIS ==========")

print("\nTop 5 Customers by Spending:")
print(top_customers)

# City-wise sales
city_sales = df.groupby("City")["Revenue"].sum()

print("\nCity-wise Revenue:")
print(city_sales.sort_values(ascending=False))

# Category-wise orders
category_orders = df.groupby("Category")["Quantity"].sum()

print("\nCategory-wise Quantity Sold:")
print(category_orders.sort_values(ascending=False))

# Unique customers
unique_customers = df["Customer_Name"].nunique()

print("\nTotal Unique Customers:", unique_customers)

# Save customer spending
customer_spending.to_csv("customer_spending.csv")

print("\nCustomer Analysis Completed Successfully!")
