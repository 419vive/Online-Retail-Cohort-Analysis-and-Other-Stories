# How to Read Data Info Like a Pro - Step by Step Guide

## 🕵️ **How Your Mentor Analyzed the Dataset**

Your mentor used specific Python commands to examine the data and make their observations. Let's see exactly how they did it!

---

## 📊 **Step 1: How to Look at Data Info**


```python
df.info()
```

### **What This Shows You:**
```
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 1067371 entries, 0 to 1067370
Data columns (total 8 columns):
 #   Column       Non-Null Count  Dtype  
---  ------       --------------  -----  
 0   Invoice      1067371 non-null  object 
 1   StockCode    1067371 non-null  object 
 2   Description  1062989 non-null  object 
 3   Quantity     1067371 non-null  int64  
 4   InvoiceDate  1067371 non-null  object 
 5   Price        1067371 non-null  float64
 6   Customer ID  824364 non-null   float64
 7   Country      1067371 non-null  object 
```

### **How to Read This Table:**

**Column 1: Index**
- `#` - Just the column number (0, 1, 2, etc.)

**Column 2: Column Names**
- `Invoice`, `StockCode`, `Description`, etc.

**Column 3: Non-Null Count** ⚠️ **This is where I found missing data!**
- `1067371 non-null` = All rows have data
- `1062989 non-null` = Missing some data
- `824364 non-null` = Missing A LOT of data

**Column 4: Data Type (Dtype)** ⚠️ **This is where your I found type issues!**
- `object` = Text/string data
- `int64` = Whole numbers
- `float64` = Decimal numbers

---

## 🔍 **How i Made Each Observation**

### **Observation 1: Date Column Issue**
**What i saw:**
```
5   InvoiceDate  1067371 non-null  object 
```

**How they knew there was a problem:**
- `Dtype: object` = Python sees dates as text
- **MY logic:** "If it's a date column but shows 'object', I need to convert it"

### **Observation 2: Missing Data Problem**
**What i saw:**
```
2   Description  1062989 non-null  object 
6   Customer ID  824364 non-null   float64
```

**How they calculated missing data:**
- Total rows: 1,067,371
- Description missing: 1,067,371 - 1,062,989 = 4,382 rows
- Customer ID missing: 1,067,371 - 824,364 = 243,007 rows ⚠️

**My logic:** "Customer ID missing 243K rows = BIG problem for customer analysis!"

### **Observation 3: Wrong Data Type**
**What i saw:**
```
6   Customer ID  824364 non-null   float64
```

**How they knew it was wrong:**
- `Dtype: float64` = Customer IDs have decimals (like 12345.0)
- **MY logic:** "Customer IDs should be whole numbers, not decimals"

### **Observation 4: Missing Important Column**
**What I saw:**
```
3   Quantity     1067371 non-null  int64  
5   Price        1067371 non-null  float64
```

**How they knew something was missing:**
- They have Quantity and Price separately
- **MY logic:** "I need Quantity × Price = Total Value for easier analysis"

### **Observation 5: Data Organization**
**What I saw:**
- Data loaded in random order
- **MY logic:** "For time analysis, I need everything sorted by date"

---

## 🎯 **Your Turn: Practice Reading Data Info**

### **Try This in Your Python Code:**
```python
# Load your data
df = pd.read_csv('online_retail_II.csv')

# Look at the info (this is what your mentor did!)
print("=== DATA INFO ===")
df.info()

# Look at the first few rows
print("\n=== FIRST 5 ROWS ===")
print(df.head())

# Check for missing data
print("\n=== MISSING DATA COUNT ===")
print(df.isnull().sum())
```

### **What to Look For:**
1. **Non-Null Counts** - Are they all the same number?
2. **Data Types** - Are they what you expect?
3. **Missing Values** - How many are missing in each column?

---

## 🧠 MY Analysis Process**

1. **Load data** → `df = pd.read_csv('file.csv')`
2. **Check structure** → `df.info()` ← **This is the key step!**
3. **Look for problems:**
   - Missing data (different non-null counts)
   - Wrong data types (object instead of datetime, float instead of int)
   - Missing calculated columns (need Quantity × Price)
4. **Plan fixes** for each problem found

---

*Now you know exactly how to examine any dataset like a data scientist!*
