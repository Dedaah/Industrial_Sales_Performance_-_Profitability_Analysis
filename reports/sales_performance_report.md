# Industrial Sales Performance & Profitability Analysis

## 1. Executive Summary

This project analyses industrial sales data from 2025 and 2026 to evaluate product performance, revenue generation, gross profitability, and customer growth.

Using Python, Pandas, and Matplotlib, the analysis involved data cleaning, integration, financial calculations, and data visualisation. Five product categories were examined to identify their contributions to revenue and gross profit, while a separate customer analysis investigated the growth of Asset Protection System sales.

The findings showed that Asset Protection System generated the highest total revenue across the combined dataset, while Rust Preventive recorded the highest gross profit and gross profit margin. Asset Protection System also experienced notable revenue growth in the observed 2026 records, supported by purchases from a new customer in the dataset and increased spending among returning customers.

The project demonstrates how data analysis can support business decisions relating to product performance, profitability, and customer development.

**Note:** The datasets used in this project are simulated and do not represent actual company sales transactions.

## 2. Project Objectives

The primary objective of this project was to analyse industrial sales data to generate insights into business performance and profitability.

The analysis focused on answering the following business questions:

1. **Product Performance:** Which products contribute most to total revenue and gross profit, and which products have the strongest gross profit margins?
2. **Year-on-Year Product Performance:** How did product revenue and gross profit change between the 2025 and 2026 datasets?
3. **Customer Performance:** Did the growth in Asset Protection System revenue in the 2026 dataset come from acquiring more customers, retaining existing customers, or increasing sales to existing customers?

The analysis aimed to translate sales data into meaningful business insights that could support product, profitability, and customer management decisions.

## 3. Methodology

The project followed a structured data analysis process using Python.

### 3.1 Data Preparation and Cleaning
- Imported the sales datasets for 2025 and 2026, alongside supporting product, customer, and branch datasets.
- Inspected the datasets for missing values, duplicate records, invalid quantities, and invalid prices.
- Converted date columns into appropriate datetime formats.
- Saved the cleaned sales datasets for further analysis.

### 3.2 Data Integration
- Combined the 2025 and 2026 sales datasets into one dataset.
- Merged sales records with product, customer, and branch information using their respective identifiers.
- Created a consolidated dataset for analysis.

### 3.3 Financial Calculations
Calculated the following metrics:
- **Revenue:** Unit Price × Quantity
- **Total Cost:** Unit Cost × Quantity
- **Gross Profit:** Revenue − Total Cost
- **Gross Profit Margin:** (Gross Profit ÷ Revenue) × 100

### 3.4 Data Analysis
- Grouped sales data by product to evaluate revenue, total cost, gross profit, and gross profit margin.
- Compared product revenue and gross profit across the two datasets.
- Analysed Asset Protection System customer revenue to identify returning customers, new customers in the observed records, and changes in customer spending.
- Calculated customer retention and customer growth rates.

### 3.5 Data Visualisation
Used Matplotlib to create four visualisations:
- Total revenue by product.
- Total gross profit by product.
- Gross profit margin by product and year.
- Asset Protection System customer revenue comparison between 2025 and 2026.

## 4. Key Findings

### 4.1 Product Performance and Profitability

The combined sales analysis revealed differences in product revenue and profitability.

- **Asset Protection System** generated the highest total revenue of GHS 63,000.
- **Rust Preventive** recorded the highest gross profit of GHS 25,380 and the highest gross profit margin of approximately 43.55%.
- **Protective Sealant** recorded the lowest gross profit margin at 35%.
- **Industrial Coating** recorded the lowest total revenue and gross profit among the five products.

These findings indicate that generating the highest revenue does not necessarily mean generating the highest gross profit or having the strongest profit margin.

### 4.2 Product Performance Across the Two Datasets

Comparing the 2025 and 2026 records revealed changes in product performance.

- Rust Preventive recorded the highest revenue in the 2025 dataset, while Asset Protection System led in the 2026 dataset.
- Asset Protection System revenue increased from GHS 18,000 to GHS 45,000.
- Rust Preventive revenue decreased slightly from GHS 29,760 to GHS 28,520.
- Asset Protection System maintained a gross profit margin of approximately 36.67% across both datasets.

### 4.3 Asset Protection System Customer Performance

The customer analysis identified the following:

- The number of customers purchasing Asset Protection System increased from 3 in the 2025 dataset to 4 in the 2026 dataset, representing 33.33% growth.
- Three customers purchased in both datasets, resulting in an observed customer retention rate of 100%.
- One customer, BuildRight Ghana, appeared in the 2026 dataset but not in the 2025 dataset.
- All three returning customers recorded increased revenue contributions in the 2026 dataset.

This suggests that the observed revenue growth was supported by both an additional customer in the dataset and increased spending among returning customers.

## 5. Business Recommendations

Based on the findings, the following recommendations are proposed:

### 5.1 Review Product Investment Priorities
Management should consider expanding opportunities for Rust Preventive due to its strong gross profit contribution and highest gross profit margin. However, further assessment of customer demand, supply capacity, and operating costs should inform any expansion decision.

### 5.2 Investigate Asset Protection System Growth
Management should investigate the factors contributing to the increase in Asset Protection System revenue, including customer demand, pricing, product availability, and sales activities. Understanding these drivers could help identify opportunities to sustain its growth.

### 5.3 Strengthen Customer Relationships
The increased spending among returning customers suggests an opportunity to strengthen existing customer relationships through regular engagement, tailored offers, and proactive account management.

### 5.4 Review Lower-Margin Products
Management should investigate the cost structure and pricing strategy of Protective Sealant, which recorded the lowest gross profit margin, to identify opportunities to improve profitability.

## 6. Limitations

The following limitations should be considered when interpreting the results:

1. **Simulated Data:** The datasets used in this project are simulated and do not represent actual business transactions.
2. **Limited Observation Period:** The 2025 dataset covers January to June, while the 2026 dataset covers January to May. Therefore, the comparison represents the available periods rather than complete financial years.
3. **Customer Acquisition:** Customers appearing for the first time in the 2026 dataset cannot automatically be classified as newly acquired customers without access to historical customer records.
4. **Profitability Scope:** Gross profit calculations consider product unit costs but exclude other operating expenses, such as salaries, transportation, marketing, and administrative costs. Therefore, gross profit should not be interpreted as net profit.
5. **Limited Dataset Size:** The analysis uses a relatively small dataset, so the findings may not represent the performance patterns of a larger industrial business.

Despite these limitations, the project demonstrates how Python-based data analysis can be used to organise sales information, evaluate product performance, and generate insights to support business decision-making.