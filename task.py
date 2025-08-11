# Step 1: Import libraries
import pandas as pd
import matplotlib.pyplot as plt

# Step 2: Load the CSV file - replace 'sales_data.csv' with your file path
df = pd.read_csv('sales_data.csv')

# Step 3: Explore the data
print("First 5 rows:")
print(df.head())

print("\nData types and missing values:")
print(df.info())

print("\nSummary statistics:")
print(df.describe())

# Step 4: Clean data - fill missing Sales with 0, drop rows missing Product
df['Sales'] = df['Sales'].fillna(0)
df = df.dropna(subset=['Product'])

# Step 5: Analyze total sales by product
sales_by_product = df.groupby('Product')['Sales'].sum().sort_values(ascending=False)
print("\nTotal Sales by Product:")
print(sales_by_product)

# Step 6: Plot total sales by product
sales_by_product.plot(kind='bar', color='skyblue', title='Total Sales by Product')
plt.xlabel('Product')
plt.ylabel('Sales')
plt.tight_layout()
plt.show()

# Optional Step 7: Analyze sales over time if 'Date' column exists
if 'Date' in df.columns:
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
    sales_by_date = df.groupby('Date')['Sales'].sum()
    sales_by_date.plot(kind='line', title='Sales Over Time')
    plt.xlabel('Date')
    plt.ylabel('Sales')
    plt.tight_layout()
    plt.show()
