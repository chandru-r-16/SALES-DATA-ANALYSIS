
import pandas as pd

# Load dataset
df = pd.read_csv("data/sales_data.csv")

# ----------------------------
# BASIC CHECKS
# ----------------------------
print("FIRST 5 ROWS:")
print(df.head())

print("\nINFO:")
print(df.info())

print("\nMISSING VALUES:")
print(df.isnull().sum())

print("\nDUPLICATES:")
print(df.duplicated().sum())

# Convert date column
df['Order Date'] = pd.to_datetime(df['Order Date'])

# ----------------------------
# ANALYSIS
# ----------------------------

# Total Sales
print("\nTOTAL SALES:")
print(df['Sales'].sum())

# Sales by Region
print("\nSALES BY REGION:")
region_sales = df.groupby('Region')['Sales'].sum().sort_values(ascending=False)
print(region_sales)

# Sales by Product
print("\nSALES BY PRODUCT:")
product_sales = df.groupby('Product')['Sales'].sum().sort_values(ascending=False)
print(product_sales)

# ----------------------------
# MONTHLY ANALYSIS
# ----------------------------

# Extract Month
df['Month'] = df['Order Date'].dt.month_name()

print("\nMONTHLY SALES:")
monthly_sales = df.groupby('Month')['Sales'].sum()
print(monthly_sales)

"""
df.to_csv("data/cleaned_sales_data.csv", index=False)"""