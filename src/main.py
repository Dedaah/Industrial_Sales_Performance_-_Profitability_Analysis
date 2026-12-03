# %% 1. Import Libraries
from turtle import width

import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt

# 2. Import raw datasets

# %% 2.1 Code for importing sales_2025 and sales_2026
sales_2025 = pd.read_csv(r"C:\Users\i-nee\OneDrive\Documents\GitHub Projects\Industrial_Sales_Performance_&_Profitability_Analysis\data\raw\sales_2025.csv")
sales_2026 = pd.read_csv(r"C:\Users\i-nee\OneDrive\Documents\GitHub Projects\Industrial_Sales_Performance_&_Profitability_Analysis\data\raw\sales_2026.csv")

# %%  2.2 Code for importing customers,products and branches datasets 
customers = pd.read_csv(r"C:\Users\i-nee\OneDrive\Documents\GitHub Projects\Industrial_Sales_Performance_&_Profitability_Analysis\data\raw\customers.csv")
products = pd.read_csv(r"C:\Users\i-nee\OneDrive\Documents\GitHub Projects\Industrial_Sales_Performance_&_Profitability_Analysis\data\raw\products.csv")
branches = pd.read_csv(r"C:\Users\i-nee\OneDrive\Documents\GitHub Projects\Industrial_Sales_Performance_&_Profitability_Analysis\data\raw\branches.csv")

# 3. Data Cleaning and Validation 

# %% 3.1 Data Insepction
print(sales_2025.head())
print(sales_2025.shape)

print(sales_2026.head(5))
sales_2026.info()
print(sales_2026.shape)

print(customers.head(5))
customers.info()
print(customers.shape)

print(products.head(5))
products.info()
print(products.shape)

print(branches.head(5))
branches.info()
print(branches.shape)

# %%3.2 Change datatype of Date column from string to Date 
sales_2025["Date"] = pd.to_datetime(sales_2025["Date"])
print(sales_2025.info())

sales_2026["Date"]=pd.to_datetime(sales_2026["Date"])
print(sales_2026)
print(sales_2026["Date"].dtype)

# %% 3.3 Check for duplicates
print(sales_2025[sales_2025.duplicated()])
print(sales_2026[sales_2026.duplicated()])

# 3.4 Count duplicated records 
print((sales_2025.duplicated()).sum())
print(sales_2026.duplicated().sum())

# %% 3.5 Check for any missing values 
print(sales_2025.isnull().sum())
print(sales_2026.isnull().sum())

# %% 3.6 Check for statistical summaries 
print(sales_2025.describe())
print(sales_2026.describe())

# %% 3.7 Check whether any transactions have a Quantity less than or equal to zero
print(sales_2025[sales_2025["Quantity"]<=0])
print(sales_2026[(sales_2026["Quantity"]<=0)])

# %% 3.8 Check whether any transaction has a selling price less than or equal to zero
print(sales_2025[sales_2025["Unit_Price"]<=0])
print(sales_2026[sales_2026["Unit_Price"]<=0])

# %% 3.9 Check whether every transaction has a unique Transaction_ID
print(sales_2025[sales_2025.duplicated(subset="Transaction_ID",keep=False)])
print(sales_2026[sales_2026.duplicated(subset="Transaction_ID",keep=False)])

# %% 3.91 Validate the date ranges 
print(sales_2025[
    (sales_2025["Date"] < "2025-01-01") |
    (sales_2025["Date"] > "2025-12-31")
])

print(sales_2026[(
    sales_2026["Date"]<'2026-01-01') |
    (sales_2026["Date"]>'2026-12-31')
    ])

# %% 4. Save Cleaned Datasets 
sales_2025.to_csv(r"C:\Users\i-nee\OneDrive\Documents\GitHub Projects\Industrial_Sales_Performance_&_Profitability_Analysis\data\processed\cleanded_sales_2025.csv",index=False)
sales_2026.to_csv(r"C:\Users\i-nee\OneDrive\Documents\GitHub Projects\Industrial_Sales_Performance_&_Profitability_Analysis\data\processed\cleaned_sales_2026.csv",index=False)

# 5. Data Integration 

# %% 5.1 Concatenate annual sales dataset
all_sales = pd.concat([sales_2025,sales_2026],ignore_index=True,axis=0)

# %% 5.2 Check the shape of the combined datasets 
print(all_sales.shape)

# 5.3 Inspect the datasets by checking the first and last five row 
print(all_sales.head(5))
print(all_sales.tail(5))

# %%5.4 Verify the year distribution 
# A. all_sales["Date"].dt.year extracts the year from a datetime column.
# B. all_sales["Year"].value_counts() counts the transactions belonging to each year.
all_sales["Year"] = all_sales["Date"].dt.year
print(all_sales["Year"].value_counts())
print(all_sales.shape)

# %% 5.5 Check unique IDs in sales data
all_sales["Customer_ID"].nunique()
all_sales["Branch_ID"].nunique()
all_sales["Product_ID"].nunique()

print(customers["Customer_ID"].unique())
print(products["Product_ID"].unique())
print(branches["Branch_ID"].unique())

# 5.6 Merge sales with product information
sales_with_products = pd.merge(
    all_sales,
    products,
    on="Product_ID"
    )

print(sales_with_products.head())
print(sales_with_products.shape)

# %% 5.7 Merge sales with customer information
sales_with_customers = pd.merge(
    sales_with_products,
    customers,
    on="Customer_ID"
    )

print(sales_with_customers.head())
print(sales_with_customers.shape)

# %% 5.8 Merge sales with branch information
final_sales = pd.merge(
    sales_with_customers,
    branches,
    on="Branch_ID"
    )

print(final_sales.head())
print(final_sales.shape)
print(final_sales[final_sales.duplicated(subset="Transaction_ID", keep=False)])


# 6. Exploratory Data Analysis (EDA)

# %% 6.1 Calculate Revenue, Cost and Profit
final_sales["Revenue"] = final_sales["Unit_Price"] * final_sales["Quantity"]
final_sales["Total_Cost"] = final_sales["Unit_Cost"] * final_sales["Quantity"]
final_sales["Gross_Profit"] = final_sales["Revenue"] - final_sales["Total_Cost"]
print(final_sales.head(5))

# %% 6.2 Calculate Gross Profit Margin
final_sales["Gross_Profit_Margin"] = (
    final_sales["Gross_Profit"]/final_sales["Revenue"]
    ) * 100
print(final_sales[["Product_Name","Revenue","Gross_Profit","Gross_Profit_Margin"]].head(4))

# %% 6.2 Product Performance Analysis
# Business Question: Which products contribute most to total revenue and gross profit,
# and which products have the strongest gross profit margins?
product_analysis = final_sales.groupby("Product_ID",as_index=False).agg(
    Product_Name = ("Product_Name","first"),
    Total_Revenue = ("Revenue",sum),
    Total_Cost = ("Total_Cost",sum),
    Total_Gross_Profit = ("Gross_Profit",sum)
)

product_analysis["Gross_Profit_Margin"] = (
    product_analysis["Total_Gross_Profit"]/
    product_analysis["Total_Revenue"]
) * 100

print(product_analysis)

# %% 6.3 How does each product's revenue and gross profit compare between 2025 and 2026?
yearly_product_analysis = final_sales.groupby(["Year","Product_ID"],as_index=False).agg(
    Product_Name = ("Product_Name","first"),
    Total_Revenue = ("Revenue",sum),
    Total_Gross_Profit = ("Gross_Profit",sum)
)

print(yearly_product_analysis)

# %% 6.4 Did Asset Protection System's revenue growth in 2026 come from acquiring more customers, retaining existing customers, or increasing sales to existing customers?

# A. Filter for Asset Protection System (P005)
final_sales_asset_protection_system = final_sales[final_sales["Product_ID"]=='P005']

# B. Create a grouped DataFrame called asset_protection_customer_analysis and calculate the Total Revenue and Transaction Count
asset_protection_customer_analysis = final_sales_asset_protection_system.groupby(["Year","Customer_ID","Customer_Name"],as_index=False).agg(
    Total_Revenue = ("Revenue",sum),
    Transaction_Count = ("Transaction_ID","count")
)
print(asset_protection_customer_analysis)

# %% 6.5 Calculate the customer retention rate 

# A.Calculate the unique customers for 2025 and 2026 respectively
asset_protection_2025 = final_sales_asset_protection_system[
    final_sales_asset_protection_system["Year"]== 2025
]

asset_protection_2026 = final_sales_asset_protection_system[
    final_sales_asset_protection_system["Year"]== 2026
]

customers_2025_ids = asset_protection_2025["Customer_ID"].unique()
customers_2026_ids = asset_protection_2026["Customer_ID"].unique()


# B. Calculate the returning customers and count it 
# To find the customer IDs that appear in both the 2025 and 2026 datasets Pandas has a method called .isin() that checks whether values in one Series exist in another
returning_customers = customers_2025_ids[
    pd.Series(customers_2025_ids).isin(customers_2026_ids)
]

print(returning_customers)
print(len(returning_customers))

# C.Calculate the retention rate 
customer_retention_rate = (len(returning_customers)/len(customers_2025_ids))*100
print(customer_retention_rate)

# %% 6.6 Identify: 
# A. New Customers: Bought in 2026, but not in 2025
new_customers = customers_2026_ids[
    ~pd.Series(customers_2026_ids).isin(customers_2025_ids)
    ]
print(new_customers)

# B. Customers who did not return in 2026: Bought in 2025, but not in 2026.
non_returning_customers = customers_2025_ids[
    ~pd.Series(customers_2025_ids).isin(customers_2026_ids)
    ]
print(non_returning_customers)

# %% 6.7 Calculate the customer growth rate 
customer_growth = ((len(customers_2026_ids)-len(customers_2025_ids))/len(customers_2025_ids))*100
print(customer_growth)

# 7. Visualization

# %% 7.1 Revenue by Product
plt.figure(figsize=(12,6))
bar = plt.bar(product_analysis["Product_Name"],
              product_analysis["Total_Revenue"],
                color="skyblue",
                width=0.6,
                edgecolor="black"
                )
plt.bar_label(bar, labels=product_analysis["Total_Revenue"].round(2), padding=3)
plt.title("Total Revenue by Product (2025–2026)")
plt.xlabel("Product")
plt.ylabel("Revenue (GHS)")
plt.xticks(rotation=45)
plt.grid(axis="y")
plt.savefig(r"C:\Users\i-nee\OneDrive\Documents\GitHub Projects\Industrial_Sales_Performance_&_Profitability_Analysis\visualisations\revenue_by_product.png",
            dpi=300,
            bbox_inches="tight"
            )
plt.show()

# %% 7.2 Gross Profit by Product
plt.figure(figsize=(12,6))
bar = plt.bar(product_analysis["Product_Name"],
              product_analysis["Total_Gross_Profit"],
                color="skyblue",
                width=0.6,
                edgecolor="black"
                )
plt.bar_label(bar, labels=product_analysis["Total_Gross_Profit"].round(2), padding=3)
plt.title("Total Gross Profit by Product (2025–2026)")
plt.xlabel("Product")
plt.ylabel("Gross Profit (GHS)")
plt.xticks(rotation=45)
plt.grid(axis="y")
plt.savefig(r"C:\Users\i-nee\OneDrive\Documents\GitHub Projects\Industrial_Sales_Performance_&_Profitability_Analysis\visualisations\gross_profit_by_product.png",
            dpi=300,
            bbox_inches="tight"
            )
plt.show()

# %% 7.3 Gross Profit Margin by Product and Year 
yearly_product_analysis["Gross_Profit_Margin"] = (
    yearly_product_analysis["Total_Gross_Profit"]/yearly_product_analysis["Total_Revenue"]
) * 100

product_names = yearly_product_analysis["Product_Name"].unique()

x = np.arange(len(yearly_product_analysis["Product_Name"].unique()))
width = 0.25

year_2025 = yearly_product_analysis[yearly_product_analysis["Year"]==2025]
year_2026 = yearly_product_analysis[yearly_product_analysis["Year"]==2026]

year_2025_positions = x - width/2
year_2026_positions = x + width/2 

plt.figure(figsize=(12,6))
year_2025_bar = plt.bar(year_2025_positions,year_2025["Gross_Profit_Margin"],color="skyblue",width=width,label="2025")
year_2026_bar = plt.bar(year_2026_positions,year_2026["Gross_Profit_Margin"],color="orange",width=width,label="2026")
plt.bar_label(year_2025_bar,labels=year_2025["Gross_Profit_Margin"].round(2),padding=3,fmt="{:,.0f}%")
plt.bar_label(year_2026_bar,labels=year_2026["Gross_Profit_Margin"].round(2),padding=3,fmt="{:,.0f}%")
plt.title("Gross Profit Margin by Product and Year")
plt.xlabel("Product")
plt.xticks(x,product_names,rotation=45)
plt.ylabel("Gross Profit Margin (%)")
plt.legend()
plt.grid()
plt.tight_layout()
plt.savefig(r"C:\Users\i-nee\OneDrive\Documents\GitHub Projects\Industrial_Sales_Performance_&_Profitability_Analysis\visualisations\gross_profit_margin_by_product.png",
            dpi=300,
            bbox_inches="tight"
            )
plt.show()


# %% 7.4 Asset Protection System customer revenue by year

customer_names = asset_protection_customer_analysis["Customer_Name"].unique()

customer_revenue_2025 = asset_protection_customer_analysis[asset_protection_customer_analysis["Year"]==2025]
customer_revenue_2026 = asset_protection_customer_analysis[asset_protection_customer_analysis["Year"]==2026]    

customer_revenue_comparison = pd.merge(customer_revenue_2025,
                                       customer_revenue_2026,
                                       on=["Customer_ID","Customer_Name"],
                                       how="outer",
                                       suffixes=("_2025","_2026")
                                       ).fillna(0)

plt.figure(figsize=(12,6))
plt.plot(customer_revenue_comparison["Customer_Name"],
         customer_revenue_comparison["Total_Revenue_2025"],
         color="blue",
         marker='o',
         linestyle = '-',
         label="2025 Revenue")
plt.plot(customer_revenue_comparison["Customer_Name"],
         customer_revenue_comparison["Total_Revenue_2026"],
         color="orange",
         marker='^',
         linestyle='--',
         label="2026 Revenue"
         )
plt.title("Asset Protection System Customer Revenue: 2025 vs 2026")
plt.xlabel("Customer Name")
plt.ylabel("Revenue (GHS)")
plt.xticks(customer_names,rotation=45)
plt.legend()
plt.grid()
plt.tight_layout()
plt.savefig(r"C:\Users\i-nee\OneDrive\Documents\GitHub Projects\Industrial_Sales_Performance_&_Profitability_Analysis\visualisations\asset_protection_customer_revenue.png",
            dpi=300,
            bbox_inches="tight"
            )
plt.show()
plt.show()

