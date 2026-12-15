import pandas as pd
import numpy as np

print("Pandas imported successfully")
print("NumPy imported successfully")


# Loading sales dataset

df = pd.read_csv("sales_data.csv")

print(df)

#step 4: Data inspection
print("first 5 rows")
print(df.head())

print("last 5 rows")
print(df.tail())

print("-----------------------------------")

print("Dataset shape")
print(df.shape)

print("------------------------")

print("Column Names")
print(df.columns)

print("----------------------")

print("Dataset Information")
df.info()

#step 5: Sales Calculation
df["Sales"] = df["Quantity"] * df["Price"]
print("Product-wise Sales")
print(df[["Product", "Quantity", "Price", "Sales"]])
print("--------------------")

# Calculate total sales
total_sales = df["Sales"].sum()
print("Total Sales:", total_sales)

# step 6: Best Selling product
best_product = df.groupby("Product")["Quantity"].sum()
print("Product-wise Total Quantity")
print(best_product)

print("----------------------")

print("Best Selling Product:")
print(best_product.idxmax())

print("Highest Quantity Sold:")
print(best_product.max())

#step 7: City-wise Sales Analysis
city_sales = df.groupby("City")["Sales"].sum()

print("City-wise Sales")
print(city_sales)

print("------------------------")

print("Highest Sales City:")
print(city_sales.idxmax())

print("Highest City Sales:")
print(city_sales.max())

# Data Visualization
import matplotlib.pyplot as plt

# City wise sales graph
#city_sales.plot(kind="bar")

#plt.title("City wise sales")
#plt.xlabel("City")
#plt.ylabel("Total Sales")

#plt.show()

#Product wise sales
product_sales = df.groupby("Product")["Sales"].sum()
product_sales.plot(kind="bar",color="green")

plt.title("Product Wise Sales")
plt.xlabel("Product")
plt.ylabel("Sales")

plt.show()

#Product Wise Sales graph
product_sales = df.groupby("Product")["Sales"].sum()
print("product Wise sales:")
print(product_sales)

plt.figure(figsize=(8,5))

product_sales.plot(kind="bar",color="green")

plt.title("Product Wise Sales")
plt.xlabel("Products")
plt.ylabel("Total Sales")

plt.tight_layout()
plt.show()

# Monthly Sales Analysis
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.month_name()
monthly_sales = df.groupby("Month")["Sales"].sum()
print("---------------------")
print("Monthly Sales Analysis")
print(monthly_sales)

monthly_sales.plot(
    kind="bar",
    title="Month Wise Sales",
    xlabel="Month",
    ylabel="Total Sales"

)
import matplotlib.pyplot as plt
plt.show()

# Profit Analysis

df["Profit"] = df["Sales"] * 0.20

total_profit = df["Profit"].sum()

print("--------------------")
print("Profit Analysis")
print("Total Profit:", total_profit)

# Product Wise Profit

product_profit = df.groupby("Product")["Profit"].sum()

print("Product Wise Profit:")
print(product_profit)

product_profit.plot(
    kind="bar",
    title="Product Wise Profit",
    xlabel="Product",
    ylabel="Profit"
)

plt.show()

# Category Wise Sales Analysis

category_sales = df.groupby("Category")["Sales"].sum()

print("--------------------")
print("Category Wise Sales:")
print(category_sales)

category_sales.plot(
    kind="bar",
    title="Category Wise Sales",
    xlabel="Category",
    ylabel="Total Sales"
)


plt.show()

# Data Cleaning

print("--------------------")
print("Missing Values:")

print(df.isnull().sum())

print("--------------------")
print("Duplicate Records:")

print(df.duplicated().sum())

# Removing Duplicates

df = df.drop_duplicates()

print("--------------------")
print("Dataset after cleaning:")

print(df)
print("Total Rows:", len(df))
print("Total Columns:", len(df.columns))

print("Missing Values:")
print(df.isnull().sum())

print("Duplicate Rows:")
print(df.duplicated().sum())

# Monthly Sales Analysis

monthly_sales = df.groupby("Month")["Sales"].sum()

print("--------------------")
print("Monthly Sales Analysis")
print(monthly_sales)

print("Highest Sales Month:")
print(monthly_sales.idxmax())

print("Highest Monthly Sales:")
print(monthly_sales.max())

# Monthly Sales Chart

monthly_sales.plot(
    kind="bar",
    title="Monthly Sales Analysis",
    xlabel="Month",
    ylabel="Total Sales",
    color="blue"
)

plt.show()


# Final Business Insights

print("\n========== FINAL BUSINESS INSIGHTS ==========")

# Total Revenue
total_sales = df["Sales"].sum()

# Total Profit
if "Profit" not in df.columns:
    df["Profit"] = df["Sales"] * 0.20

total_profit = df["Profit"].sum()

# City Analysis
city_sales = df.groupby("City")["Sales"].sum()
best_city = city_sales.idxmax()

# Product Analysis
product_sales = df.groupby("Product")["Sales"].sum()
best_product = product_sales.idxmax()

# Category Analysis
category_sales = df.groupby("Category")["Sales"].sum()
best_category = category_sales.idxmax()

# Monthly Analysis
monthly_sales = df.groupby("Month")["Sales"].sum()
best_month = monthly_sales.idxmax()

# Display Insights
print("Total Revenue:", total_sales)
print("Total Profit:", total_profit)
print("Best Performing City:", best_city)
print("Best Selling Product:", best_product)
print("Best Performing Category:", best_category)
print("Highest Sales Month:", best_month)

print("============================================")

# Final Business Recommendations

print("\n")
print("========== BUSINESS RECOMMENDATIONS ==========")

# Best Selling Product
best_product = df.groupby("Product")["Sales"].sum().idxmax()

# Best Performing City
best_city = df.groupby("City")["Sales"].sum().idxmax()

# Best Performing Category
best_category = df.groupby("Category")["Sales"].sum().idxmax()

# Highest Sales Month
best_month = df.groupby("Month")["Sales"].sum().idxmax()

print("1. Increase Stock of:", best_product)

print("2. Focus More Marketing in:", best_city)

print("3. Promote Category:", best_category)

print("4. Run Special Offers During:", best_month)

print("5. Total Profit:", df["Profit"].sum())

print("==============================================")

# Export Cleaned Dataset

df.to_csv("cleaned_sales_data.csv", index=False)

print("Cleaned Dataset Exported Successfully!")

# Final Sales Report

with open("Sales_Analysis_Report.txt", "w") as file:

    file.write("SALES DATA ANALYSIS REPORT\n")
    file.write("============================\n\n")

    file.write(f"Total Sales: {df['Sales'].sum()}\n")

    file.write(f"Total Profit: {df['Profit'].sum()}\n")

    file.write(f"Best Selling Product: {best_product}\n")

    file.write(f"Best Performing City: {best_city}\n")

    file.write(f"Best Category: {best_category}\n")

    file.write(f"Highest Sales Month: {best_month}\n")

    file.write("\nBusiness Recommendations:\n")

    file.write(f"Increase stock of {best_product}\n")

    file.write(f"Focus marketing in {best_city}\n")

    file.write(f"Promote {best_category} category\n")

print("Final Report Generated Successfully!")
