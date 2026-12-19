# Supply Chain Risk Analytics

**An end-to-end data analytics project exploring shipment delivery
performance, logistics costs, data quality, and operational risks across
43 countries.**

[![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Data%20Analysis-Pandas-150458?logo=pandas)](https://pandas.pydata.org/)
[![MySQL](https://img.shields.io/badge/Database-MySQL-4479A1?logo=mysql)](https://www.mysql.com/)
[![Tableau](https://img.shields.io/badge/Dashboard-Tableau-E97627?logo=tableau)](https://www.tableau.com/)

## Project Overview

This project analyzes USAID supply-chain shipment pricing data to
understand delivery performance, compare logistics operations,
investigate data-quality issues, and identify potential cost and
delivery risks.

The analysis uses **10,324 cleaned records and 33 columns**, covering
**43 countries**. Python and Pandas were used for data preparation and
investigation, MySQL for data storage, SQL for business analysis, and
Tableau for interactive visual reporting.

> **Measurement note:** The dataset contains shipment-related line-item
> records. Record counts and delivery-status totals in this project
> should not automatically be interpreted as counts of unique physical
> shipments.

## Dashboard Preview

The Tableau dashboard, **Supply Chain Overview**, presents key
performance indicators and interactive visual analysis.

### Dashboard --- Part 1

![Supply Chain Overview --- Part 1](tableau/SupplyChainDashboard_1.png)

### Dashboard --- Part 2

![Supply Chain Overview --- Part 2](tableau/SupplyChainDashboard_2.png)

The dashboard includes: - Six KPI indicators. - A geographic view of
records by country. - Delivery-status distribution. - Country-level
comparisons. - Shipment analysis by category. - A yearly delivery
trend. - Interactive country selection to explore country-specific
information.

## Key Results

### Delivery performance

  Delivery status        Records      Share
  ----------------- ------------ ----------
  On time                  6,324     61.25%
  Early                    2,814     27.25%
  Late                     1,186     11.49%
  **Total**           **10,324**   **100%**

### Dashboard highlights

-   **43 countries** represented in the cleaned dataset.
-   **\$1,628M** total product value displayed in the Tableau overview
    (rounded as shown in the dashboard).
-   **South Africa:** 1,406 records in the dashboard's country
    comparison.
-   **Nigeria:** 1,194 records.
-   **Côte d'Ivoire:** 1,083 records.

These are descriptive results from the analyzed dataset, not proof of
causation or a forecast of future supply-chain performance.

## Tools and Technologies

  Tool             How it was used
  ---------------- ---------------------------------------------------------
  Python           Data preparation, validation, and investigation scripts
  Pandas           Data cleaning, transformation, and analysis
  MySQL            Storing and querying the cleaned dataset
  SQL              Business-focused analysis and aggregations
  Tableau          Interactive dashboard and visual exploration
  Git and GitHub   Version control and project documentation

## Project Workflow

1.  **Data preparation:** Loaded the source USAID shipment-pricing
    dataset, inspected its structure, cleaned and transformed the data,
    and prepared the processed dataset.
2.  **Data quality and validation:** Checked missing values, duplicates,
    invalid or unusual values, and business-rule consistency.
3.  **Exploratory investigation:** Examined delivery delays,
    shipment-mode completeness, ASN/DN reference consistency, freight
    and insurance values, and potential anomalies.
4.  **Database loading:** Imported the cleaned dataset into MySQL for
    structured querying.
5.  **SQL analysis:** Developed business-oriented queries to compare
    countries, vendors, shipment modes, product groups, delivery
    outcomes, freight costs, manufacturing sites, and time trends.
6.  **Dashboard development:** Built an interactive Tableau dashboard to
    communicate the main indicators and support country-level
    exploration.

## Business Questions Explored

The project investigates questions such as:

-   How are delivery records distributed across early, on-time, and late
    categories?
-   Which countries have the highest record volumes?
-   How does delivery performance vary by country and shipment mode?
-   How do vendors and manufacturing sites compare?
-   How do product groups and shipment activity vary?
-   What patterns appear in freight and insurance costs?
-   Are there missing or inconsistent shipment-mode and ASN/DN reference
    values?
-   Which records show unusually long delivery delays or unusual cost
    values?
-   How does delivery activity change over time?

## Repository Structure

``` text
SupplyChainRiskAnalytics/
│
├── data/
│   ├── raw/                 # Source dataset
│   └── processed/           # Cleaned dataset used for analysis
│
├── reports/
│   └── anomaly_investigation/  # Investigation outputs and reports
│
├── sql/                     # SQL business-analysis queries
│
├── src/                     # Python cleaning, validation, and analysis scripts
│
├── tableau/
│   ├── SupplyChainDashboard_1.png
│   ├── SupplyChainDashboard_2.png
│   └── SupplyChainRiskDashboard.twb
│
├── .gitignore
├── README.md
└── requirements.txt
```

## Running the Python Analysis

Clone the repository:

``` bash
git clone https://github.com/Bhushangcoe/SupplyChainRiskAnalytics.git
cd SupplyChainRiskAnalytics
```

Create and activate a virtual environment (Windows):

``` bash
python -m venv .venv
.venv\Scripts\activate
```

Install dependencies:

``` bash
pip install -r requirements.txt
```

Run the Python scripts from the project root using the script names
available in `src/`. The processed dataset is located in
`data/processed/`.

## SQL and Tableau

-   The `sql/` folder contains SQL queries for business analysis.
    Configure your local MySQL connection and import the processed
    dataset before running them.
-   The `tableau/` folder contains the Tableau workbook and dashboard
    preview images. Open `SupplyChainRiskDashboard.twb` with Tableau
    Desktop. If Tableau prompts for a data connection, reconnect it to
    your local processed dataset or database.

## Skills Demonstrated

-   Data cleaning and transformation
-   Exploratory data analysis
-   Data quality assessment and business-rule validation
-   Missing-value and anomaly investigation
-   Delivery-performance analysis
-   Cost and freight analysis
-   SQL querying and aggregation
-   Relational database workflow with MySQL
-   Interactive dashboard design with Tableau
-   Project documentation and Git version control

## Project Links

-   **GitHub Repository:**
    [SupplyChainRiskAnalytics](https://github.com/Bhushangcoe/SupplyChainRiskAnalytics)
-   **Dashboard Screenshot --- Part 1:** [View
    image](https://github.com/Bhushangcoe/SupplyChainRiskAnalytics/blob/main/tableau/SupplyChainDashboard_1.png)
-   **Dashboard Screenshot --- Part 2:** [View
    image](https://github.com/Bhushangcoe/SupplyChainRiskAnalytics/blob/main/tableau/SupplyChainDashboard_2.png)
-   **LinkedIn:** [Bhushan
    Gangurde](https://www.linkedin.com/in/bhushan-gangurde56/)

## Author

**Bhushan Shivdas Gangurde**\
Aspiring Data Analyst

[GitHub](https://github.com/Bhushangcoe) \|
[LinkedIn](https://www.linkedin.com/in/bhushan-gangurde56/)

------------------------------------------------------------------------

*This project was developed for practical learning and portfolio
demonstration using a public USAID shipment-pricing dataset.*
