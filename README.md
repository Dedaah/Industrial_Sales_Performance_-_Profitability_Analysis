# Industrial Sales Performance & Profitability Analysis

## Project Overview

This project uses Python to analyse industrial sales data from 2025 and 2026, with the aim of evaluating product performance, revenue generation, gross profitability, and customer growth.

The analysis explores how different products contribute to overall revenue and gross profit, compares product performance across two datasets, and investigates the customer growth drivers behind Asset Protection System sales.

Using Python, Pandas, and Matplotlib, the project demonstrates practical data analysis skills, including data cleaning, data integration, financial calculations, exploratory data analysis, and data visualisation.

**Note:** All datasets used in this project are simulated and do not represent actual company sales transactions.

## Business Questions

This project was guided by three main business questions:

1. **Product Performance:** Which products contribute most to total revenue and gross profit, and which products have the strongest gross profit margins?
2. **Year-on-Year Comparison:** How did product revenue and gross profit change between the 2025 and 2026 datasets?
3. **Customer Performance:** Did the growth in Asset Protection System revenue in the 2026 dataset come from acquiring more customers, retaining existing customers, or increasing sales to existing customers?

## Tools and Technologies

| Tool / Library | Purpose |
|---|---|
| Python | Data analysis and scripting |
| Pandas | Data cleaning, manipulation, integration, and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualisation |
| VS Code | Development environment |
| Git and GitHub | Version control and project hosting |

## Project Structure

```text
Industrial_Sales_Performance_&_Profitability_Analysis/
│
├── data/
│   ├── raw/                 # Original datasets
│   └── processed/           # Cleaned datasets
│
├── notebooks/               # Interactive analysis notebooks (if applicable)
│
├── src/
│   └── main.py              # Main Python analysis script
│
├── visualizations/          # Generated charts and visualisations
│
├── reports/
│   └── sales_performance_report.md
│
└── README.md
```

## Key Findings

### Product Performance
- Asset Protection System generated the highest total revenue of GHS 63,000.
- Rust Preventive recorded the highest gross profit of GHS 25,380 and the highest gross profit margin of approximately 43.55%.
- Protective Sealant recorded the lowest gross profit margin at 35%.

### Product Performance Comparison
- Rust Preventive led product revenue in the 2025 dataset.
- Asset Protection System led product revenue in the 2026 dataset, increasing from GHS 18,000 to GHS 45,000.
- Asset Protection System maintained a gross profit margin of approximately 36.67% across both datasets.

### Customer Performance
- Asset Protection System customers increased from 3 to 4 across the two datasets.
- The observed customer retention rate was 100%.
- All three returning customers increased their revenue contributions in the 2026 dataset.
- BuildRight Ghana appeared in the 2026 dataset but not in the 2025 dataset.

## Business Recommendations

- Evaluate opportunities to expand Rust Preventive, considering its strong gross profit and margin.
- Investigate the factors behind Asset Protection System's revenue growth.
- Strengthen relationships with returning customers to sustain revenue growth.
- Review Protective Sealant's cost structure and pricing strategy to identify opportunities to improve its gross profit margin.

## Limitations

- The datasets are simulated and do not represent actual company sales transactions.
- The 2025 dataset covers January to June, while the 2026 dataset covers January to May. Comparisons therefore reflect the available periods rather than complete financial years.
- Customers appearing in the 2026 dataset but not in the 2025 dataset cannot automatically be classified as newly acquired customers.
- Gross profit calculations exclude operating expenses and should not be interpreted as net profit.
- The relatively small dataset may not represent the performance patterns of a larger industrial business.

## Detailed Report

For a more detailed explanation of the methodology, findings, and business recommendations, see the [Sales Performance Report](reports/sales_performance_report.md).

## Author

**Gifty Kumah**

