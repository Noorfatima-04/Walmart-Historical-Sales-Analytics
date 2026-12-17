# 🛒 Walmart Historical Sales Analytics Dashboard

An interactive data analytics dashboard built using Python, Streamlit, Pandas, NumPy and Plotly to explore historical Walmart sales performance across stores, departments and time periods.

🚀 **Live Dashboard:** [View Live Dashboard](https://walmart-historical-sales-analytics-9hogke9n2d6xb9cblikkwf.streamlit.app/)

## 📌 Project Overview

This project focuses on analysing historical Walmart sales data to identify sales trends, compare store performance, understand department-level contributions and explore the relationship between store characteristics and sales.

The dashboard provides interactive filters and visualisations that allow users to explore the data dynamically.

**Dataset Period:** February 2010 – October 2012

## 🖥️ Dashboard Preview

### Dashboard Overview

![Dashboard Overview](screenshots/dashboard-overview.png)

### Sales Analysis

![Sales Analysis](screenshots/sales-analysis.png)

### Business Insights

![Business Insights](screenshots/business-insights.png)
## 🎯 Project Objectives

- Analyse historical sales trends.
- Identify the highest-performing stores and departments.
- Compare sales performance across store types.
- Examine holiday and non-holiday sales patterns.
- Explore the relationship between store size and sales.
- Present business insights through an interactive dashboard.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data analysis and application development |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Plotly | Interactive data visualisations |
| Streamlit | Dashboard development |
| Git & GitHub | Version control and project hosting |

## 📊 Dashboard Features

### Interactive Filters
- Date range selection
- Store selection
- Store type selection
- Department selection
- Holiday status selection

### Key Performance Indicators
- Total Sales
- Average Sales per Record
- Total Stores
- Total Departments
- Total Weeks

### Data Visualisations
1. Weekly Sales Trend
2. Top 10 Stores by Sales
3. Top 10 Departments by Sales
4. Sales Performance by Store Type
5. Holiday vs Non-Holiday Sales
6. Month-wise Sales Analysis
7. Year-wise Sales Analysis
8. Store Size vs Sales Analysis

### Business Insights
The dashboard dynamically identifies:
- Best-performing store
- Best-performing department
- Best-performing store type
- Holiday sales comparison

## 📂 Project Structure

```text
Walmart-Sales-Analytics/
│
├── app.py
├── requirements.txt
├── background.png
│
├── .streamlit/
│   └── config.toml
│
└── dataset/
    ├── train.csv
    ├── stores.csv
    └── features.csv
```

## 📈 Key Analytical Findings

- Total historical sales in the dataset were approximately **$6.737 billion**.
- Store 20 recorded the highest cumulative sales.
- Department 92 recorded the highest cumulative sales.
- Store Type A contributed the largest share of total sales.
- Average sales per record during holiday periods were approximately 7.13% higher than during non-holiday periods.
- Store size showed a strong positive correlation with total sales.

*These findings are based on the full historical dataset and are descriptive, not evidence of causation.*

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Noorfatima-04/Walmart-Historical-Sales-Analytics.git
```

### 2. Navigate to the Project Directory

```bash
cd Walmart-Historical-Sales-Analytics
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Dashboard

```bash
streamlit run app.py
```

The dashboard will open in your browser.

## 📁 Dataset Source

Walmart Recruiting – Store Sales Forecasting Kaggle Competition.

The dataset contains historical weekly sales records along with store information and additional features.

## 👩‍💻 Developer

**Noor Fatima**

B.Sc. Data Science

GitHub: Noorfatima-04

## 📌 Project Purpose

Developed as a data analytics project to apply data cleaning, exploratory data analysis, data visualisation, business analysis and interactive dashboard development.
