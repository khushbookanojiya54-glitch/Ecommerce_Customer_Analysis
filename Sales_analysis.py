
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("cleaned_ecommerce_data.csv")

# Calculate revenue for each order
df["Revenue"] = df["Unit_Price"] * df["Quantity"]

# 1. Total Revenue
total_revenue = df["Revenue"].sum()

# 2. Total Orders
total_orders = df["Order_ID"].nunique()

# 3. Total Quantity Sold
total_quantity = df["Quantity"].sum()

# 4. Average Order Value
average_order_value = total_revenue / total_orders

# Display results
print("========== SALES ANALYSIS ==========")

print("Total Revenue: ₹", total_revenue)
print("Total Orders:", total_orders)
print("Total Quantity Sold:", total_quantity)
print("Average Order Value: ₹", round(average_order_value, 2))

# 5. Category-wise Revenue
category_sales = df.groupby("Category")["Revenue"].sum()

print("\nCategory-wise Revenue:")
print(category_sales)

# 6. Top 5 Products
top_products = df.groupby("Product")["Quantity"].sum()
top_products = top_products.sort_values(ascending=False).head(5)

print("\nTop 5 Products:")
print(top_products)

# Save analysis dataset
df.to_csv("sales_analysis_data.csv", index=False)
