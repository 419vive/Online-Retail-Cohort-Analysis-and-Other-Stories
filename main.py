
# This notebook, based on Online Retail II UCI dataset, is all about sales analytics. Here, I will use Python and its libs to do the following:

# investigate the dataset and clean the data;
# find most and least expensive products;
# have a deeper look at sales numbers, using different dimensions - countries, products, customers;
# perform cohort analysis for retention rate and for average sales quantity;
# take a look at how sales amount was changing with time.

# Environment Setup

# As usual, I will start with necessary imports. Here I will need pandas, NumPy, datetime, Plotly Express and Plotly Graph Objects.



import numpy as np # linear algebra
import pandas as pd # data processing, CSV file I/O (e.g. pd.read_csv)
import datetime as dt # processing dates
import plotly.express as px # charts plotting
import plotly.graph_objects as go # more customized plotting



# Further on, I will import the dataset:

# The path '/kaggle/input/...' is specific to the Kaggle environment.
# You should use a local path to the dataset file.
retail = pd.read_csv('online_retail_II.csv') # Or provide the full path, e.g., 'data/online_retail_II.csv'

# Checking and Preparing the Data¶
# Now we are all set to have a first look at our data.

print(retail.head())


# The .info() method prints the summary directly to the console and returns None.
# Calling it without an extra print() is the standard practice and avoids
# printing "None" at the end of the output.
retail.info()

# First observations:

# 'InvoiceDate' column contains datetime information, while having type 'object' - therefore conversion will be required to perform datetime operations. I will use a separate column 'InvoiceDate_DT' for this;
# Most columns have 1067371 rows. Exceptions are columns 'Description' with 1062989 rows and 'Customer ID' with 824364 rows. Some data is missing there. I will hardly use 'Description' during my analysis, but 'Customer ID' is a must for my analysis, so I will drop the rows with missing customer IDs;
# 'Customer ID' column has type 'float64', while 'int64' would be absolutely sufficient - again, type conversion will be a good idea here in order to operate the data properly.
# While we have columns for product price and quantity, it will be very helpful to get also total value of each transaction - I will calculate it in a separate column.
# Finally, I will sort my data chronologically.


# ========================================
# STEP 1: FIX THE DATE COLUMN PROBLEM
# ========================================
# PROBLEM: InvoiceDate is stored as text (object) instead of real dates
# SOLUTION: Convert it to proper datetime format so we can do date math

retail['InvoiceDate_DT'] = pd.to_datetime(retail['InvoiceDate'])
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# What this does:
# - Creates a NEW column called 'InvoiceDate_DT' 
# - Converts the text dates in 'InvoiceDate' to real Python dates
# - Now we can do things like "how many days between orders?"
# - The '_DT' suffix means "DateTime" to keep it organized

# ========================================
# STEP 2: REMOVE ROWS WITH MISSING CUSTOMER IDs
# ========================================
# PROBLEM: 243,007 rows are missing Customer ID (we calculated this earlier)
# SOLUTION: Keep only rows that have a Customer ID (drop the missing ones)

retail = retail[retail['Customer ID'].notna()]
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# What this does:
# - .notna() = "is NOT missing" (opposite of .isna())
# - retail['Customer ID'].notna() = True for rows with Customer ID, False for missing
# - retail[...] = Keep only rows where the condition is True
# - retail = ... = Replace the old dataset with the cleaned one
# - Result: We lose 243,007 rows but keep 824,364 rows with Customer IDs

# ========================================
# STEP 3: FIX CUSTOMER ID DATA TYPE
# ========================================
# PROBLEM: Customer IDs are stored as decimals (float64) like 12345.0
# SOLUTION: Convert to whole numbers (int64) like 12345

retail['Customer ID'] = retail['Customer ID'].astype(np.int64)
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# What this does:
# - .astype(np.int64) = Convert to 64-bit integer (whole numbers)
# - Removes the unnecessary .0 decimal part
# - Saves memory and makes the data cleaner
# - Customer ID 12345.0 becomes 12345

# ========================================
# STEP 4: SORT DATA BY DATE (CHRONOLOGICAL ORDER)
# ========================================
# PROBLEM: Data is in random order, hard to see time trends
# SOLUTION: Sort everything by date from oldest to newest

retail = retail.sort_values('InvoiceDate_DT')
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# What this does:
# - .sort_values() = Arrange rows in order
# - 'InvoiceDate_DT' = Sort by our new date column
# - Default order = Oldest first (ascending)
# - Now we can easily see sales trends over time

# ========================================
# STEP 5: CREATE TOTAL TRANSACTION VALUE
# ========================================
# PROBLEM: We have Price and Quantity separately, but need Total Value
# SOLUTION: Calculate Price × Quantity for each transaction

retail['Total'] = retail['Quantity'] * retail['Price']
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# What this does:
# - Creates a NEW column called 'Total'
# - Multiplies each row's Quantity by its Price
# - Example: Quantity=3, Price=$10 → Total=$30
# - Now we can easily calculate total sales, revenue, etc.

# ========================================
# SUMMARY: WHAT WE JUST FIXED
# ========================================
# ✅ Date format: Text → Real dates (can do date math now)
# ✅ Missing data: Removed 243K rows without Customer IDs
# ✅ Data types: Customer IDs are now whole numbers
# ✅ Organization: Data is sorted by date (oldest to newest)
# ✅ Missing column: Added Total = Quantity × Price




# General Sales Analytics
# Most and Least Expensive Product
# As a first step, I am interested in the products having highest and lowest price.

# ========================================
# FINDING THE MOST EXPENSIVE PRODUCT
# ========================================
# This code finds the product(s) with the highest price in our dataset

print("\n=== Most Expensive Product ===")
most_expensive = retail.loc[retail['Price'] == retail['Price'].max()]
print("Shape:", most_expensive.shape)  # Shows how many rows
print("Columns:", list(most_expensive.columns))  # Shows all column names
print("\nFull result:")
print(most_expensive.to_string())  # Forces complete table display
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# What this does step by step:
# 1. retail['Price'].max() = Finds the highest price in the Price column
# 2. retail['Price'] == retail['Price'].max() = Creates True/False for each row
#    - True = This row has the maximum price
#    - False = This row has a lower price
# 3. retail.loc[...] = Selects only the rows where condition is True
# 4. most_expensive = Stores the result in a new variable


# ^^^^^^^^^^^^
# This displays the result - shows all columns for the most expensive product(s)
# If multiple products have the same highest price, it shows all of them

# Add this at the end to make sure the code runs
if __name__ == "__main__":
    print("Script completed successfully!")







# ========================================
# FINDING THE LEAST EXPENSIVE PRODUCTS
# ========================================
# This code finds the cheapest products and groups them by description

least_expensive = retail.loc[retail['Price'] == retail['Price'].min()]
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# What this does step by step:
# 1. retail['Price'].min() = Finds the lowest price in the Price column
# 2. retail['Price'] == retail['Price'].min() = Creates True/False for each row
#    - True = This row has the minimum price
#    - False = This row has a higher price
# 3. retail.loc[...] = Selects only the rows where condition is True
# 4. least_expensive = Stores the result in a new variable
# 
# Example: If minimum price is $0.01, this finds ALL products that cost $0.01

least_expensive = least_expensive.groupby(['Description', 'Price'], as_index=False)['Quantity'].agg('sum')
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# What this does step by step:
# 1. .groupby(['Description', 'Price']) = Groups rows by product name AND price
#    - All "Pencil" products with price $0.01 go in one group
#    - All "Paper" products with price $0.01 go in another group
# 2. as_index=False = Keeps Description and Price as regular columns (not as index)
# 3. ['Quantity'] = We only want to work with the Quantity column
# 4. .agg('sum') = Adds up all quantities for each group
#    - If "Pencil" appears 5 times with quantity 10 each, total = 50
#
# Why do this? Because the same product might appear multiple times in the data

print("\n=== Least Expensive Products ===")
print(least_expensive)
print("\nShape:", least_expensive.shape)
print("Columns:", list(least_expensive.columns))
print("\nFull result:")
print(least_expensive.to_string())
# ^^^^^^^^^^^^
# This displays the result - shows each unique product with its total quantity sold
# You'll see: Description, Price, Quantity (total)