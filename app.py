import streamlit as st
import matplotlib.pyplot as plt 
import pandas as pd 
df=pd.read_csv(r"train.csv")



df['Order Date'] = pd.to_datetime(df['Order Date'], dayfirst=True)
df['Order Year'] = df['Order Date'].dt.year

# ==============================
# SIDEBAR FILTERS
# ==============================
st.sidebar.header("Filters")

region = st.sidebar.selectbox(
    "Select Region",
    ["All"] + list(df['Region'].unique()),
    key="region_filter"
)

category = st.sidebar.selectbox(
    "Select Category",
    ["All"] + list(df['Category'].unique()),
    key="category_filter"
)

st.sidebar.subheader("Date Filter")

start_date = df['Order Date'].min()
end_date = df['Order Date'].max()

date_range = st.sidebar.date_input(
    "Select Date Range",
    [start_date, end_date]
)

# ==============================
# APPLY FILTERS
# ==============================
filtered_df = df.copy()

if region != "All":
    filtered_df = filtered_df[filtered_df['Region'] == region]

if category != "All":
    filtered_df = filtered_df[filtered_df['Category'] == category]

if len(date_range) == 2:
    start, end = date_range
    filtered_df = filtered_df[
        (filtered_df['Order Date'] >= pd.to_datetime(start)) &
        (filtered_df['Order Date'] <= pd.to_datetime(end))
    ]

# ==============================
# TITLE
# ==============================
st.title("📊 Retail Sales Intelligence Dashboard")

st.markdown("""
Analyze sales performance across regions, categories, and time.
Use filters on the left to explore the data dynamically.
""")

# ==============================
# KPIs (TOP)
# ==============================
st.markdown("---")
st.subheader("📌 Key Metrics")

total_sales = filtered_df['Sales'].sum()
total_orders = filtered_df['Order ID'].nunique()

top_category = (
    filtered_df.groupby('Category')['Sales']
    .sum()
    .idxmax()
    if not filtered_df.empty else "N/A"
)

col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"${total_sales:,.0f}")
col2.metric("Total Orders", total_orders)
col3.metric("Top Category", top_category)

# ==============================
# SALES TREND
# ==============================
st.markdown("---")
st.subheader("📈 Sales Trend Over Time")

yearly_sales = filtered_df.groupby('Order Year')['Sales'].sum()
st.line_chart(yearly_sales)

# ==============================
# CATEGORY PERFORMANCE
# ==============================
st.markdown("---")
st.subheader("📦 Category Performance")

category_sales = filtered_df.groupby('Category')['Sales'].sum()
st.bar_chart(category_sales)

# ==============================
# TOP PRODUCTS (CLEAN CHART)
# ==============================
st.markdown("---")
st.subheader("🏆 Top Products")

top_products = (
    filtered_df.groupby('Product Name')['Sales']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

fig, ax = plt.subplots()
top_products.sort_values().plot(kind='barh', ax=ax)

ax.set_xlabel("Sales")
ax.set_ylabel("Product")
ax.set_title("Top 10 Products")

st.pyplot(fig)