
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="RetailPulse Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 RetailPulse – Retail Business Analytics")
st.subheader("Sales, Profit and Customer Performance Dashboard")

st.markdown("---")

# Load dataset
@st.cache_data
def load_data():
    df = pd.read_csv(
        "01_Dataset/Sample - Superstore.csv",
        encoding="latin1"
    )
    df["Order Date"] = pd.to_datetime(df["Order Date"])
    return df

df = load_data()
# Interactive Filters
df["Year"] = df["Order Date"].dt.year

st.sidebar.header("Dashboard Filters")

selected_years = st.sidebar.multiselect(
    "Select Year",
    sorted(df["Year"].unique()),
    default=sorted(df["Year"].unique())
)

selected_regions = st.sidebar.multiselect(
    "Select Region",
    sorted(df["Region"].unique()),
    default=sorted(df["Region"].unique())
)

selected_categories = st.sidebar.multiselect(
    "Select Category",
    sorted(df["Category"].unique()),
    default=sorted(df["Category"].unique())
)

df = df[
    (df["Year"].isin(selected_years)) &
    (df["Region"].isin(selected_regions)) &
    (df["Category"].isin(selected_categories))
]

st.success("Dataset loaded successfully!")

st.write("Dataset Overview")
st.write("Total Records:", len(df))
st.write("Total Columns:", len(df.columns))
# Calculate business KPIs
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
total_customers = df["Customer ID"].nunique()
profit_margin = (total_profit / total_sales) * 100

st.markdown("---")
st.header("📌 Business Performance Overview")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Sales", f"${total_sales:,.0f}")
col2.metric("Total Profit", f"${total_profit:,.0f}")
col3.metric("Total Orders", f"{total_orders:,}")
col4.metric("Total Customers", f"{total_customers:,}")
col5.metric("Profit Margin", f"{profit_margin:.2f}%")

st.markdown("---")

st.subheader("Dataset Preview")
st.dataframe(df.head(10))
# Sales by Category
st.markdown("---")
st.header("📊 Sales Analysis")

category_sales = df.groupby("Category")["Sales"].sum()

fig, ax = plt.subplots(figsize=(8, 4))
category_sales.plot(kind="bar", ax=ax)

ax.set_title("Total Sales by Category")
ax.set_xlabel("Category")
ax.set_ylabel("Sales ($)")

plt.xticks(rotation=0)
plt.tight_layout()

st.pyplot(fig)
plt.close(fig)
# Sales by Region
st.markdown("---")
st.subheader("🌎 Sales by Region")

region_sales = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)

fig, ax = plt.subplots(figsize=(8, 4))
region_sales.plot(kind="bar", ax=ax)

ax.set_title("Total Sales by Region")
ax.set_xlabel("Region")
ax.set_ylabel("Sales ($)")

plt.xticks(rotation=0)
plt.tight_layout()

st.pyplot(fig)
plt.close(fig)
# Monthly Sales Trend
st.markdown("---")
st.subheader("📅 Monthly Sales Trend")

df["Month"] = df["Order Date"].dt.month

monthly_sales = df.groupby("Month")["Sales"].sum()

fig, ax = plt.subplots(figsize=(10, 4))
monthly_sales.plot(kind="line", marker="o", ax=ax)

ax.set_title("Monthly Sales Trend")
ax.set_xlabel("Month")
ax.set_ylabel("Sales ($)")
ax.set_xticks(range(1, 13))
ax.grid(True)

plt.tight_layout()

st.pyplot(fig)
plt.close(fig)
# Profit by Sub-Category
st.markdown("---")
st.subheader("💰 Profit by Sub-Category")

subcategory_profit = (
    df.groupby("Sub-Category")["Profit"]
    .sum()
    .sort_values()
)

fig, ax = plt.subplots(figsize=(11, 5))

subcategory_profit.plot(kind="bar", ax=ax)

ax.set_title("Profit by Sub-Category")
ax.set_xlabel("Sub-Category")
ax.set_ylabel("Profit ($)")
ax.axhline(y=0, linewidth=1)

plt.xticks(rotation=45, ha="right")
plt.tight_layout()

st.pyplot(fig)
plt.close(fig)
# Sales by Customer Segment
st.markdown("---")
st.subheader("👥 Sales by Customer Segment")

segment_sales = df.groupby("Segment")["Sales"].sum()

fig, ax = plt.subplots(figsize=(8, 4))
segment_sales.plot(kind="pie", autopct="%1.1f%%", ax=ax)

ax.set_title("Sales Contribution by Segment")
ax.set_ylabel("")

plt.tight_layout()

st.pyplot(fig)
plt.close(fig)
# Yearly Sales and Profit
st.markdown("---")
st.subheader("📈 Yearly Sales and Profit Trend")

df["Year"] = df["Order Date"].dt.year

yearly_data = df.groupby("Year")[["Sales", "Profit"]].sum()

fig, ax = plt.subplots(figsize=(10, 5))

yearly_data.plot(kind="line", marker="o", ax=ax)

ax.set_title("Yearly Sales and Profit")
ax.set_xlabel("Year")
ax.set_ylabel("Amount ($)")
ax.grid(True)

plt.tight_layout()

st.pyplot(fig)
plt.close(fig)
# Profit by Discount
st.markdown("---")
st.subheader("🏷️ Profit by Discount")

discount_profit = df.groupby("Discount")["Profit"].sum()

fig, ax = plt.subplots(figsize=(9, 4))

discount_profit.plot(kind="bar", ax=ax)

ax.set_title("Total Profit by Discount Level")
ax.set_xlabel("Discount")
ax.set_ylabel("Profit ($)")
ax.axhline(y=0, linewidth=1)

plt.xticks(rotation=45)
plt.tight_layout()

st.pyplot(fig)
plt.close(fig)
# Top 10 Products by Sales
st.markdown("---")
st.subheader("🏆 Top 10 Products by Sales")

top_products = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .nlargest(10)
    .sort_values()
)

fig, ax = plt.subplots(figsize=(11, 6))

top_products.plot(kind="barh", ax=ax)

ax.set_title("Top 10 Products by Sales")
ax.set_xlabel("Total Sales ($)")
ax.set_ylabel("Product Name")

plt.tight_layout()

st.pyplot(fig)
plt.close(fig)
# RetailPulse Dashboard Styling

st.markdown("""
<style>
.stApp {
    background-color: #F4F7FB;
}

h1 {
    color: #17365D;
    font-weight: 700;
}

h2, h3 {
    color: #24476B;
}

[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #DCE5EF;
    box-shadow: 0 2px 5px rgba(0,0,0,0.05);
}

[data-testid="stSidebar"] {
    background-color: #EAF0F8;
}
</style>
""", unsafe_allow_html=True)