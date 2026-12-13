
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page settings
st.set_page_config(
    page_title="E-commerce Analytics",
    page_icon="🛒",
    layout="wide"
)

# Load dataset
df = pd.read_csv("sales_analysis_data.csv")
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Dashboard heading
st.title("E-commerce Customer Analysis")
st.caption("Sales performance and customer behaviour analytics")

# Sidebar filters
st.sidebar.header("Dashboard Filters")

cities = st.sidebar.multiselect(
    "Select City",
    df["City"].unique(),
    default=df["City"].unique()
)

categories = st.sidebar.multiselect(
    "Select Category",
    df["Category"].unique(),
    default=df["Category"].unique()
)

# Date filter
start_date = df["Order_Date"].min().date()
end_date = df["Order_Date"].max().date()

date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(start_date, end_date),
    min_value=start_date,
    max_value=end_date
)

# Apply filters
filtered_df = df[
    (df["City"].isin(cities)) &
    (df["Category"].isin(categories))
].copy()

if len(date_range) == 2:
    filtered_df = filtered_df[
        (filtered_df["Order_Date"].dt.date >= date_range[0]) &
        (filtered_df["Order_Date"].dt.date <= date_range[1])
    ]

st.divider()

# KPI calculations
total_revenue = filtered_df["Revenue"].sum()
total_orders = filtered_df["Order_ID"].nunique()
total_customers = filtered_df["Customer_Name"].nunique()

average_order = (
    total_revenue / total_orders if total_orders > 0 else 0
)

# KPI cards
st.subheader("Business Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Revenue", f"₹{total_revenue:,.0f}")
col2.metric("Total Orders", total_orders)
col3.metric("Unique Customers", total_customers)
col4.metric("Average Order Value", f"₹{average_order:,.2f}")

st.divider()

if filtered_df.empty:
    st.warning("No records found for the selected filters.")

else:
    # Monthly sales
    st.subheader("Monthly Sales Trend")

    monthly_sales = (
        filtered_df.groupby(
            filtered_df["Order_Date"].dt.to_period("M")
        )["Revenue"].sum()
    )

    monthly_sales.index = monthly_sales.index.astype(str)

    st.line_chart(monthly_sales)

    # Category and city charts
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Category-wise Revenue")

        category_sales = filtered_df.groupby("Category")["Revenue"].sum()

        fig, ax = plt.subplots(figsize=(6, 4))

        ax.pie(
            category_sales,
            labels=category_sales.index,
            autopct="%1.1f%%",
            startangle=90
        )

        ax.set_title("Revenue by Category")
        st.pyplot(fig)
        plt.close(fig)

    with col2:
        st.subheader("City-wise Revenue")

        city_sales = (
            filtered_df.groupby("City")["Revenue"]
            .sum()
            .sort_values(ascending=False)
        )

        st.bar_chart(city_sales)

    st.divider()

    # Top products
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Top 5 Selling Products")

        top_products = (
            filtered_df.groupby("Product")["Quantity"]
            .sum()
            .sort_values(ascending=False)
            .head(5)
        )

        st.bar_chart(top_products)

    with col2:
        st.subheader("Top 5 Customers")

        top_customers = (
            filtered_df.groupby("Customer_Name")["Revenue"]
            .sum()
            .sort_values(ascending=False)
            .head(5)
        )

        st.bar_chart(top_customers)

    st.divider()

    # Data table
    st.subheader("Order Details")

    st.dataframe(filtered_df, width="stretch")

    # Download button
    csv_data = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Filtered Data",
        data=csv_data,
        file_name="filtered_ecommerce_data.csv",
        mime="text/csv"
    )

# Footer
st.divider()
st.caption("E-commerce Customer Analysis | Developed using Python and Streamlit")
