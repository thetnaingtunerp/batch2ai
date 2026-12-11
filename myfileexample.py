
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# --------------------------------
# 1. Page Configuration
# --------------------------------
st.set_page_config(
    page_title="Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Sales Analytics Dashboard")
st.caption("Interactive Sales Performance Dashboard")

# --------------------------------
# 2. Generate Sample Dataset
# --------------------------------
@st.cache_data
def load_data():

    np.random.seed(42)

    n = 300

    dates = pd.date_range(
        start="2026-01-01",
        periods=365,
        freq="D"
    )

    data = pd.DataFrame({
        "Date": np.random.choice(dates, n),
        "Category": np.random.choice(
            ["Laptop", "Mobile", "Tablet", "Accessories"],
            n
        ),
        "Region": np.random.choice(
            ["Yangon", "Mandalay", "Naypyidaw"],
            n
        ),
        "Sales": np.random.randint(50000, 500000, n),
        "Profit": np.random.randint(5000, 100000, n),
        "Quantity": np.random.randint(1, 20, n)
    })

    data["Date"] = pd.to_datetime(data["Date"])

    return data.sort_values("Date")


df = load_data()

# --------------------------------
# 3. Sidebar Filters
# --------------------------------
st.sidebar.header("Dashboard Filters")

regions = st.sidebar.multiselect(
    "Select Region",
    options=df["Region"].unique(),
    default=df["Region"].unique()
)

categories = st.sidebar.multiselect(
    "Select Category",
    options=df["Category"].unique(),
    default=df["Category"].unique()
)

filtered_df = df[
    (df["Region"].isin(regions)) &
    (df["Category"].isin(categories))
]

# --------------------------------
# 4. KPI Metrics
# --------------------------------
st.subheader("Business Overview")

col1, col2, col3, col4 = st.columns(4)

total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = len(filtered_df)
avg_sales = filtered_df["Sales"].mean() if total_orders else 0

col1.metric(
    "Total Sales",
    f"{total_sales:,.0f} MMK"
)

col2.metric(
    "Total Profit",
    f"{total_profit:,.0f} MMK"
)

col3.metric(
    "Total Orders",
    f"{total_orders:,}"
)

col4.metric(
    "Average Sales",
    f"{avg_sales:,.0f} MMK"
)

st.divider()

# --------------------------------
# 5. Monthly Sales Line Chart
# --------------------------------
st.subheader("📈 Monthly Sales Trend")

if not filtered_df.empty:

    monthly_sales = (
        filtered_df
        .set_index("Date")
        .resample("ME")["Sales"]
        .sum()
        .reset_index()
    )

    fig_line = px.line(
        monthly_sales,
        x="Date",
        y="Sales",
        markers=True,
        title="Monthly Sales Performance"
    )

    st.plotly_chart(
        fig_line,
        use_container_width=True
    )

# --------------------------------
# 6. Sales by Category
# --------------------------------
col1, col2 = st.columns(2)

with col1:

    st.subheader("📊 Sales by Category")

    category_sales = (
        filtered_df.groupby("Category")["Sales"]
        .sum()
        .reset_index()
    )

    fig_bar = px.bar(
        category_sales,
        x="Category",
        y="Sales",
        color="Category",
        title="Category Sales Comparison"
    )

    st.plotly_chart(
        fig_bar,
        use_container_width=True
    )

# --------------------------------
# 7. Sales Distribution Pie Chart
# --------------------------------
with col2:

    st.subheader("🥧 Sales Distribution")

    fig_pie = px.pie(
        category_sales,
        names="Category",
        values="Sales",
        hole=0.4,
        title="Sales by Product Category"
    )

    st.plotly_chart(
        fig_pie,
        use_container_width=True
    )

# --------------------------------
# 8. Regional Sales Chart
# --------------------------------
st.subheader("🌍 Regional Sales Analysis")

region_sales = (
    filtered_df.groupby("Region")["Sales"]
    .sum()
    .reset_index()
)

fig_region = px.bar(
    region_sales,
    x="Region",
    y="Sales",
    color="Region",
    text_auto=".2s",
    title="Sales by Region"
)

st.plotly_chart(
    fig_region,
    use_container_width=True
)

# --------------------------------
# 9. Data Table
# --------------------------------
st.subheader("📋 Sales Transaction Records")

st.dataframe(
    filtered_df,
    use_container_width=True
)

# --------------------------------
# 10. Download CSV
# --------------------------------
csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download Sales Report",
    data=csv,
    file_name="sales_report.csv",
    mime="text/csv"
)

st.success("Dashboard loaded successfully!")
