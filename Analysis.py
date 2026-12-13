
import pandas as pd

# Load the dataset
df = pd.read_csv("ecommerce_customer_orders.csv")

# Display first 5 rows
print("First 5 Records:")
print(df.head())

# Display dataset information
print("\nDataset Information:")
print(df.info())

# Display number of rows and columns
print("\nDataset Shape:")
print(df.shape)

# Display column names
print("\nColumn Names:")
print(df.columns)
