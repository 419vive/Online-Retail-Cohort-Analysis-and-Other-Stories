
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

# Will add main function at the very end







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

# We can see that the most expensive product in the dataset has a weird description 'Manual' and is priced at £38970.0. It is interesting that the quantity is -1; looks like someone returned an item priced that high or did not pay for it yet.

# Finding the least expensive product needs one extra step, because we have 61 unique descriptions of products priced at £0.0. Now, what if we disregard zero-priced products in order to get more meaningful insights?



# ========================================
# FINDING THE LEAST EXPENSIVE PRODUCTS (EXCLUDING FREE ITEMS)
# ========================================
# This code finds the cheapest products, but ignores completely free items
# Why? Because free items don't tell us much about our pricing strategy

retail_non_zero_price = retail.loc[retail['Price'] != 0]
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# What this does step by step:
# 1. retail['Price'] != 0 = Creates True/False for each row
#    - True = This product costs more than $0.00
#    - False = This product is completely free ($0.00)
# 2. retail.loc[...] = Selects only rows where price is NOT zero
# 3. retail_non_zero_price = Stores the filtered dataset
# 
# Why exclude free items? Because 61 different products are free, 
# and that doesn't help us understand our actual pricing strategy

least_expensive_not_null = retail_non_zero_price.loc[retail_non_zero_price['Price'] == retail_non_zero_price['Price'].min()]
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# What this does step by step:
# 1. retail_non_zero_price['Price'].min() = Finds the lowest price in our filtered data
#    (excluding the $0.00 items we just removed)
# 2. retail_non_zero_price['Price'] == retail_non_zero_price['Price'].min() = Creates True/False
#    - True = This row has the minimum price (but not zero)
#    - False = This row has a higher price
# 3. retail_non_zero_price.loc[...] = Selects only the minimum price rows
# 4. least_expensive_not_null = Stores the result
#
# Example: If the lowest non-zero price is $0.01, this finds all $0.01 products

least_expensive_not_null = least_expensive_not_null.groupby(['Description', 'Price'], as_index=False)['Quantity'].agg('sum')
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# What this does step by step:
# 1. .groupby(['Description', 'Price']) = Groups by product name AND price
#    - All "Pencil" products with price $0.01 go in one group
#    - All "Paper" products with price $0.01 go in another group
# 2. as_index=False = Keeps Description and Price as regular columns
# 3. ['Quantity'] = We only want to work with the Quantity column
# 4. .agg('sum') = Adds up all quantities for each group
#    - If "Pencil" appears 3 times with quantity 5 each, total = 15
#
# Why group? Because the same product might be sold multiple times

print("\n=== Least Expensive Products (excluding free items) ===")
print(least_expensive_not_null)
print("\nShape:", least_expensive_not_null.shape)
print("Columns:", list(least_expensive_not_null.columns))
print("\nFull result:")
print(least_expensive_not_null.to_string())
# ^^^^^^^^^^^^^^^^^^^^
# This displays the result - shows each unique product with its total quantity sold
# You'll see: Description, Price, Quantity (total)
# This gives us meaningful insights about our cheapest PAID products

# Add this at the end to make sure the code runs



# So, the cheapest product is 'PADS TO MATCH ALL CUSHIONS'. It is priced at £0.001 only (so basically you get 100 of such pads for 1 penny!

# Also, bank charges also are priced at £0.001.





# Customers Analysis: Total Purchase Amount¶
# Next, I'm interested in finding out, which 10 customers have spent most in the online shop for the two years, and thus are the most valuable clients. Also, I'll define the 10 customers spending least.


# ========================================
# ANALYZING CUSTOMER PURCHASE BEHAVIOR
# ========================================
# This code groups customers by their total spending and finds the biggest and smallest spenders

retail_customers = retail.groupby(['Customer ID', 'Country'], as_index=False)['Total'].agg('sum')
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# What this does step by step:
# 1. .groupby(['Customer ID', 'Country']) = Groups rows by customer AND their country
#    - Customer 12345 from UK gets one group
#    - Customer 67890 from France gets another group
#    - Same customer from different countries = separate groups
# 2. as_index=False = Keeps Customer ID and Country as regular columns (not as index)
# 3. ['Total'] = We only want to work with the Total spending column
# 4. .agg('sum') = Adds up all spending for each customer
#    - If Customer 12345 made 5 purchases of $10 each, total = $50
#
# Result: Each row shows one customer's total spending across all their purchases

retail_customers_asc = retail_customers.sort_values('Total').head(10)
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# What this does step by step:
# 1. retail_customers.sort_values('Total') = Arranges customers by spending (lowest first)
#    - ascending=True (default) = lowest spending customers first
# 2. .head(10) = Takes only the first 10 rows (the 10 lowest spenders)
# 3. retail_customers_asc = Stores the result
#
# Why? To find our customers who spend the least money
# Example: Customers who only spent $1, $2, $3, etc.

retail_customers_desc = retail_customers.sort_values('Total', ascending=False).head(10)
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# What this does step by step:
# 1. retail_customers.sort_values('Total', ascending=False) = Arranges by spending (highest first)
#    - ascending=False = highest spending customers first
# 2. .head(10) = Takes only the first 10 rows (the 10 highest spenders)
# 3. retail_customers_desc = Stores the result
#
# Why? To find our biggest customers (VIPs)
# Example: Customers who spent $10,000, $8,000, $5,000, etc.

# MVP Style: Print results to see in terminal
print("\n=== 10 Lowest Spenders ===")
print(retail_customers_asc.to_string())

print("\n=== 10 Highest Spenders (VIPs) ===")
print(retail_customers_desc.to_string())


fig = go.Figure(data=[
    go.Bar(name='Customers With Max Total Purchase Amount', 
           x=retail_customers_desc['Customer ID'].astype(str), 
           y=retail_customers_desc['Total'],
           marker_opacity=1,
           hovertext=retail_customers_desc['Country'],
           marker={'color': retail_customers_desc['Total'],
                   'colorscale': 'Rainbow'})
    ])

fig.update_traces(texttemplate='£%{y:.3s}', textposition='inside')

fig.update_layout(title='Customers With Max Total Purchase Amount',
                  title_x=0.45,
                  xaxis_title="Customer ID",
                  yaxis_title="Total Amount, £",
                  plot_bgcolor='white')
fig.show()

# ========================================
# CUSTOMERS WITH MINIMUM TOTAL PURCHASE AMOUNT
# ========================================
# Creating a chart for the customers who spent the least

fig_min = go.Figure(data=[
    go.Bar(name='Customers With Min Total Purchase Amount', 
           x=retail_customers_asc['Customer ID'].astype(str), 
           y=retail_customers_asc['Total'],
           marker_opacity=1,
           hovertext=retail_customers_asc['Country'],
           marker={'color': retail_customers_asc['Total'],
                   'colorscale': 'Rainbow'}
          )
    ])
fig_min.update_xaxes(side="top")

fig_min.update_traces(texttemplate='£%{y:.3s}', textposition='inside')

fig_min.update_layout(title='Customers With Min Total Purchase Amount',
                  title_x=0.45,
                  title_y=0.97,
                  xaxis_title="Customer ID",
                  yaxis_title="Total Amount Returned, £",
                  plot_bgcolor='white')
fig_min.show()

# Save the chart as HTML
fig_min.write_html("min_spenders_chart.html")
print("\n✅ Chart saved as 'min_spenders_chart.html'")
print("📊 Opening the chart in your browser...")

# What have we learned from the charts?

# Customer with ID 18102 has spent most money in our online store during two years. He comes from United Kingdom, and has paid in total £598k. Another customer from Netherlands comes close to that number - he has spent £523k. In general the top 10 consists of customers from UK, EIRE, Netherlands and Australia - all countries with mature economies.

# On the chart showing customers who spent the least, we can see only negative numbers. From our dataset alone, it seems that those are returns. The largest total negative sum is £25k, and the customer with this returned amount comes from UK as well. It is curious that in general customers who have largest negative values here come from the same countries as customers who have paid most.

# Countries Analysis: Total Purchase Amount¶
# Here, I will find 10 countries, total sum of orders from which was the largest, and also 10 countries, where total purchases were minimal.


# The above code is performing the following tasks in Python:
# 🏪 COUNTRY-WISE SALES ANALYSIS
# Group data by country and sum up total sales for each country
retail_countries_purchase = retail.groupby(['Country'], as_index=False)['Total'].agg('sum')
# 📊 SORTING & TOP/BOTTOM ANALYSIS
# Get the 10 countries with LOWEST sales (ascending order)
retail_countries_purchase_asc = retail_countries_purchase.sort_values('Total').head(10)
# Get the 10 countries with HIGHEST sales (descending order) 
retail_countries_purchase_desc = retail_countries_purchase.sort_values('Total', ascending=False).head(10)



fig = go.Figure(data=[
    go.Bar(name='Countries With Max Total Purchase Amount', 
           x=retail_countries_purchase_desc['Country'].astype(str), 
           y=retail_countries_purchase_desc['Total'],
           marker_opacity=1,
           marker={'color': retail_countries_purchase_desc['Total'],
                   'colorscale': 'Rainbow'})
    ])

fig.update_traces(texttemplate='£%{y:.3s}', textposition='outside')

fig.update_layout(title='Countries With Max Total Purchase Sum',
                  title_x=0.45,
                  xaxis_title="Countries",
                  yaxis_title="Total Amount, £",
                  plot_bgcolor='white')

# Save chart
fig.write_html("top_countries_sales_chart.html")

# Show chart
fig.show()

# Print data
print("\nTop 10 countries by sales:")
print(retail_countries_purchase_desc)

print("\nBottom 10 countries by sales:")
print(retail_countries_purchase_asc)

print("\n✅ Done! Chart saved as top_countries_sales_chart.html")

# Create chart for countries with minimum sales
fig = go.Figure(data=[
    go.Bar(name='Countries With Min Total Purchase Amount', 
           x=retail_countries_purchase_asc['Country'].astype(str), 
           y=retail_countries_purchase_asc['Total'],
           marker_opacity=1,
           marker={'color': retail_countries_purchase_desc['Total'],
                   'colorscale': 'Rainbow'}
          )
    ])

fig.update_traces(texttemplate='£%{y:.3s}', textposition='inside')

fig.update_layout(title='Countries With Min Total Purchase Amount',
                  title_x=0.45,
                  title_y=0.97,
                  xaxis_title="Countries",
                  yaxis_title="Total Amount, £",
                  plot_bgcolor='white')

# Save the chart
fig.write_html("min_countries_sales_chart.html")

# Show the chart
fig.show()

# Print the data
print("\nBottom 10 countries by sales:")
print(retail_countries_purchase_asc)

print("\n✅ Done! Min countries chart saved as min_countries_sales_chart.html")


# If we look at the 10 countries, where maximal purchase totals originate from, it is very clear that United Kingdom is a leader with purchase amount of £13.8M. The closest amount to that is £579k - that much was purchased by EIRE customers. It is 23 times less! One other interesting insight is that all countries in the top ten are located in Europe.

# The country with the smallest purchase value is Saudi Arabia. Customers from Saudi Arabia have spent only £131 in the online shop in two years! While generally countries with smaller purchased amounts are situated outside of Europe, there is an interesting exception: Czech Republic. If I had more data, I would love to dig deeper into the reasons of this fact!

# Countries Analysis: Unique Customers Number
# Next, I'm interested in which 10 countries number of unique customers is largest, and in which it is small.


retail_countries_customers = retail.groupby(['Country'], as_index=False)['Customer ID'].agg({'Customer ID': 'nunique'})
retail_countries_customers.rename(columns={'Customer ID': 'Customer Count'}, inplace=True)
retail_countries_customers_asc = retail_countries_customers.sort_values('Customer Count').head(10)
retail_countries_customers_desc = retail_countries_customers.sort_values('Customer Count', ascending=False).head(10)

fig = go.Figure(data=[
    go.Bar(name='Countries with Largest Number of Unique Customers', 
           x=retail_countries_customers_desc['Country'].astype(str), 
           y=retail_countries_customers_desc['Customer Count'],
           marker_opacity=1,
           marker={'color': retail_countries_customers_desc['Customer Count'],
                   'colorscale': 'Rainbow'})
    ])

fig.update_traces(texttemplate='%{y:.3s}', textposition='outside')

fig.update_layout(title='Countries with Largest Number of Unique Customers',
                  title_x=0.45,
                  xaxis_title="Countries",
                  yaxis_title="Number of Unique Customers",
                  plot_bgcolor='white')

# Save chart
fig.write_html("unique_customers_chart.html")

# Show chart
fig.show()

# Print data
print("\nTop 10 countries by unique customers:")
print(retail_countries_customers_desc)

print("\nBottom 10 countries by unique customers:")
print(retail_countries_customers_asc)

print("\n✅ Done! Unique customers chart saved as unique_customers_chart.html")

# Create chart for countries with smallest number of unique customers
fig = go.Figure(data=[
    go.Bar(name='Countries with Smallest Number of Unique Customers', 
           x=retail_countries_customers_asc['Country'].astype(str), 
           y=retail_countries_customers_asc['Customer Count'],
           marker_opacity=1,
           marker={'color': retail_countries_customers_desc['Customer Count'],
                   'colorscale': 'Rainbow'}
          )
    ])

fig.update_traces(texttemplate='%{y:.3s}', textposition='outside')

fig.update_layout(title='Countries with Smallest Number of Unique Customers',
                  title_x=0.45,
                  title_y=0.97,
                  xaxis_title="Countries",
                  yaxis_title="Number of Unique Customers",
                  plot_bgcolor='white')

# Save chart
fig.write_html("min_unique_customers_chart.html")

# Show chart
fig.show()

# Print data
print("\nBottom 10 countries by unique customers:")
print(retail_countries_customers_asc)

print("\n✅ Done! Min unique customers chart saved as min_unique_customers_chart.html")


fig = go.Figure(data=[
    go.Bar(name='Countries with Smallest Number of Unique Customers', 
           x=retail_countries_customers_asc['Country'].astype(str), 
           y=retail_countries_customers_asc['Customer Count'],
           marker_opacity=1,
           marker={'color': retail_countries_customers_desc['Customer Count'],
                   'colorscale': 'Rainbow'}
          )
    ])

fig.update_traces(texttemplate='%{y:.3s}', textposition='outside')

fig.update_layout(title='Countries with Smallest Number of Unique Customers',
                  title_x=0.45,
                  title_y=0.97,
                  xaxis_title="Countries",
                  yaxis_title="Number of Unique Customers",
                  plot_bgcolor='white')

# Save chart
fig.write_html("min_unique_customers_chart.html")

# Show chart
fig.show()

# Print data
print("\nBottom 10 countries by unique customers:")
print(retail_countries_customers_asc)

print("\n✅ Done! Min unique customers chart saved as min_unique_customers_chart.html")


# In UK, 5.41k of unique customers have made purchases in two years, while Germany and France follow up with only 107 customers and 95 customers correspondingly. The difference between top position and the followers is indeed huge. Note that we have spotted the same while analysing purchases for each country.
# Also there are many countries with a single unique customer, such as Thailand, Nigeria, Iceland, Saudi Arabia etc. Here, Czech Republic is again an outlier in the list of Asian, South American and African countries, but now we see that also Lithuania and Iceland have only one customer. While Iceland has a relatively small population, it would be interesting to investigate and compare the reasons for Czech Republic and Lithuania.



# Products Analysis: Quantity
# Next, I will find 10 bestselling products and 10 products which have top number of returns.

# I will remove products with description 'Discount' and 'CRUK Commission' to concentrate on the representative data.

retail_products = retail.groupby(['Description'], as_index=False)['Quantity'].agg('sum')
retail_products = retail_products.loc[~retail_products['Description'].isin(['CRUK Commission', 'Discount'])]
retail_products_asc = retail_products.sort_values('Quantity').head(10)
retail_products_asc['Quantity'] = retail_products_asc['Quantity'] * (-1)
retail_products_desc = retail_products.sort_values('Quantity', ascending=False).head(10)
fig = go.Figure(data=[
    go.Bar(name='10 Bestselling Products', 
           x=retail_products_desc['Description'].astype(str), 
           y=retail_products_desc['Quantity'],
           marker_opacity=1,
           marker={'color': retail_products_desc['Quantity'],
                   'colorscale': 'Rainbow'})
    ])

fig.update_traces(texttemplate='%{y:.3s}', textposition='outside')
fig.update_layout(barmode='group', showlegend=False)

fig.update_layout(title='10 Bestselling Products',
                  title_x=0.45,
                  xaxis_title="Products",
                  yaxis_title="Total Quantity Sold",
                  plot_bgcolor='white')

# Save chart
fig.write_html("bestselling_products_chart.html")

# Show chart
fig.show()

# Print data
print("\nTop 10 bestselling products:")
print(retail_products_desc)

print("\n✅ Done! Bestselling products chart saved as bestselling_products_chart.html")



fig = go.Figure(data=[
    go.Bar(name='10 Products With Most Returns', 
           x=retail_products_asc['Description'].astype(str), 
           y=retail_products_asc['Quantity'],
           marker_opacity=1,
           marker={'color': retail_products_desc['Quantity'],
                   'colorscale': 'Rainbow'}
          )
    ])

fig.update_traces(texttemplate='%{y:.3s}', textposition='outside')
fig.update_layout(barmode='group', showlegend=False)

fig.update_layout(title='10 Products With Most Returns',
                  title_x=0.45,
                  title_y=0.97,
                  xaxis_title="Products",
                  yaxis_title="Total Quantity Returned",
                  plot_bgcolor='white')

# Save chart
fig.write_html("most_returns_chart.html")

# Show chart
fig.show()

# Print data
print("\nTop 10 products with most returns:")
print(retail_products_asc)

print("\n✅ Done! Most returns chart saved as most_returns_chart.html")



# We can see that World War II Gliders are clear bestsellers (the store has sold 107k of them in two years). However quite utilitary things also sell pretty well: mostly in the top ten different holders and cake cases prevail. Also a purse and a jumbo bag can be found there.

# The product with most returns is White Cherry Lights (105 of them were returned in two years). It is intereting that many decor items and gifts have made it to this list: various candles, flasks, pots, magnets and lights are here.



# Cohort Analysis
# Cohort analysis is generally used to show behavious of users, or in our case, customers, over time. It is an incredibly useful instrument to find some insights about customer experiences, and to understand how to improve that.

# I will use cohort analysis to investigate retention rate and average amount of products sold, and choose to use quarters of the year to define my cohorts. I will start by slightly transforming my data.

# Our dataset covers a timeframe of two years (2010-2011) and additionally December 2009. As December 2009 does not give us a full picture about the quarter, I will remove it.

# In order to make calculations easily, each quarter is mapped to an ID.

# I also define my cohort quarter, and calculate cohort index as a difference (number of quarters) between each quarter and the first quarter (having ID 0).

# 🗓️ DATA CLEANING - Remove 2009 data (incomplete year)
retail = retail[retail['InvoiceDate_DT'].dt.year != 2009]

# 📅 CREATE QUARTER COLUMN - Convert dates to quarters (Q1/2010, Q2/2010, etc.)
retail['InvoiceQuarter'] = ('Q' + retail['InvoiceDate_DT'].dt.quarter.astype(str) + 
                            '/' + retail['InvoiceDate_DT'].dt.year.astype(str))

# 🔢 CREATE QUARTER MAPPING - Assign numbers to quarters (Q1/2010=0, Q2/2010=1, etc.)
quarters_map = dict(zip(retail['InvoiceQuarter'].unique(), 
                        range(len(retail['InvoiceQuarter'].unique()))))

# 🆔 ADD QUARTER ID - Convert quarter names to numbers for easier calculations
retail['InvoiceQuarterID'] = retail['InvoiceQuarter'].map(quarters_map)

# 👥 FIND FIRST PURCHASE QUARTER - When each customer first bought something
retail['CohortQuarterID'] = retail.groupby('Customer ID')['InvoiceQuarterID'].transform('min')

# 📊 CONVERT BACK TO QUARTER NAMES - Show first purchase quarter as readable text
retail['CohortQuarter'] = retail['CohortQuarterID'].map(dict(zip(quarters_map.values(), quarters_map.keys())))

# 📈 CALCULATE COHORT INDEX - How many quarters after first purchase (0=first purchase, 1=second quarter, etc.)
retail['CohortIndex'] = retail['InvoiceQuarterID'] - retail['CohortQuarterID']

# ✅ PRINT COMPLETION MESSAGE
print("\n✅ Done! Cohort analysis data prepared successfully")
print(f"Total quarters analyzed: {len(quarters_map)}")
print(f"Sample quarters: {list(quarters_map.keys())[:5]}")



# Retention Cohort Analysis
# First, I will perform retention analysis and investigate the number of active users. For that, I will group the data, build a pivot table and calculate retention rate in %. Finally, I will plot the triangle chart with Plotly heatmap.

cohort_retention = retail.groupby(['CohortQuarterID', 'CohortIndex'])['Customer ID'].apply(pd.Series.nunique).reset_index()
cohort_retention.rename(columns={'Customer ID': 'Customer Count'}, inplace=True)
cohort_retention_count = cohort_retention.pivot_table(index='CohortQuarterID', 
                                                      columns='CohortIndex', 
                                                      values='Customer Count')
cohort_retention_count['CohortQuarter'] = cohort_retention_count.index.map(dict(zip(quarters_map.values(), 
                                                                                    quarters_map.keys())))
cohort_retention_count = cohort_retention_count.set_index('CohortQuarter')
cohort_size = cohort_retention_count.iloc[:, 0]
retention = cohort_retention_count.divide(cohort_size, axis = 0)
retention = (retention*100).round(2)
retention = retention.iloc[::-1]
fig = go.Figure(data=go.Heatmap(
                    z=retention,
                    y=retention.index,
                    colorscale='Greens',
                    text=retention,
                    texttemplate = "%{text}%",
                    colorbar_title='Retention Rate, %',
                    xgap=3,
                    ygap=3))

fig.update_xaxes(side="top")

fig.update_layout(title="Cohort Analysis: Retention Rate",
                  xaxis_title="Cohorts",
                  yaxis_title="Quarters",
                  
                  title_x=0.5,
                  title_y=0.99,
                  plot_bgcolor='white')

# Save chart
fig.write_html("cohort_retention_heatmap.html")

# Show chart
fig.show()

# Print data summary
print("\n📊 Cohort Retention Analysis Results:")
print(f"Total cohorts analyzed: {len(retention)}")
print(f"Retention rate range: {retention.values.min():.1f}% to {retention.values.max():.1f}%")
print(f"Average retention rate: {retention.values.mean():.1f}%")

print("\n✅ Done! Cohort retention heatmap saved as cohort_retention_heatmap.html")

#cohort analysis

# “Big picture: after a few quarters, our users settle into a sticky core around ~45% retention. See the Q1’10 row—after an early pop (61.74% at period 1; 57.4%–61.52% through period 3), it plateaus around 45–46% from period 4 onward (45.77% / 45.71% / 45.98% / 45.66%). That’s our baseline ‘true fans.’

# Onboarding got bumpy: late 2010 took a hit—Q4’10 cohort keeps only 21.3% after the first period (lowest on the chart). But by Q3’11, first-period retention jumps to 52.99% (best). So something we did in 2011 worked; something in late 2010 hurt.

# There’s also a mid-life bump around period 4: several cohorts tick up or hold better there—Q4’10 hits 35.74%, Q3’10 32.75%. Looks like a renewal, feature drop, or campaign pulling folks back.

# Seasonality/product effect: that lighter patch across late-2010 diagonals (e.g., Q2’10 at period 3 24.17%, Q3’10 at period 2 26.58%) hints the market or our changes then made retention softer across the board.”

# Quick actions

# ✅ Double-down on whatever drove Q3’11’s strong onboarding (52.99%).

# 🛠️ Post-mortem the late-2010 dip (Q4’10 period-1 21.3%): funnel steps, pricing, bugs.

# 📈 Try to pull the ~45% plateau earlier (nudge/education in the first two periods).

# 🔁 If period-4 bumps come from renewals, test moving that moment up a period.



# Average Quantity Cohort Analysis¶
# One more dimension I am interested is how many products are sold on average, and how this changes with time.

# Here, I will use the same method, but group my data using mean() function.

cohort_quantity = retail.groupby(['CohortQuarterID', 'CohortIndex'])['Quantity'].mean().reset_index()
cohort_quantity.rename(columns={'Quantity': 'Average Quantity'}, inplace=True)
average_quantity  = cohort_quantity.pivot_table(index = 'CohortQuarterID',
                                                columns = 'CohortIndex',
                                                values = 'Average Quantity').round(1)
average_quantity['CohortQuarter'] = average_quantity.index.map(dict(zip(quarters_map.values(), 
                                                                        quarters_map.keys())))
average_quantity = average_quantity.set_index('CohortQuarter')
average_quantity = average_quantity.iloc[::-1]
fig = go.Figure(data=go.Heatmap(
                    z=average_quantity,
                    y=average_quantity.index,
                    colorscale='Blues',
                    text=average_quantity,
                    texttemplate = "%{text}",
                    colorbar_title='Average Quantity',
                    xgap=3,
                    ygap=3))

fig.update_xaxes(side="top")

fig.update_layout(title="Cohort Analysis: Average Quantity",
                  xaxis_title="Cohorts",
                  yaxis_title="Quarters",
                  
                  title_x=0.5,
                  title_y=0.99,
                  plot_bgcolor='white')

# Save chart
fig.write_html("cohort_quantity_heatmap.html")

# Show chart
fig.show()

# Print data summary
print("\n📊 Cohort Quantity Analysis Results:")
print(f"Total cohorts analyzed: {len(average_quantity)}")
print(f"Average quantity range: {average_quantity.values.min():.1f} to {average_quantity.values.max():.1f}")
print(f"Overall average quantity: {average_quantity.values.mean():.1f}")

print("\n✅ Done! Cohort quantity heatmap saved as cohort_quantity_heatmap.html")

#  Cohort quantity heatmap

# 🧊 Folks who joined in late 2010 started small, around 8–10 items, and stayed low — fewer stayed, and those who did bought less.

# 💪 Early 2011 bounced back: brand-new customers started at 13.4 items in their first month.

# ⌛ Around months 3–5, orders swell to 14.8 → 14.2 → 15.4 — perfect window to nudge people to stock up.

# ✅ Do this: repeat what we did for new customers in early 2011, send that “stock-up” nudge a month earlier, and sales should rise even if the same number of people leave.


# Online Sales on Timeline¶
# Finally, I will build two more charts to show how the sales amount was changing with time. I will break down data by quarters and by months.

# Quarterly Sales

retail_quarters_by_sales = retail.groupby(['InvoiceQuarterID'], as_index=False)['Total'].agg('sum')
retail_quarters_by_sales['InvoiceQuarter'] = retail_quarters_by_sales['InvoiceQuarterID'].map(dict(zip(quarters_map.values(), 
                                                                                                               quarters_map.keys())))
fig = go.Figure(data=[
    go.Bar(name='Quarterly Sales', 
           x=retail_quarters_by_sales['InvoiceQuarter'],
           y=retail_quarters_by_sales['Total'],
           marker_opacity=1,
           text='Total',
           marker={'color': retail_quarters_by_sales['Total'],
                   'colorscale': 'Portland'}
          )
    ])

fig.update_traces(texttemplate='%{text}: £%{y:.3s}', textposition='outside')
fig.update_layout(barmode='group', showlegend=False)

fig.update_layout(title="Quarterly Sales",
                  title_x = 0.45,
                  xaxis_title="Quarters",
                  yaxis_title="Total Amount, £",
                  plot_bgcolor='white')

# Save chart
fig.write_html("quarterly_sales_chart.html")

# Show chart
fig.show()

# Print data summary
print("\n📊 Quarterly Sales Analysis Results:")
print(f"Total quarters analyzed: {len(retail_quarters_by_sales)}")
print(f"Sales range: £{retail_quarters_by_sales['Total'].min():,.0f} to £{retail_quarters_by_sales['Total'].max():,.0f}")
print(f"Average quarterly sales: £{retail_quarters_by_sales['Total'].mean():,.0f}")

print("\n✅ Done! Quarterly sales chart saved as quarterly_sales_chart.html")

# Quarterly Sales Breakdown

# The Big Picture
# Overall trend: Sales are growing, but it's not a straight line up - there are ups and downs
# Best quarter: Q4/2011 (probably holiday season boost)
# Worst quarter: Q1/2010 (slow start to the year)
# Key Patterns
# Seasonal spikes: Q4 consistently hits higher numbers (holiday shopping)
# Q1 struggles: First quarter of each year tends to be slower
# Growth trajectory: 2011 generally outperformed 2010 (good sign!)
# Business Implications
# Holiday season is your money maker - Q4 sales are your bread and butter
# Q1 needs attention - Maybe run some "new year" promotions to boost slow periods
# 2011 improvements worked - Whatever you changed that year, keep doing it
# Quick Wins
# Double down on Q4 strategies - Whatever drives holiday sales, do more of it
# Fix Q1 slump - Early year campaigns to get customers back
# Replicate 2011 success - Figure out what made 2011 better and scale it
# Bottom Line
# Your business is growing, but there's room to smooth out the seasonal bumps. Q4 is your golden goose - protect and optimize it! 🚀


# Monthly Sales

# Monthly Sales Analysis

retail_monthly = retail.copy()
retail_monthly['InvoiceMonth'] = retail_monthly['InvoiceDate_DT'].dt.to_period('M')
retail_monthly_by_sales = retail_monthly.groupby(['InvoiceMonth'], as_index=False)['Total'].agg('sum')
fig = go.Figure(data=[
    go.Bar(name='Monthly Sales', 
           x=retail_monthly_by_sales['InvoiceMonth'].astype(str),
           y=retail_monthly_by_sales['Total'],
           marker_opacity=1,
           marker={'color': retail_monthly_by_sales['Total'],
                   'colorscale': 'Portland'}
          )
    ])

fig.update_layout(barmode='group', showlegend=False)

fig.update_layout(title="Monthly Sales",
                  title_x = 0.45,
                  xaxis_title="Months",
                  yaxis_title="Total Amount, £",
                  plot_bgcolor='white')

# Save chart
fig.write_html("monthly_sales_chart.html")

# Show chart
fig.show()

# Print data summary
print("\n📊 Monthly Sales Analysis Results:")
print(f"Total months analyzed: {len(retail_monthly_by_sales)}")
print(f"Sales range: £{retail_monthly_by_sales['Total'].min():,.0f} to £{retail_monthly_by_sales['Total'].max():,.0f}")
print(f"Average monthly sales: £{retail_monthly_by_sales['Total'].mean():,.0f}")

print("\n✅ Done! Monthly sales chart saved as monthly_sales_chart.html")
