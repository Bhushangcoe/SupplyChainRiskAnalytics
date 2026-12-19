# Supply Chain Risk Analytics

**An end-to-end Data Analytics project using Python, Pandas, MySQL, SQL, and Tableau.**

## Project Overview

This project analyzes 10,324 supply chain records across 43 countries to evaluate delivery performance, logistics costs, shipment operations, and potential supply chain risks.

The objective is to transform shipment data into actionable business insights through data cleaning, SQL analysis, and interactive visualization.

## Tools & Technologies

- Python
- Pandas
- MySQL
- SQL
- Tableau
- Excel / CSV

## Project Workflow

### 1. Data Cleaning and Analysis – Python
- Cleaned and transformed shipment data.
- Performed data quality checks and business rule validation.
- Investigated missing values and anomalies.
- Analyzed delivery delays and freight cost variations.

### 2. Database Management – MySQL
- Imported cleaned data into MySQL.
- Created the shipments table.
- Prepared structured data for SQL analysis.

### 3. SQL Business Analysis
Performed business analysis on:
- Country-wise shipment performance.
- Shipment mode performance.
- Vendor performance.
- Delivery status.
- Monthly shipment trends.
- Product group analysis.
- Freight cost analysis.
- Manufacturing site performance.
- High-risk shipment records.

### 4. Tableau Dashboard – Supply Chain Overview

Created an interactive dashboard containing:
- 6 KPI indicators.
- Geographic shipment map.
- Delivery status donut chart.
- Shipment analysis bar chart.
- Monthly trend line chart.
- Interactive country selection for country-specific insights.

## Dashboard Preview

### Supply Chain Overview – Part 1
![Dashboard Part 1](tableau/SupplyChainDashboard_1.png)

### Supply Chain Overview – Part 2
![Dashboard Part 2](tableau/SupplyChainDashboard_2.png)

## Key Findings

| Metric | Result |
|---|---:|
| Shipment Records | 10,324 |
| Countries | 43 |
| Early Deliveries | 2,814 |
| On-Time Deliveries | 6,324 |
| Late Deliveries | 1,186 |

Additional investigations identified missing shipment modes, freight cost variations, and data quality issues.

## Project Structure

```text
SupplyChainRiskAnalytics/
├── data/
├── src/
├── sql/
├── tableau/
├── reports/
├── README.md
├── requirements.txt
└── .gitignore
```

## Business Value

This project demonstrates how data analytics can help monitor delivery performance, investigate logistics costs, identify operational risks, and support data-driven supply chain decisions.

## Author

**Bhushan Shivdas Gangurde**

Aspiring Data Analyst | Python | SQL | MySQL | Tableau

