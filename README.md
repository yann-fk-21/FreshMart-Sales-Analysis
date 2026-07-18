# FreshMart Sales Analysis

[![Project Status: Active](https://img.shields.io/badge/Project%20Status-Active-brightgreen.svg)]()
[![Python: 3.8+](https://img.shields.io/badge/Python-3.8+-blue.svg)]()

## Business Context
FreshMart is a leading supermarket chain with multiple branches across major cities. To maintain its competitive edge and optimize operational efficiency, the company requires a data-driven approach to understand its sales performance.

This project analyzes transactional data from FreshMart to identify key trends, customer behavior patterns, and optimization opportunities for inventory and marketing strategies.

## Project Objectives
The primary goal of this analysis is to provide FreshMart's management with actionable insights through:
*   **Data Quality Assessment:** Identifying and rectifying inconsistencies in transactional records.
*   **Sales Performance Analysis:** Evaluating revenue trends across different branches and product lines.
*   **Customer Profiling:** Understanding purchasing habits based on customer types and payment methods.
*   **Feature Engineering:** Enhancing the dataset with temporal features (Day, Month, Hour) to identify peak shopping periods.

## Dataset Overview
The analysis is based on FreshMart's historical transactional data, which includes:
*   **Transaction Details:** Invoice ID, Date, Time.
*   **Store Information:** Branch, City.
*   **Customer Information:** Customer type (Member/Normal), Gender.
*   **Product Information:** Product line, Unit price, Quantity.
*   **Financial Metrics:** Tax, Total, Cost of Goods Sold (COGS), Gross margin percentage, Gross income.

## Key Findings (Summary)
*   **Data Integrity:** The initial audit revealed inconsistencies in column naming and temporal data types, which were resolved during the cleaning phase.
*   **Outlier Detection:** High-value transactions were identified in `Tax`, `Sales`, and `Gross Income`, prompting a strategic review of premium product performance.
*   **Temporal Trends:** Initial data understanding indicates significant variations in sales volume based on time of day and day of the week.

## Project Structure
```text
FreshMart-Sales-Analysis/
├── data/
│   ├── raw/                # Original transactional data
│   └── processed/          # Cleaned and transformed data for analysis
├── notebooks/
│   ├── 01_data_understanding.ipynb   # Initial data audit and profiling
│   ├── 02_data_cleaning.ipynb        # Data preparation and outlier handling
│   └── 03_exploratory_data_analysis.ipynb # Business insight generation
├── src/                    # Modular Python scripts for reusable logic
│   ├── feature_engineering.py        # Temporal transformations
│   └── helpers.py                    # Utility functions for I/O and statistics
├── requirements.txt        # Project dependencies
└── README.md               # Project documentation
```

## Technical Implementation
### Data Pipeline
1.  **Data Understanding:** Automated profiling of 1,000+ transactions to identify distribution patterns and data quality issues.
2.  **Cleaning & Transformation:**
    *   Standardization of financial column nomenclature.
    *   Outlier removal using the Interquartile Range (IQR) method to ensure statistical robustness.
    *   Conversion of temporal strings into datetime objects and subsequent feature extraction.
3.  **Analysis:** Visual and statistical exploration of sales drivers (currently in progress).

### Technologies Used
*   **Language:** Python 3.x
*   **Data Manipulation:** Pandas, NumPy
*   **Visualization:** Matplotlib, Seaborn
*   **Environment:** Jupyter Notebooks

## How to Run This Project
1.  Clone the repository:
    ```bash
    git clone https://github.com/your-username/FreshMart-Sales-Analysis.git
    ```
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
3.  Navigate to the `notebooks/` directory and run the notebooks in sequential order.

