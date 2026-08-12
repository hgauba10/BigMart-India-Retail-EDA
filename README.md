# BigMart Retail Sales EDA — Indian Retail Chain

Exploratory data analysis on **8,523 products** sold across **10 BigMart
outlets** in India (spanning Tier 1, Tier 2, and Tier 3 cities) to identify
what drives item- and outlet-level sales.

## What this does
- Cleans the dataset: standardizes inconsistent category labels
  (`LF`/`low fat`/`Low Fat` → `Low Fat`), imputes 1,463 missing `Item_Weight`
  values using per-item averages, and imputes 2,410 missing `Outlet_Size`
  values using the most common size for that outlet's city tier
- Computes summary KPIs: total sales, average sales per product, average MRP
- Breaks down sales by **Outlet Type**, **City Tier**, and **Product Category**
- Tests the relationship between **MRP and sales**, and between **outlet age
  and sales**
- Compares performance across **outlet sizes**

## Key findings
- Total sales across all outlets: **Rs. 1.86 crore** (8,523 products, 10 outlets)
- **Supermarket Type1** outlets drive ~70% of total sales, while **Grocery
  Stores** underperform sharply — averaging only **Rs. 340/product** vs.
  **Rs. 2,316** for Supermarket Type1
- **Tier 3 cities generate the highest total sales (Rs. 76.4L)**, ahead of
  Tier 2 and Tier 1 — despite the assumption that larger metros (Tier 1)
  would lead, smaller-city outlets are the strongest revenue contributors
- **Item MRP correlates moderately with sales (r = 0.57)** — pricier items
  tend to sell for more, as expected, but it's far from the only driver
- **Outlet age has almost no relationship with sales (r = 0.05)** — older
  outlets aren't inherently higher-performing
- **Fruits & Vegetables and Snack Foods** are the top-selling product
  categories

## Tech stack
Python, pandas, NumPy, Matplotlib

## How to run
```bash
pip install pandas matplotlib numpy
python eda_analysis.py
```
Charts are saved to `output/`.

## Dataset
BigMart Sales dataset — a well-known Indian retail-chain dataset (Analytics
Vidhya practice problem) covering 1,559 products across 10 stores in
different Indian cities.
