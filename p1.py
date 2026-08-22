import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("sales.csv")

# Create Total Sales column
df["Total Sales"] = df["Price"] * df["Quantity"]

# --------------------------------------------------
# BASIC DATA
# --------------------------------------------------

print("\n===== SALES DATA =====")
print(df)

# --------------------------------------------------
# TOTAL SALES
# --------------------------------------------------

total_sales = df["Total Sales"].sum()

print("\n===== TOTAL SALES =====")
print(f"Total Sales: ₹{total_sales:,.0f}")

# --------------------------------------------------
# TOP 3 PRODUCTS
# --------------------------------------------------

top_products = (
    df.sort_values(
        by="Total Sales",
        ascending=False
    )
    .head(3)
)

print("\n===== TOP 3 PRODUCTS =====")
print(
    top_products[
        ["Product", "Category", "Total Sales"]
    ].to_string(index=False)
)

# --------------------------------------------------
# CATEGORY-WISE SALES
# --------------------------------------------------

category_sales = (
    df.groupby("Category")["Total Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\n===== SALES BY CATEGORY =====")
print(category_sales)

# --------------------------------------------------
# TOP PERFORMING PRODUCT
# --------------------------------------------------

top_product = df.loc[
    df["Total Sales"].idxmax()
]

print("\n===== TOP PERFORMING PRODUCT =====")
print(
    f"{top_product['Product']} "
    f"with ₹{top_product['Total Sales']:,.0f} in sales"
)

# --------------------------------------------------
# VISUALIZATION 1
# SALES BY CATEGORY
# --------------------------------------------------

plt.figure(figsize=(8, 5))

category_sales.plot(
    kind="bar"
)

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales (₹)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# --------------------------------------------------
# VISUALIZATION 2
# SALES BY PRODUCT
# --------------------------------------------------

product_sales = (
    df.groupby("Product")["Total Sales"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(9, 5))

product_sales.plot(
    kind="bar"
)

plt.title("Sales by Product")
plt.xlabel("Product")
plt.ylabel("Total Sales (₹)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()