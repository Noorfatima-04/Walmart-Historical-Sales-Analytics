# IMPORTING REQUIRED LIBRARIES

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import base64
from pathlib import Path

# PLOTLY CHART THEME
px.defaults.template = "plotly_white"

px.defaults.color_discrete_sequence = [
    "#9274C8",
    "#FF8F85",
    "#FFD6A5",
    "#C5A3E8",
    "#E8A6C7",
    "#83BFA5"
]

px.defaults.color_continuous_scale = [
    "#F4F0FA",
    "#C5A3E8",
    "#9274C8",
    "#725C91"
]

# LAVENDER POP CHART THEME

px.defaults.template = "plotly_white"

px.defaults.color_discrete_sequence = [
    "#9274C8",  # Lavender
    "#FF8F85",  # Coral
    "#FFD6A5",  # Peach
    "#C5A3E8",  # Light purple
    "#E8A6C7",  # Pink
    "#83BFA5"   # Soft green
]

# PAGE CONFIGURATION

st.set_page_config(
    page_title="Walmart Sales Analytics",
    page_icon="🛒",
    layout="wide"
)

# CUSTOM BACKGROUND DESIGN
# LAVENDER POP THEME


background_path = Path("background.png")

with open(background_path, "rb") as image_file:
    encoded_image = base64.b64encode(image_file.read()).decode()

background_css = f"""
<style>

/* MAIN BACKGROUND */
.stApp {{
    background-image: url("data:image/png;base64,{encoded_image}");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
    color: #393344;
}}

/* MAIN HEADINGS */
h1, h2, h3, h4, h5, h6 {{
    color: #55436F !important;
}}

/* MAIN TEXT */
.stApp p,
.stApp label {{
    color: #393344;
}}

/* TRANSPARENT LAVENDER SIDEBAR */

[data-testid="stSidebar"] {{
    background: rgba(244, 240, 250, 0.40) !important;
}}

[data-testid="stSidebar"] > div:first-child {{
    background: rgba(244, 240, 250, 0.40) !important;
}}

[data-testid="stSidebarContent"] {{
    background: transparent !important;
}}

[data-testid="stSidebar"] [data-testid="stSidebarUserContent"] {{
    background: transparent !important;
}}

/* SIDEBAR TEXT */
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] p {{
    color: #55436F !important;
}}


[data-baseweb="menu"] {{
    background-color: #FFFFFF !important;
}}

/* KPI LABELS */
[data-testid="stMetricLabel"] {{
    color: #725C91 !important;
}}

/* KPI VALUES */
[data-testid="stMetricValue"] {{
    color: #55436F !important;
}}

/* CAPTIONS */
[data-testid="stCaptionContainer"] {{
    color: #766B83 !important;
}}

/* HEADER */
[data-testid="stHeader"] {{
    background-color: rgba(255,255,255,0.15);
}}

/* DIVIDERS */
hr {{
    border-color: #D8C8EC !important;
}}

</style>
"""

st.markdown(background_css, unsafe_allow_html=True)

# DASHBOARD TITLE

st.title("🛒 Walmart Historical Sales Analytics Dashboard")

st.subheader("Sales Performance Analysis (2010–2012)")

st.write(
    "An interactive data analytics dashboard exploring historical "
    "Walmart sales performance across stores, departments, and time periods."
)

st.caption(
    "Dataset Source: Walmart Recruiting - Store Sales Forecasting (Kaggle)"
)

st.divider()

# LOADING AND PREPARING DATASETS

@st.cache_data
def load_data():

    # Load datasets
    train = pd.read_csv("dataset/train.csv")
    stores = pd.read_csv("dataset/stores.csv")
    features = pd.read_csv("dataset/features.csv")

    # Convert Date column into datetime format
    train["Date"] = pd.to_datetime(train["Date"])
    features["Date"] = pd.to_datetime(features["Date"])

    # Extract Month and Year
    train["Month"] = train["Date"].dt.month
    train["Year"] = train["Date"].dt.year

    # Remove duplicate IsHoliday column
    features_for_merge = features.drop(columns=["IsHoliday"])

    # Merge sales and features
    merged_data = train.merge(
        features_for_merge,
        on=["Store", "Date"],
        how="left",
        validate="many_to_one"
    )

    # Merge store information
    merged_data = merged_data.merge(
        stores,
        on="Store",
        how="left",
        validate="many_to_one"
    )

    return merged_data


# Load final dataset
merged_data = load_data()

# SIDEBAR FILTERS

st.sidebar.title("🔍 Sales Filters")

# Date Filter
st.sidebar.subheader("Select Date Range")

start_date, end_date = st.sidebar.date_input(
    "Choose dates",
    value=(
        merged_data["Date"].min().date(),
        merged_data["Date"].max().date()
    ),
    min_value=merged_data["Date"].min().date(),
    max_value=merged_data["Date"].max().date()
)

# Store Filter
selected_stores = st.sidebar.multiselect(
    "Select Stores",
    options=sorted(merged_data["Store"].unique()),
    default=sorted(merged_data["Store"].unique())
)

# Store Type Filter
selected_types = st.sidebar.multiselect(
    "Select Store Types",
    options=sorted(merged_data["Type"].unique()),
    default=sorted(merged_data["Type"].unique())
)

# Department Filter
selected_departments = st.sidebar.multiselect(
    "Select Departments",
    options=sorted(merged_data["Dept"].unique()),
    default=sorted(merged_data["Dept"].unique())
)

# Holiday Filter
selected_holiday = st.sidebar.selectbox(
    "Holiday Status",
    options=["All", "Holiday", "Non-Holiday"]
)

# Apply Filters
filtered_data = merged_data[
    (merged_data["Date"] >= pd.Timestamp(start_date)) &
    (merged_data["Date"] <= pd.Timestamp(end_date)) &
    (merged_data["Store"].isin(selected_stores)) &
    (merged_data["Type"].isin(selected_types)) &
    (merged_data["Dept"].isin(selected_departments))
]

if selected_holiday == "Holiday":
    filtered_data = filtered_data[filtered_data["IsHoliday"] == True]

elif selected_holiday == "Non-Holiday":
    filtered_data = filtered_data[filtered_data["IsHoliday"] == False]

# DATASET OVERVIEW

st.header("📊 Dataset Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="Total Sales Records",
        value=f"{len(merged_data):,}"
    )

with col2:
    st.metric(
        label="Total Columns",
        value=len(merged_data.columns)
    )

with col3:
    st.metric(
        label="Unique Stores",
        value=merged_data["Store"].nunique()
    )

st.write(
    "The dashboard is powered by historical Walmart sales data "
    "containing information about stores, departments, sales, "
    "promotions and economic factors."
)

with st.expander("View Dataset Preview"):

    st.dataframe(
        merged_data.head(10),
        use_container_width=True
    )

st.divider()

# KEY PERFORMANCE INDICATORS (KPIs)

st.header("📈 Key Performance Indicators")

# CALCULATE FILTERED KPIs

total_sales = filtered_data["Weekly_Sales"].sum()

average_sales = filtered_data["Weekly_Sales"].mean()

total_stores = filtered_data["Store"].nunique()

total_departments = filtered_data["Dept"].nunique()

total_weeks = filtered_data["Date"].nunique()

total_sales = total_sales if not filtered_data.empty else 0

average_sales = average_sales if not filtered_data.empty else 0


# ==========================================
# KPI CARDS
# ==========================================

st.markdown("""
<style>

.kpi-card {
    background: rgba(255, 255, 255, 0.90);
    border: 1px solid #E5D9F2;
    border-radius: 15px;
    padding: 20px 12px;
    text-align: center;
    box-shadow: 0 3px 10px rgba(114, 92, 145, 0.08);
    min-height: 125px;
}

.kpi-label {
    color: #725C91;
    font-size: 14px;
    font-weight: 600;
    margin-bottom: 12px;
}

.kpi-value {
    color: #55436F;
    font-size: 25px;
    font-weight: 700;
}

</style>
""", unsafe_allow_html=True)


col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">💰 Total Sales</div>
        <div class="kpi-value">${total_sales / 1_000_000_000:.2f}B</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">📊 Average Sales</div>
        <div class="kpi-value">${average_sales:,.2f}</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">🏪 Total Stores</div>
        <div class="kpi-value">{total_stores:,}</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">🏬 Departments</div>
        <div class="kpi-value">{total_departments:,}</div>
    </div>
    """, unsafe_allow_html=True)

with col5:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">📅 Total Weeks</div>
        <div class="kpi-value">{total_weeks:,}</div>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# WEEKLY SALES TREND ANALYSIS


st.header("📈 Weekly Sales Trend")

weekly_sales = (
    filtered_data.groupby("Date")["Weekly_Sales"]
    .sum()
    .reset_index()
)

weekly_sales = weekly_sales.sort_values("Date")

if not weekly_sales.empty:

    fig_weekly = px.line(
        weekly_sales,
        x="Date",
        y="Weekly_Sales",
        title="Weekly Sales Performance Over Time",
        labels={
            "Date": "Date",
            "Weekly_Sales": "Total Weekly Sales ($)"
        },
        markers=True
    )

    fig_weekly.update_traces(
        line=dict(color="#9274C8", width=3),
        marker=dict(
            color="#FF8F85",
            size=6,
            line=dict(width=1, color="#FFFFFF")
        ),
        fill="tozeroy",
        fillcolor="rgba(146,116,200,0.12)",
        hovertemplate=(
            "<b>%{x|%d %b %Y}</b><br>"
            "Weekly Sales: $%{y:,.2f}"
            "<extra></extra>"
        )
    )

    fig_weekly.update_layout(
        plot_bgcolor="rgba(255,255,255,0.85)",
        paper_bgcolor="rgba(255,255,255,0.85)",
        title_font=dict(size=20, color="#55436F"),
        font=dict(
            family="Arial",
            size=12,
            color="#393344"
        ),
        hovermode="x unified",
        xaxis=dict(
            title="Date",
            showgrid=False
        ),
        yaxis=dict(
            title="Total Weekly Sales ($)",
            gridcolor="#EAE2F2",
            zeroline=False
        ),
        margin=dict(l=30, r=30, t=65, b=30)
    )

    st.plotly_chart(
        fig_weekly,
        use_container_width=True,
        key="weekly_sales_chart"
    )

else:
    st.warning("No sales data available for the selected filters.")

st.divider()

# TOP 10 STORES BY SALES

st.header("🏆 Top 10 Stores by Sales")

store_sales = (
    filtered_data.groupby("Store")["Weekly_Sales"]
    .sum()
    .reset_index()
)

top_10_stores = store_sales.nlargest(10, "Weekly_Sales")

top_10_stores["Store"] = top_10_stores["Store"].astype(str)

if not top_10_stores.empty:

    fig_store = px.bar(
        top_10_stores.sort_values("Weekly_Sales"),
        x="Weekly_Sales",
        y="Store",
        orientation="h",
        title="Top 10 Stores by Total Sales",
        labels={
            "Store": "Store ID",
            "Weekly_Sales": "Total Sales ($)"
        },
        text_auto=".3s"
    )

    fig_store.update_traces(
        marker_color="#9274C8",
        marker_line_width=0,
        textposition="outside",
        hovertemplate=(
            "<b>Store %{y}</b><br>"
            "Total Sales: $%{x:,.2f}"
            "<extra></extra>"
        )
    )

    fig_store.update_layout(
        plot_bgcolor="rgba(255,255,255,0.85)",
        paper_bgcolor="rgba(255,255,255,0.85)",
        title_font=dict(size=20, color="#55436F"),
        font=dict(
            family="Arial",
            size=12,
            color="#393344"
        ),
        xaxis=dict(
            title="Total Sales ($)",
            gridcolor="#EAE2F2",
            zeroline=False
        ),
        yaxis=dict(
            title="Store ID",
            showgrid=False
        ),
        showlegend=False,
        margin=dict(l=30, r=65, t=65, b=30),
        bargap=0.25
    )

    st.plotly_chart(
        fig_store,
        use_container_width=True,
        key="top_stores_chart"
    )

else:
    st.warning("No store sales data available.")

st.divider()

# TOP 10 DEPARTMENTS BY SALES

st.header("🏬 Top 10 Departments by Sales")

department_sales = (
    filtered_data.groupby("Dept")["Weekly_Sales"]
    .sum()
    .reset_index()
)

top_10_departments = department_sales.nlargest(10, "Weekly_Sales")

if not top_10_departments.empty:

    top_10_departments["Dept"] = (
        top_10_departments["Dept"].astype(str)
    )

    fig_dept = px.bar(
        top_10_departments.sort_values("Weekly_Sales"),
        x="Weekly_Sales",
        y="Dept",
        orientation="h",
        title="Top 10 Departments by Total Sales",
        labels={
            "Dept": "Department ID",
            "Weekly_Sales": "Total Sales ($)"
        },
        text_auto=".3s"
    )

    fig_dept.update_traces(
        marker_color="#FF8F85",
        marker_line_width=0,
        textposition="outside",
        hovertemplate=(
            "<b>Department %{y}</b><br>"
            "Total Sales: $%{x:,.2f}"
            "<extra></extra>"
        )
    )

    fig_dept.update_layout(
        plot_bgcolor="rgba(255,255,255,0.85)",
        paper_bgcolor="rgba(255,255,255,0.85)",
        title_font=dict(size=20, color="#55436F"),
        font=dict(
            family="Arial",
            size=12,
            color="#393344"
        ),
        xaxis=dict(
            title="Total Sales ($)",
            gridcolor="#EAE2F2",
            zeroline=False
        ),
        yaxis=dict(
            title="Department ID",
            showgrid=False
        ),
        showlegend=False,
        margin=dict(l=30, r=65, t=65, b=30),
        bargap=0.25
    )

    st.plotly_chart(
        fig_dept,
        use_container_width=True,
        key="top_departments_chart"
    )

else:
    st.warning("No department sales data available.")

st.divider()

# ==========================================
# SALES PERFORMANCE BY STORE TYPE
# ==========================================

st.header("🏪 Sales Performance by Store Type")

type_sales = (
    filtered_data.groupby("Type")["Weekly_Sales"]
    .sum()
    .reset_index()
)

if not type_sales.empty:

    fig_type = px.bar(
        type_sales,
        x="Type",
        y="Weekly_Sales",
        title="Total Sales by Store Type",
        labels={
            "Type": "Store Type",
            "Weekly_Sales": "Total Sales ($)"
        },
        text_auto=".3s",
        color="Type",
        color_discrete_map={
            "A": "#9274C8",
            "B": "#FF8F85",
            "C": "#83BFA5"
        }
    )

    fig_type.update_traces(
        marker_line_width=0,
        textposition="outside",
        hovertemplate=(
            "<b>Store Type %{x}</b><br>"
            "Total Sales: $%{y:,.2f}"
            "<extra></extra>"
        )
    )

    fig_type.update_layout(
        plot_bgcolor="rgba(255,255,255,0.85)",
        paper_bgcolor="rgba(255,255,255,0.85)",
        title_font=dict(size=20, color="#55436F"),
        font=dict(
            family="Arial",
            size=12,
            color="#393344"
        ),
        xaxis=dict(
            title="Store Type",
            showgrid=False
        ),
        yaxis=dict(
            title="Total Sales ($)",
            gridcolor="#EAE2F2",
            zeroline=False
        ),
        showlegend=False,
        margin=dict(l=30, r=30, t=65, b=30),
        bargap=0.35
    )

    st.plotly_chart(
        fig_type,
        use_container_width=True,
        key="store_type_chart"
    )

else:
    st.warning("No sales data available for the selected filters.")

st.divider()

# HOLIDAY VS NON-HOLIDAY SALES

st.header("🎉 Holiday vs Non-Holiday Sales")

holiday_sales = (
    filtered_data.groupby("IsHoliday")["Weekly_Sales"]
    .mean()
    .reset_index()
)

holiday_sales["Holiday Status"] = holiday_sales["IsHoliday"].map({
    True: "Holiday",
    False: "Non-Holiday"
})

if not holiday_sales.empty:

    fig_holiday = px.bar(
        holiday_sales,
        x="Holiday Status",
        y="Weekly_Sales",
        title="Average Sales: Holiday vs Non-Holiday",
        labels={
            "Holiday Status": "Period",
            "Weekly_Sales": "Average Sales per Record ($)"
        },
        text_auto=".3s",
        color="Holiday Status",
        color_discrete_map={
            "Holiday": "#FF8F85",
            "Non-Holiday": "#9274C8"
        }
    )

    fig_holiday.update_traces(
        marker_line_width=0,
        textposition="outside",
        hovertemplate=(
            "<b>%{x}</b><br>"
            "Average Sales per Record: $%{y:,.2f}"
            "<extra></extra>"
        )
    )

    fig_holiday.update_layout(
        plot_bgcolor="rgba(255,255,255,0.85)",
        paper_bgcolor="rgba(255,255,255,0.85)",
        title_font=dict(size=20, color="#55436F"),
        font=dict(
            family="Arial",
            size=12,
            color="#393344"
        ),
        xaxis=dict(
            title="Period",
            showgrid=False
        ),
        yaxis=dict(
            title="Average Sales per Record ($)",
            gridcolor="#EAE2F2",
            zeroline=False
        ),
        showlegend=False,
        margin=dict(l=30, r=30, t=65, b=30),
        bargap=0.4
    )

    st.plotly_chart(
        fig_holiday,
        use_container_width=True,
        key="holiday_sales_chart"
    )

else:
    st.warning("No sales data available for the selected filters.")

st.divider()


# 1. MONTH-WISE SALES ANALYSIS

st.header("📅 Month-wise Sales Analysis")

monthly_sales = (
    filtered_data.groupby("Month")["Weekly_Sales"]
    .sum()
    .reset_index()
)

month_names = {
    1: "January", 2: "February", 3: "March",
    4: "April", 5: "May", 6: "June",
    7: "July", 8: "August", 9: "September",
    10: "October", 11: "November", 12: "December"
}

monthly_sales["Month Name"] = monthly_sales["Month"].map(month_names)

if not monthly_sales.empty:

    fig_month = px.bar(
        monthly_sales,
        x="Month Name",
        y="Weekly_Sales",
        title="Total Sales by Month",
        labels={
            "Month Name": "Month",
            "Weekly_Sales": "Total Sales ($)"
        },
        text_auto=".3s"
    )

    st.plotly_chart(
        fig_month,
        use_container_width=True,
        key="monthly_sales_chart"
    )

else:
    st.warning("No monthly sales data available.")

st.divider()

# YEAR-WISE SALES ANALYSIS

st.header("📆 Year-wise Sales Analysis")

yearly_sales = (
    filtered_data.groupby("Year")["Weekly_Sales"]
    .sum()
    .reset_index()
)

yearly_sales["Year"] = yearly_sales["Year"].astype(str)

if not yearly_sales.empty:

    fig_year = px.bar(
        yearly_sales,
        x="Year",
        y="Weekly_Sales",
        title="Total Sales by Year",
        labels={
            "Year": "Year",
            "Weekly_Sales": "Total Sales ($)"
        },
        text_auto=".3s",
        color="Year",
        color_discrete_sequence=[
            "#9274C8",
            "#FF8F85",
            "#83BFA5"
        ]
    )

    fig_year.update_layout(
        plot_bgcolor="rgba(255,255,255,0.85)",
        paper_bgcolor="rgba(255,255,255,0.85)",
        title_font=dict(size=20, color="#55436F"),
        font=dict(
            family="Arial",
            size=12,
            color="#393344"
        ),
        xaxis=dict(
            title="Year",
            showgrid=False
        ),
        yaxis=dict(
            title="Total Sales ($)",
            gridcolor="#EAE2F2",
            zeroline=False
        ),
        showlegend=False,
        margin=dict(l=30, r=30, t=65, b=30),
        bargap=0.35
    )

    fig_year.update_traces(
        textposition="outside",
        marker_line_width=0,
        hovertemplate="<b>Year %{x}</b><br>Total Sales: $%{y:,.2f}<extra></extra>"
    )

    st.plotly_chart(
        fig_year,
        use_container_width=True,
        key="yearly_sales_chart"
    )

else:
    st.warning("No yearly sales data available.")

st.divider()

# STORE SIZE VS SALES ANALYSIS

st.header("📏 Store Size vs Sales Analysis")

store_size_sales = (
    filtered_data.groupby(["Store", "Type", "Size"])["Weekly_Sales"]
    .sum()
    .reset_index()
)

if not store_size_sales.empty:

    fig_size = px.scatter(
        store_size_sales,
        x="Size",
        y="Weekly_Sales",
        color="Type",
        hover_data=["Store"],
        title="Relationship Between Store Size and Total Sales",
        labels={
            "Size": "Store Size (Square Feet)",
            "Weekly_Sales": "Total Sales ($)",
            "Type": "Store Type"
        },
        color_discrete_map={
            "A": "#9274C8",
            "B": "#FF8F85",
            "C": "#83BFA5"
        },
        opacity=0.8
    )

    fig_size.update_layout(
        plot_bgcolor="rgba(255,255,255,0.85)",
        paper_bgcolor="rgba(255,255,255,0.85)",
        title_font=dict(size=20, color="#55436F"),
        font=dict(
            family="Arial",
            size=12,
            color="#393344"
        ),
        xaxis=dict(
            title="Store Size (Square Feet)",
            gridcolor="#EAE2F2",
            zeroline=False
        ),
        yaxis=dict(
            title="Total Sales ($)",
            gridcolor="#EAE2F2",
            zeroline=False
        ),
        legend=dict(
            title="Store Type",
            bgcolor="rgba(255,255,255,0.6)"
        ),
        margin=dict(l=30, r=30, t=65, b=30)
    )

    fig_size.update_traces(
        marker=dict(
            size=11,
            line=dict(width=1, color="#FFFFFF")
        ),
        hovertemplate=(
            "<b>Store %{customdata[0]}</b><br>"
            "Store Size: %{x:,.0f} sq. ft.<br>"
            "Total Sales: $%{y:,.2f}<br>"
            "Store Type: %{fullData.name}"
            "<extra></extra>"
        )
    )

    st.plotly_chart(
        fig_size,
        use_container_width=True,
        key="store_size_chart"
    )

    if len(store_size_sales) >= 2:

        correlation = store_size_sales["Size"].corr(
            store_size_sales["Weekly_Sales"]
        )

        st.metric(
            label="Store Size vs Sales Correlation",
            value=f"{correlation:.3f}"
        )

        st.caption(
            "Correlation measures the strength and direction of a "
            "linear relationship. It does not establish causation."
        )

else:
    st.warning("No store size data available.")

st.divider()

# KEY BUSINESS INSIGHTS

st.header("💡 Key Business Insights")

if not filtered_data.empty:

    # Highest-performing store
    store_performance = (
        filtered_data.groupby("Store")["Weekly_Sales"]
        .sum()
    )

    best_store = store_performance.idxmax()
    best_store_sales = store_performance.max()

    # Highest-performing department
    department_performance = (
        filtered_data.groupby("Dept")["Weekly_Sales"]
        .sum()
    )

    best_department = department_performance.idxmax()
    best_department_sales = department_performance.max()

    # Highest-performing store type
    type_performance = (
        filtered_data.groupby("Type")["Weekly_Sales"]
        .sum()
    )

    best_type = type_performance.idxmax()
    best_type_sales = type_performance.max()

    # Holiday comparison
    holiday_comparison = (
        filtered_data.groupby("IsHoliday")["Weekly_Sales"].mean()
    )

    # Display insights
    insight_col1, insight_col2 = st.columns(2)

    with insight_col1:

        st.info(
            f"""
            **🏆 1. Best Performing Store**

            Store **{best_store}** generated the highest cumulative
            sales of **${best_store_sales:,.2f}** within the selected filters.
            """
        )

        st.info(
            f"""
            **🏬 2. Best Performing Department**

            Department **{best_department}** recorded the highest
            cumulative sales of **${best_department_sales:,.2f}**.
            """
        )

    with insight_col2:

        st.info(
            f"""
            **🏪 3. Best Performing Store Type**

            Store Type **{best_type}** generated the highest total
            sales of **${best_type_sales:,.2f}** among the selected types.
            """
        )

        if True in holiday_comparison.index and False in holiday_comparison.index:

            holiday_avg = holiday_comparison.loc[True]
            non_holiday_avg = holiday_comparison.loc[False]

            if non_holiday_avg != 0:

                difference = (
                    (holiday_avg - non_holiday_avg)
                    / abs(non_holiday_avg)
                ) * 100

                comparison_text = (
                    "higher" if difference >= 0 else "lower"
                )

                st.info(
                    f"""
                    **🎉 4. Holiday Sales Comparison**

                    Average sales per record during holiday periods
                    were **{abs(difference):.2f}% {comparison_text}**
                    than non-holiday periods.
                    """
                )

    st.success(
        "These insights update automatically when you change "
        "the dashboard filters."
    )

else:

    st.warning(
        "No data available to generate business insights. "
        "Please change your filters."
    )

st.divider()

# FINAL FILTERED DATA SUMMARY

st.header("📋 Filtered Dataset Summary")

summary_col1, summary_col2, summary_col3 = st.columns(3)

with summary_col1:

    st.metric(
        label="Total Records",
        value=f"{len(filtered_data):,}"
    )

with summary_col2:

    st.metric(
        label="Total Sales",
        value=f"${filtered_data['Weekly_Sales'].sum():,.2f}"
    )

with summary_col3:

    st.metric(
        label="Unique Stores",
        value=f"{filtered_data['Store'].nunique():,}"
    )

st.caption(
    "All values in this summary reflect the currently selected filters."
)

st.divider()

# DASHBOARD FOOTER

st.caption(
    "Walmart Historical Sales Analytics | Dataset Period: 2010–2012 "
    "| Data Source: Walmart Recruiting - Store Sales Forecasting (Kaggle)"
)