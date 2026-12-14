# Retail Sales Analysis & Business Reporting

Comprehensive **Excel, Python & Business Intelligence Reporting** project analyzing **2,500 Indian B2B & B2C retail orders** across **4 regions**, **16 cities**, and **12 sales representatives** to evaluate revenue growth, profit margins, discount impact, and regional sales performance.

---

## Executive Summary & Key Metrics

| Metric | Value | Business Insight |
| :--- | :--- | :--- |
| **Total Net Sales** | **₹102,687,696 (₹10.27 Cr)** | Strong Q3–Q4 momentum across all regions |
| **Total Net Profit** | **₹16,112,951 (₹161.13 L)** | Healthy **15.69%** overall net profit margin |
| **Total Orders Analyzed** | **2,500 Orders** | Across Consumer, Corporate & Small Business segments |
| **Top Revenue Category** | **Technology (₹508.78L)** | High-ticket Laptops & Smartphones drive top-line revenue |
| **Leading Sales Region** | **West Region (₹332.12L)** | Led by Mumbai, Pune, Ahmedabad & Surat |
| **Top Sales Representative** | **Aarav Mehta (₹115.09L)** | Consistent high-margin deal closures |

---

## Visual Insights & Business Reporting

### 1. Sub-Category Sales vs. Profitability
![Sub-Category Sales and Profit](images/subcategory_sales_profit.png)

### 2. Monthly Sales & Profit Trajectory (FY 2025)
![Monthly Sales Profit Trend](images/monthly_sales_profit_trend.png)

### 3. Regional Revenue & Customer Segment Mix
![Regional and Segment Mix](images/regional_and_segment_mix.png)

### 4. Sales Representative Performance Leaderboard
![Top Sales Reps Leaderboard](images/top_sales_reps_leaderboard.png)

---

## Excel Workbook Highlights (`reports/Retail_Sales_Business_Report.xlsx`)

* **Sheet 1 — Executive Dashboard:** Dynamic KPI cards (`SUM`, `COUNTA`), Category & Regional summary tables powered by `SUMIF` / `COUNTIF`, and embedded Bar & Pie charts.
* **Sheet 2 — Sales Rep Scorecard:** Automated rep-level tracking of closed orders, total net sales, profit generated, and average margin percentage.
* **Sheet 3 — Sales Data:** Clean, filter-enabled 2,500-row dataset formatted with frozen headers and alternating row styling.

---

## Project Structure

```text
Retail-Sales-Analysis-Business-Reporting/
├── data/
│   └── retail_sales_raw_data.csv             # 2,500 retail sales transactions dataset
├── images/
│   ├── subcategory_sales_profit.png          # Sub-category revenue & profit comparison
│   ├── monthly_sales_profit_trend.png        # Monthly trajectory visualization
│   ├── regional_and_segment_mix.png          # Regional & customer segment breakdown
│   └── top_sales_reps_leaderboard.png        # Top performing sales reps chart
├── reports/
│   └── Retail_Sales_Business_Report.xlsx     # Multi-sheet dynamic Excel dashboard
├── scripts/
│   └── sales_analysis_reporting.py           # Python script for automated KPI & rep reporting
└── README.md                                 # Executive summary & visual report
```

---

## How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Beniwalanshu/Retail-Sales-Analysis-Business-Reporting.git
   cd Retail-Sales-Analysis-Business-Reporting
   ```
2. **Run the Python Reporting Script:**
   ```bash
   python scripts/sales_analysis_reporting.py
   ```
3. **Explore the Excel Dashboard:**
   Open `reports/Retail_Sales_Business_Report.xlsx` in Microsoft Excel to inspect live formulas and interactive charts.
