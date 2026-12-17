import pandas as pd

# Loading the Walmart datasets

train = pd.read_csv("dataset/train.csv")
stores = pd.read_csv("dataset/stores.csv")
features = pd.read_csv("dataset/features.csv")
test = pd.read_csv("dataset/test.csv")

# Displaying dataset dimensions

print("TRAIN DATASET:", train.shape)
print("STORES DATASET:", stores.shape)
print("FEATURES DATASET:", features.shape)
print("TEST DATASET:", test.shape)

# Displaying column names

print("\nTRAIN COLUMNS:")
print(train.columns.tolist())

print("\nSTORES COLUMNS:")
print(stores.columns.tolist())

print("\nFEATURES COLUMNS:")
print(features.columns.tolist())

print("\nTEST COLUMNS:")
print(test.columns.tolist())

# Checking missing values

print("\nMISSING VALUES IN TRAIN DATASET:")
print(train.isnull().sum())

print("\nMISSING VALUES IN STORES DATASET:")
print(stores.isnull().sum())

print("\nMISSING VALUES IN FEATURES DATASET:")
print(features.isnull().sum())

print("\nMISSING VALUES IN TEST DATASET:")
print(test.isnull().sum())

# Checking duplicate records

print("\nDUPLICATES IN TRAIN:", train.duplicated().sum())

print("DUPLICATES IN STORES:", stores.duplicated().sum())

print("DUPLICATES IN FEATURES:", features.duplicated().sum())

print("DUPLICATES IN TEST:", test.duplicated().sum())

# Checking data types

print("\nTRAIN DATA TYPES:")
print(train.dtypes)

print("\nSTORES DATA TYPES:")
print(stores.dtypes)

print("\nFEATURES DATA TYPES:")
print(features.dtypes)

print("\nTEST DATA TYPES:")
print(test.dtypes)

# Converting Date columns into DateTime format

train["Date"] = pd.to_datetime(train["Date"])

features["Date"] = pd.to_datetime(features["Date"])

test["Date"] = pd.to_datetime(test["Date"])


# Verifying the conversion

print("\nUPDATED TRAIN DATE TYPE:")
print(train["Date"].dtype)

print("\nUPDATED FEATURES DATE TYPE:")
print(features["Date"].dtype)

print("\nUPDATED TEST DATE TYPE:")
print(test["Date"].dtype)

# Finding the date range

print("\nSALES DATE RANGE")

print("First Sales Date:", train["Date"].min())

print("Last Sales Date:", train["Date"].max())

# BASIC BUSINESS KPI CALCULATIONS

total_sales = train["Weekly_Sales"].sum()

average_sales = train["Weekly_Sales"].mean()

total_stores = stores["Store"].nunique()

total_departments = train["Dept"].nunique()

total_records = len(train)


# Displaying KPI results

print("\n========== WALMART BUSINESS KPIs ==========")

print("Total Sales: $", round(total_sales, 2))

print("Average Weekly Sales per Record: $", round(average_sales, 2))

print("Total Stores:", total_stores)

print("Total Departments:", total_departments)

print("Total Sales Records:", total_records)

# STORE-WISE SALES ANALYSIS

store_sales = train.groupby("Store")["Weekly_Sales"].sum()

# Sorting stores by total sales

top_stores = store_sales.sort_values(ascending=False).head(10)

print("\n========== TOP 10 WALMART STORES ==========")

print(top_stores)

# Finding the lowest performing stores

bottom_stores = store_sales.sort_values().head(10)

print("\n========== BOTTOM 10 WALMART STORES ==========")

print(bottom_stores)

# DEPARTMENT-WISE SALES ANALYSIS

department_sales = train.groupby("Dept")["Weekly_Sales"].sum()

# Finding the top 10 departments

top_departments = department_sales.sort_values(ascending=False).head(10)

print("\n========== TOP 10 DEPARTMENTS ==========")

print(top_departments)

# Finding the bottom 10 departments

bottom_departments = department_sales.sort_values().head(10)

print("\n========== BOTTOM 10 DEPARTMENTS ==========")

print(bottom_departments)

# NEGATIVE SALES ANALYSIS

negative_sales = train[train["Weekly_Sales"] < 0]

print("\n========== NEGATIVE SALES ANALYSIS ==========")

print("Total negative sales records:", len(negative_sales))

print("Total negative sales amount:",
      negative_sales["Weekly_Sales"].sum())

print("\nNegative sales by department:")

print(
    negative_sales.groupby("Dept")["Weekly_Sales"]
    .agg(["count", "sum"])
    .sort_values("sum")
)

# STORE TYPE-WISE SALES ANALYSIS

# Combining sales data with store information

store_analysis = train.merge(stores, on="Store", how="left")

# Calculating total sales by store type

type_sales = store_analysis.groupby("Type")["Weekly_Sales"].sum()

print("\n========== SALES BY STORE TYPE ==========")

print(type_sales)

# Calculating average sales by store type

type_average = store_analysis.groupby("Type")["Weekly_Sales"].mean()

print("\n========== AVERAGE SALES BY STORE TYPE ==========")

print(type_average)

# STORE SIZE AND SALES ANALYSIS

# Calculate total sales for each store

store_size_analysis = store_analysis.groupby(
    ["Store", "Size"]
)["Weekly_Sales"].sum().reset_index()

# Calculate relationship between store size and sales

correlation = store_size_analysis["Size"].corr(
    store_size_analysis["Weekly_Sales"]
)

print("\n========== STORE SIZE AND SALES ==========")

print("Correlation between store size and total sales:", correlation)

# Display the top 10 largest stores

largest_stores = store_size_analysis.sort_values(
    by="Size", ascending=False
).head(10)

print("\n========== TOP 10 LARGEST STORES ==========")

print(largest_stores)

# WEEKLY SALES TREND ANALYSIS

# Group sales by date

weekly_trend = train.groupby("Date")["Weekly_Sales"].sum()

print("\n========== WEEKLY SALES TREND ==========")

print("Total weeks:", len(weekly_trend))

print("\nFirst 5 weeks:")

print(weekly_trend.head())

print("\nLast 5 weeks:")

print(weekly_trend.tail())

print("\nHighest sales week:")

print(weekly_trend.idxmax(), weekly_trend.max())

print("\nLowest sales week:")

print(weekly_trend.idxmin(), weekly_trend.min())

# HOLIDAY VS NON-HOLIDAY SALES ANALYSIS

holiday_analysis = train.groupby("IsHoliday")["Weekly_Sales"].agg(
    ["sum", "mean", "count"]
)

print("\n========== HOLIDAY VS NON-HOLIDAY SALES ==========")

print(holiday_analysis)

# Calculate percentage difference in average sales

holiday_avg = train[train["IsHoliday"] == True]["Weekly_Sales"].mean()

non_holiday_avg = train[train["IsHoliday"] == False]["Weekly_Sales"].mean()

percentage_difference = (
    (holiday_avg - non_holiday_avg) / non_holiday_avg
) * 100

print("\nHoliday average sales:", holiday_avg)

print("Non-holiday average sales:", non_holiday_avg)

print("Percentage difference:", percentage_difference, "%")

# MONTH-WISE SALES ANALYSIS

# Extract month number

train["Month"] = train["Date"].dt.month

# Calculate total sales by month

monthly_sales = train.groupby("Month")["Weekly_Sales"].sum()

# Convert month numbers into month names

monthly_sales.index = monthly_sales.index.map(
    lambda x: pd.Timestamp(month=x, day=1, year=2020).strftime("%B")
)

print("\n========== MONTH-WISE SALES ==========")

print(monthly_sales)

# YEAR-WISE SALES ANALYSIS

# Extract year from Date
train["Year"] = train["Date"].dt.year

# Calculate total sales for each year
yearly_sales = train.groupby("Year")["Weekly_Sales"].sum()

print("\n========== YEAR-WISE SALES ==========")
print(yearly_sales)

# STORE TYPE DISTRIBUTION

store_type_count = stores.groupby("Type")["Store"].nunique()

print("\n========== STORE TYPE DISTRIBUTION ==========")
print(store_type_count)

# AVERAGE TOTAL SALES PER STORE TYPE

# Calculate total sales for each individual store
individual_store_sales = store_analysis.groupby(
    ["Store", "Type"]
)["Weekly_Sales"].sum().reset_index()

# Calculate average store sales within each type
average_sales_by_type = individual_store_sales.groupby(
    "Type"
)["Weekly_Sales"].mean()

print("\n========== AVERAGE SALES PER STORE TYPE ==========")
print(average_sales_by_type)

# STORE SIZE VS TOTAL SALES

# Calculate total sales for each store
store_size_analysis = store_analysis.groupby(
    ["Store", "Size"]
)["Weekly_Sales"].sum().reset_index()

# Calculate correlation between store size and sales
correlation = store_size_analysis["Size"].corr(
    store_size_analysis["Weekly_Sales"]
)

print("\n========== STORE SIZE AND SALES CORRELATION ==========")
print("Correlation:", correlation)

# TOP 10 LARGEST STORES

top_10_largest = store_size_analysis.sort_values(
    by="Size", ascending=False
).head(10)

print("\n========== TOP 10 LARGEST STORES ==========")
print(top_10_largest)

# TOP 10 HIGHEST-SELLING DEPARTMENTS

department_sales = train.groupby("Dept")["Weekly_Sales"].sum()

top_10_departments = department_sales.sort_values(
    ascending=False
).head(10)

print("\n========== TOP 10 DEPARTMENTS ==========")
print(top_10_departments)

# BOTTOM 10 LOWEST-SELLING DEPARTMENTS

bottom_10_departments = department_sales.sort_values(
    ascending=True
).head(10)

print("\n========== BOTTOM 10 DEPARTMENTS ==========")
print(bottom_10_departments)

# NEGATIVE SALES ANALYSIS

# Filter records with negative sales
negative_sales = train[train["Weekly_Sales"] < 0]

# Count negative sales records
negative_count = len(negative_sales)

# Calculate total negative sales
total_negative_sales = negative_sales["Weekly_Sales"].sum()

# Department-wise negative sales
negative_by_department = negative_sales.groupby(
    "Dept"
)["Weekly_Sales"].sum().sort_values()

print("\n========== NEGATIVE SALES ANALYSIS ==========")
print("Number of Negative Sales Records:", negative_count)
print("Total Negative Sales:", total_negative_sales)

print("\nDepartment-wise Negative Sales:")
print(negative_by_department.head(10))

# HOLIDAY VS NON-HOLIDAY SALES ANALYSIS

holiday_analysis = train.groupby("IsHoliday")["Weekly_Sales"].agg(
    ["sum", "mean", "count"]
)

print("\n========== HOLIDAY VS NON-HOLIDAY SALES ==========")
print(holiday_analysis)

# Calculate average sales difference
holiday_avg = train[train["IsHoliday"] == True]["Weekly_Sales"].mean()

non_holiday_avg = train[train["IsHoliday"] == False]["Weekly_Sales"].mean()

percentage_difference = (
    (holiday_avg - non_holiday_avg) / non_holiday_avg
) * 100

print("\nHoliday Average Sales:", holiday_avg)
print("Non-Holiday Average Sales:", non_holiday_avg)
print("Percentage Difference:", percentage_difference, "%")

# WEEKLY SALES TREND ANALYSIS

# Calculate total sales for each week
weekly_trend = train.groupby("Date")["Weekly_Sales"].sum()

# Identify highest and lowest sales weeks
highest_sales_week = weekly_trend.idxmax()
lowest_sales_week = weekly_trend.idxmin()

print("\n========== WEEKLY SALES TREND ==========")

print("Total Number of Weeks:", len(weekly_trend))

print("\nHighest Sales Week:")
print(highest_sales_week, ":", weekly_trend.max())

print("\nLowest Sales Week:")
print(lowest_sales_week, ":", weekly_trend.min())

# INVESTIGATING MISSING MARKDOWN VALUES

print("\n========== MISSING MARKDOWN ANALYSIS ==========")

markdown_columns = [
    "MarkDown1",
    "MarkDown2",
    "MarkDown3",
    "MarkDown4",
    "MarkDown5"
]

for column in markdown_columns:
    print("\n", column)
    print("Missing Values:", features[column].isnull().sum())
    print("First Available Date:", features.loc[features[column].notnull(), "Date"].min())

    # INVESTIGATING CPI AND UNEMPLOYMENT MISSING VALUES

print("\n========== CPI AND UNEMPLOYMENT ANALYSIS ==========")

columns_to_check = ["CPI", "Unemployment"]

for column in columns_to_check:

    print("\nColumn:", column)

    print("Missing Values:", features[column].isnull().sum())

    print(
        "First Available Date:",
        features.loc[features[column].notnull(), "Date"].min()
    )

    print(
        "Last Available Date:",
        features.loc[features[column].notnull(), "Date"].max()
    )

    # CHECKING CPI AND UNEMPLOYMENT MISSING VALUE PATTERNS

print("\n========== MISSING VALUE PATTERN CHECK ==========")

print(
    "Rows where both CPI and Unemployment are missing:",
    features[features["CPI"].isnull() & features["Unemployment"].isnull()].shape[0]
)

print(
    "Rows where only CPI is missing:",
    features[features["CPI"].isnull() & features["Unemployment"].notnull()].shape[0]
)

print(
    "Rows where only Unemployment is missing:",
    features[features["CPI"].notnull() & features["Unemployment"].isnull()].shape[0]
)

print(
    "Rows where neither is missing:",
    features[features["CPI"].notnull() & features["Unemployment"].notnull()].shape[0]
)

# CHECKING DUPLICATE KEYS

print("\n========== DUPLICATE KEY ANALYSIS ==========")

print(
    "Duplicate Store-Department-Date records in train:",
    train.duplicated(subset=["Store", "Dept", "Date"]).sum()
)

print(
    "Duplicate Store records in stores:",
    stores.duplicated(subset=["Store"]).sum()
)

print(
    "Duplicate Store-Date records in features:",
    features.duplicated(subset=["Store", "Date"]).sum()
)

# MERGING THE THREE DATASETS

print("\n========== DATASET MERGING ==========")

# Remove duplicate IsHoliday column from features
features_for_merge = features.drop(columns=["IsHoliday"])

# Merge train with features
merged_data = train.merge(
    features_for_merge,
    on=["Store", "Date"],
    how="left",
    validate="many_to_one"
)

# Merge the result with stores
merged_data = merged_data.merge(
    stores,
    on="Store",
    how="left",
    validate="many_to_one"
)

# Display results
print("Original Train Shape:", train.shape)

print("Merged Dataset Shape:", merged_data.shape)

print("\nMerged Dataset Columns:")
print(merged_data.columns.tolist())

print("\nMissing Values After Merging:")
print(merged_data.isnull().sum())

# FINAL MERGE VALIDATION

print("\n========== FINAL MERGE VALIDATION ==========")

# Compare original and merged row counts
print("Original Train Records:", len(train))
print("Merged Dataset Records:", len(merged_data))

# Compare total sales
original_total_sales = train["Weekly_Sales"].sum()
merged_total_sales = merged_data["Weekly_Sales"].sum()

print("\nOriginal Total Sales:", original_total_sales)
print("Merged Total Sales:", merged_total_sales)

# Check whether total sales remained unchanged
print(
    "\nSales Amount Preserved:",
    original_total_sales == merged_total_sales
)

# Check missing values in important merged columns
print(
    "\nMissing Store Type Values:",
    merged_data["Type"].isnull().sum()
)

print(
    "Missing Store Size Values:",
    merged_data["Size"].isnull().sum()
)

# DASHBOARD FILTER PREPARATION

print("\n========== DASHBOARD FILTER INFORMATION ==========")

print("Available Stores:", merged_data["Store"].nunique())

print("Available Departments:", merged_data["Dept"].nunique())

print("Available Store Types:", merged_data["Type"].unique())

print("Available Years:", sorted(merged_data["Year"].unique()))

print("Available Months:", sorted(merged_data["Month"].unique()))

print("Holiday Categories:", merged_data["IsHoliday"].unique())

print("Available Date Range:")
print(merged_data["Date"].min(), "to", merged_data["Date"].max())