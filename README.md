# BigMart India Retail Sales & Outlet Performance Analysis

## Project Overview

This project performs exploratory data analysis (EDA) on BigMart retail sales data using Python.

The analysis focuses on understanding product sales, outlet performance, city-tier performance, pricing relationships, outlet characteristics, and product-level sales patterns.

The dataset contains 8,523 item-outlet records covering 1,559 unique products across 10 outlets.

---

## Business Problem

The objective of this project is to identify patterns and trends in retail sales and understand how sales vary across:

- Outlet types
- City tiers
- Product types
- Outlet sizes
- Item MRP
- Outlet age
- Item fat content

The analysis converts raw retail data into meaningful insights that can help understand product and outlet performance.

---

## Dataset

The project uses the BigMart Sales dataset.

The dataset contains product-level and outlet-level information including:

- Item characteristics
- Item MRP
- Item visibility
- Item type
- Outlet characteristics
- Outlet location type
- Outlet size
- Outlet type
- Item outlet sales

### Dataset Statistics

| Metric | Value |
|---|---:|
| Item-Outlet Records | 8,523 |
| Unique Products | 1,559 |
| Outlets | 10 |
| Features | 12 |
| Total Sales | ₹18.59M |

---

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib

---

## Data Cleaning

The following preprocessing steps were performed:

- Standardized inconsistent `Item_Fat_Content` labels.
- Handled missing `Item_Weight` values using item-level mean imputation.
- Used overall mean imputation for any remaining missing item weights.
- Handled missing `Outlet_Size` values using the most common outlet size within each outlet location tier.
- Created an `Outlet_Age` feature using 2013 as the dataset reference year.
- Verified that no missing values remained after cleaning.

---

## Exploratory Data Analysis

The analysis covers:

1. Sales by outlet type
2. Sales by city tier
3. Sales by item type
4. Top products by total sales
5. Average sales by outlet size
6. Item MRP and sales correlation
7. Outlet age and sales correlation
8. Sales distribution by item fat content

---

## Key Findings

- Total sales across the dataset were approximately **₹18.59 million**.
- Supermarket Type 1 generated the highest total sales at approximately **₹12.92 million**, representing **69.48%** of total sales.
- Supermarket Type 3 had the highest average sales per item-outlet record at approximately **₹3,694**.
- Tier 3 generated the highest total sales among the three city tiers, contributing approximately **41.08%** of total sales.
- Tier 2 had the highest average sales per item-outlet record among the city tiers.
- Fruits and Vegetables was the highest-selling item type by total sales at approximately **₹2.82 million**.
- The correlation between Item MRP and Item Outlet Sales was **0.568**, indicating a moderate positive linear association.
- The correlation between Outlet Age and Sales was **0.049**, indicating very little linear association in this dataset.

---

## Business Insights

### Outlet Performance

Supermarket Type 1 is the largest contributor to total sales, while Supermarket Type 3 has the highest average sales per item-outlet record.

This shows why total sales and average sales should be considered separately when evaluating outlet performance.

### City Tier Performance

Tier 3 contributes the largest share of total sales, while Tier 2 has the highest average sales per item-outlet record.

The difference demonstrates that total sales can be influenced by the number and distribution of item-outlet records.

### Product Performance

Fruits and Vegetables generates the highest total sales among item types, followed by Snack Foods.

Starchy Foods has the highest average sales per item-outlet record.

### Pricing Relationship

Item MRP has a correlation of **0.568** with Item Outlet Sales, suggesting a moderate positive linear association.

However, correlation does not establish that higher MRP causes higher sales.

### Outlet Age

Outlet Age has a correlation of only **0.049** with sales, suggesting very little linear association between outlet age and sales in this dataset.

---

## Visualizations

### 1. Sales by Outlet Type

![Sales by Outlet Type](output/1_sales_by_outlet_type.png)

### 2. Sales by City Tier

![Sales by City Tier](output/2_sales_by_city_tier.png)

### 3. Top Item Types by Sales

![Top Item Types](output/3_top_item_types.png)

### 4. Item MRP vs Sales

![MRP vs Sales](output/4_mrp_vs_sales.png)

### 5. Average Sales by Outlet Size

![Sales by Outlet Size](output/5_sales_by_outlet_size.png)

---

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/hgauba10/BigMart-India-Retail-EDA.git
cd BigMart-India-Retail-EDA