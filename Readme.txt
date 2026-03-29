# 📊 Deep-Dive Analysis & Interactive Dashboard

## Project Overview

This project demonstrates a **deep-dive analysis** of an e-commerce sales dataset and builds an **interactive dashboard** to visualize key business insights.

The dashboard helps stakeholders explore data effectively and make informed decisions using **Python**, **Dash**, **Plotly**, and **Pandas**.

---

## ✅ Features

1. **Key Performance Indicators (KPIs)**

   * Conversion Rate
   * Customer Churn Rate
   * Average Order Value
   * Total Revenue and Orders

2. **Deep-Dive Analysis**

   * Monthly revenue trends
   * Top-selling products
   * Revenue by customer city

3. **Interactive Dashboard**

   * Tabbed layout for easy navigation (like slides)
   * Hover, zoom, and filter interactions
   * Baby pink + white theme for a clean, professional look

---

## 🖼️ Dashboard Preview

### KPIs Tab

![KPI Tab](images/kpi_tab.png)
*Displays high-level metrics like conversion rate, churn rate, and average order value.*

### Monthly Revenue Tab

![Monthly Revenue](images/monthly_revenue_tab.png)
*Line chart showing monthly revenue trends.*

### Top Products Tab

![Top Products](images/top_products_tab.png)
*Bar chart highlighting top 10 products by revenue.*

### Customer Insights Tab

![Customer Insights](images/customer_insights_tab.png)
*Revenue distribution across cities.*

> **Tip:** You can also create GIFs showing hover interactions, tab switching, and chart zooms for a more dynamic portfolio display.

---

## 📂 Dataset

* File: `salesdataset.xlsx`
* Required columns:

| Column Name   | Description                    |
| ------------- | ------------------------------ |
| order_id      | Unique order identifier        |
| product_name  | Name of the product sold       |
| category      | Product category               |
| price         | Price per unit                 |
| quantity      | Quantity ordered               |
| order_date    | Date of the order (DD-MM-YYYY) |
| customer_city | City of the customer           |
| gender        | Gender of the customer         |
| total_sales   | Total value for the order      |
| year          | Year of the order              |
| month         | Month of the order             |

> Ensure the Excel file is in the same folder as the Python script for smooth execution.

---

## 🛠️ Technologies Used

* **Python 3.10+**
* **Pandas** – data manipulation
* **Plotly Express** – interactive charts
* **Dash** – interactive web dashboard
* **OpenPyXL** – read Excel files

---

## 🚀 Getting Started

1. Clone the repository or download files into a folder (e.g., `C:\DashboardProject`).
2. Place your dataset `salesdataset.xlsx` in the same folder.
3. Install required packages:

```bash
pip install dash pandas plotly openpyxl
```

4. Run the dashboard:

```bash
python dashboard.py
```

5. Open your browser and go to:

```
http://127.0.0.1:8050
```

---

## 🎨 Design & Aesthetics

* **Background:** Baby Pink (`#ffe4e1`)
* **Cards:** White (`#ffffff`) with soft borders
* **Text:** Dark Gray (`#333333`)
* **Borders & accents:** Light Pink (`#ffb6c1`)

> Clean, modern, and presentation-ready theme.

---

## 📈 Business Impact

* Provides **actionable insights** on sales performance and customer behavior
* Identifies **trending products and cities** for targeted marketing
* Monitors **key business metrics** for improved decision-making

---

## 📝 Author

**Gontla Srivalli Sreya**

* B.Tech in Artificial Intelligence & Machine Learning
* Passionate about **Data Analytics, BI, and Interactive Dashboards**

---




