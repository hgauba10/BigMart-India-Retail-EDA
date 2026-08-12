"""
BigMart Retail Sales EDA — Indian Retail Chain

Exploratory data analysis on 8,523 item-outlet records across
10 BigMart outlets in India to understand product and outlet sales.

Dataset: BigMart Sales (Analytics Vidhya practice dataset)
Author: Harshit Gauba
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

pd.set_option("display.width", 120)

# ---------------------------------------------------------------
# 1. Load Data
# ---------------------------------------------------------------

df = pd.read_csv("data/bigmart.csv")

print("Rows, Columns:", df.shape)

print("\nMissing values before cleaning:")
print(df.isna().sum())


# ---------------------------------------------------------------
# 2. Data Cleaning
# ---------------------------------------------------------------

# Standardize inconsistent fat-content labels
df["Item_Fat_Content"] = df["Item_Fat_Content"].replace({
    "LF": "Low Fat",
    "low fat": "Low Fat",
    "reg": "Regular"
})

# Fill missing Item_Weight values using the mean weight
# of the same item across other outlets.
df["Item_Weight"] = df.groupby("Item_Identifier")["Item_Weight"].transform(
    lambda s: s.fillna(s.mean())
)

# Fill any remaining missing weights using overall mean.
df["Item_Weight"] = df["Item_Weight"].fillna(df["Item_Weight"].mean())

# Fill missing Outlet_Size using the most common outlet size
# within each outlet location tier.
mode_by_location = df.groupby("Outlet_Location_Type")["Outlet_Size"].agg(
    lambda s: s.mode().iloc[0] if not s.mode().empty else "Small"
)

df["Outlet_Size"] = df.apply(
    lambda row: (
        mode_by_location[row["Outlet_Location_Type"]]
        if pd.isna(row["Outlet_Size"])
        else row["Outlet_Size"]
    ),
    axis=1
)

# Calculate outlet age relative to the dataset reference year.
REFERENCE_YEAR = 2013
df["Outlet_Age"] = REFERENCE_YEAR - df["Outlet_Establishment_Year"]

print("\nMissing values after cleaning:", df.isna().sum().sum())


# ---------------------------------------------------------------
# 3. Key Summary Metrics
# ---------------------------------------------------------------

total_sales = df["Item_Outlet_Sales"].sum()
avg_sales_per_record = df["Item_Outlet_Sales"].mean()
unique_products = df["Item_Identifier"].nunique()
unique_outlets = df["Outlet_Identifier"].nunique()

summary = {
    "Total Item-Outlet Records": len(df),
    "Unique Products": unique_products,
    "Total Outlets": unique_outlets,
    "Total Sales (Rs.)": round(total_sales, 2),
    "Avg Sales per Item-Outlet Record (Rs.)": round(avg_sales_per_record, 2),
    "Avg Item MRP (Rs.)": round(df["Item_MRP"].mean(), 2),
}

print("\nSummary:")
for key, value in summary.items():
    print(f"{key}: {value}")


# ---------------------------------------------------------------
# 4. Sales by Outlet Type
# ---------------------------------------------------------------

outlet_type_summary = df.groupby("Outlet_Type").agg(
    Total_Sales=("Item_Outlet_Sales", "sum"),
    Avg_Sales=("Item_Outlet_Sales", "mean"),
    Item_Outlet_Records=("Item_Identifier", "count")
).sort_values("Total_Sales", ascending=False)

outlet_type_summary["Sales_Share_%"] = (
    outlet_type_summary["Total_Sales"] / total_sales * 100
)

print("\nBy Outlet Type:")
print(outlet_type_summary.round(2))


# ---------------------------------------------------------------
# 5. Sales by City Tier
# ---------------------------------------------------------------

tier_summary = df.groupby("Outlet_Location_Type").agg(
    Total_Sales=("Item_Outlet_Sales", "sum"),
    Avg_Sales=("Item_Outlet_Sales", "mean"),
    Item_Outlet_Records=("Item_Identifier", "count")
).sort_values("Total_Sales", ascending=False)

tier_summary["Sales_Share_%"] = (
    tier_summary["Total_Sales"] / total_sales * 100
)

print("\nBy City Tier:")
print(tier_summary.round(2))


# ---------------------------------------------------------------
# 6. Sales by Item Type
# ---------------------------------------------------------------

item_type_summary = (
    df.groupby("Item_Type")["Item_Outlet_Sales"]
    .sum()
    .sort_values(ascending=False)
)

item_type_avg = (
    df.groupby("Item_Type")["Item_Outlet_Sales"]
    .mean()
    .sort_values(ascending=False)
)

print("\nTop 5 Item Types by Total Sales:")
print(item_type_summary.head(5).round(2))

print("\nTop 5 Item Types by Average Sales:")
print(item_type_avg.head(5).round(2))


# ---------------------------------------------------------------
# 7. Top Products by Total Sales
# ---------------------------------------------------------------

product_sales = (
    df.groupby("Item_Identifier")["Item_Outlet_Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTop 10 Products by Total Sales:")
print(product_sales.head(10).round(2))


# ---------------------------------------------------------------
# 8. MRP vs Sales Relationship
# ---------------------------------------------------------------

mrp_sales_corr = df["Item_MRP"].corr(df["Item_Outlet_Sales"])

print(
    f"\nCorrelation between Item MRP and Sales: "
    f"{mrp_sales_corr:.3f}"
)


# ---------------------------------------------------------------
# 9. Outlet Size Analysis
# ---------------------------------------------------------------

size_summary = (
    df.groupby("Outlet_Size")["Item_Outlet_Sales"]
    .mean()
    .sort_values(ascending=False)
)

print("\nAverage Sales by Outlet Size:")
print(size_summary.round(2))


# ---------------------------------------------------------------
# 10. Outlet Age vs Sales
# ---------------------------------------------------------------

age_corr = df["Outlet_Age"].corr(df["Item_Outlet_Sales"])

print(
    f"\nCorrelation between Outlet Age and Sales: "
    f"{age_corr:.3f}"
)


# ---------------------------------------------------------------
# 11. Fat Content Analysis
# ---------------------------------------------------------------

fat_summary = df["Item_Fat_Content"].value_counts()

fat_sales = (
    df.groupby("Item_Fat_Content")["Item_Outlet_Sales"]
    .agg(["sum", "mean"])
    .sort_values("sum", ascending=False)
)

print("\nItem Fat Content Mix:")
print(fat_summary)

print("\nSales by Fat Content:")
print(fat_sales.round(2))


# ---------------------------------------------------------------
# 12. Business Insights
# ---------------------------------------------------------------

top_outlet_type = outlet_type_summary["Total_Sales"].idxmax()
top_outlet_type_sales = outlet_type_summary.loc[
    top_outlet_type, "Total_Sales"
]

top_avg_outlet_type = outlet_type_summary["Avg_Sales"].idxmax()
top_avg_outlet_sales = outlet_type_summary.loc[
    top_avg_outlet_type, "Avg_Sales"
]

top_tier = tier_summary["Total_Sales"].idxmax()
top_avg_tier = tier_summary["Avg_Sales"].idxmax()

top_item_type = item_type_summary.idxmax()
top_item_type_sales = item_type_summary.max()

print("\nKey Business Insights:")

print(
    f"1. {top_outlet_type} generates the highest total sales "
    f"at Rs. {top_outlet_type_sales:,.2f}."
)

print(
    f"2. {top_avg_outlet_type} has the highest average "
    f"sales per item-outlet record at Rs. {top_avg_outlet_sales:,.2f}."
)

print(
    f"3. {top_tier} contributes the highest total sales "
    f"among the three city tiers."
)

print(
    f"4. {top_avg_tier} has the highest average sales "
    f"per item-outlet record among the city tiers."
)

print(
    f"5. {top_item_type} is the highest-selling item type "
    f"with total sales of Rs. {top_item_type_sales:,.2f}."
)

print(
    f"6. Item MRP and sales have a correlation of "
    f"{mrp_sales_corr:.3f}, indicating a moderate positive "
    f"linear association."
)

print(
    f"7. Outlet age and sales have a correlation of "
    f"{age_corr:.3f}, indicating very little linear association."
)


# ===============================================================
# VISUALIZATIONS
# ===============================================================

plt.style.use("seaborn-v0_8-whitegrid")


# ---------------------------------------------------------------
# Chart 1: Total Sales by Outlet Type
# ---------------------------------------------------------------

fig, ax = plt.subplots(figsize=(8, 5))

outlet_type_summary["Total_Sales"].plot(
    kind="bar",
    ax=ax
)

ax.set_title("Total Sales by Outlet Type")
ax.set_ylabel("Total Sales (Rs.)")
ax.set_xlabel("Outlet Type")
plt.xticks(rotation=20, ha="right")

plt.tight_layout()
plt.savefig(
    "output/1_sales_by_outlet_type.png",
    dpi=150
)
plt.close()


# ---------------------------------------------------------------
# Chart 2: Total Sales by City Tier
# ---------------------------------------------------------------

fig, ax = plt.subplots(figsize=(8, 5))

tier_summary["Total_Sales"].sort_values().plot(
    kind="barh",
    ax=ax
)

ax.set_title("Total Sales by City Tier")
ax.set_xlabel("Total Sales (Rs.)")
ax.set_ylabel("City Tier")

plt.tight_layout()
plt.savefig(
    "output/2_sales_by_city_tier.png",
    dpi=150
)
plt.close()


# ---------------------------------------------------------------
# Chart 3: Top 8 Item Types by Sales
# ---------------------------------------------------------------

fig, ax = plt.subplots(figsize=(9, 6))

top8 = item_type_summary.head(8).sort_values()

ax.barh(
    top8.index,
    top8.values
)

ax.set_title("Top 8 Item Types by Total Sales")
ax.set_xlabel("Total Sales (Rs.)")
ax.set_ylabel("Item Type")

plt.tight_layout()
plt.savefig(
    "output/3_top_item_types.png",
    dpi=150
)
plt.close()


# ---------------------------------------------------------------
# Chart 4: MRP vs Sales
# ---------------------------------------------------------------

fig, ax = plt.subplots(figsize=(8, 5))

sample = df.sample(
    min(2000, len(df)),
    random_state=42
)

ax.scatter(
    sample["Item_MRP"],
    sample["Item_Outlet_Sales"],
    alpha=0.35,
    s=12
)

ax.set_xlabel("Item MRP (Rs.)")
ax.set_ylabel("Item Outlet Sales (Rs.)")

ax.set_title(
    f"Item MRP vs Sales "
    f"(Correlation = {mrp_sales_corr:.2f})"
)

plt.tight_layout()
plt.savefig(
    "output/4_mrp_vs_sales.png",
    dpi=150
)
plt.close()


# ---------------------------------------------------------------
# Chart 5: Average Sales by Outlet Size
# ---------------------------------------------------------------

fig, ax = plt.subplots(figsize=(7, 5))

size_summary.plot(
    kind="bar",
    ax=ax
)

ax.set_title("Average Sales per Item-Outlet Record by Outlet Size")
ax.set_ylabel("Average Sales (Rs.)")
ax.set_xlabel("Outlet Size")

plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig(
    "output/5_sales_by_outlet_size.png",
    dpi=150
)
plt.close()


# ---------------------------------------------------------------
# Completion
# ---------------------------------------------------------------

print("\nAll charts saved to output/")
print("EDA completed successfully.")