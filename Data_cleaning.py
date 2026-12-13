
import pandas as pd

# Load dataset
df = pd.read_csv("ecommerce_customer_orders.csv")

# 1. Check missing values
print("Missing Values:")
print(df.isnull().sum())

# 2. Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# 3. Check data types
print("\nData Types:")
print(df.dtypes)

# 4. Remove duplicate records
df = df.drop_duplicates()

# 5. Convert Order_Date into datetime format
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# 6. Check the cleaned dataset
print("\nCleaned Dataset:")
print(df.info())

# 7. Save cleaned dataset
df.to_csv("cleaned_ecommerce_data.csv", index=False)

print("\nData Cleaning Completed Successfully!")
