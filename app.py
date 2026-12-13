import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from pathlib import Path

st.set_page_config(page_title="Sales Metrics Dashboard", page_icon="📊", layout="wide")
st.title("📊 Sales Metrics Dashboard")
st.write("Explore sales performance by date, region, and product category.")

DATA_PATH = Path(__file__).parent / "data" / "sales_data.csv"
df = pd.read_csv(DATA_PATH)
df["Date"] = pd.to_datetime(df["Date"])

# Sidebar filters
st.sidebar.header("Dashboard Filters")
regions = st.sidebar.multiselect("Select region", sorted(df["Region"].unique()),
                                 default=sorted(df["Region"].unique()))
categories = st.sidebar.multiselect("Select category", sorted(df["Category"].unique()),
                                    default=sorted(df["Category"].unique()))
filtered = df[df["Region"].isin(regions) & df["Category"].isin(categories)].copy()

if filtered.empty:
    st.warning("No records match the selected filters. Please select at least one region and category.")
    st.stop()

# Key metrics
total_sales = filtered["Sales"].sum()
total_orders = len(filtered)
total_quantity = filtered["Quantity"].sum()
average_sale = filtered["Sales"].mean()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Sales", f"₹{total_sales:,.0f}")
c2.metric("Number of Records", f"{total_orders:,}")
c3.metric("Units Sold", f"{total_quantity:,}")
c4.metric("Average Sale", f"₹{average_sale:,.0f}")

sns.set_theme(style="whitegrid")

# Prepare monthly data
filtered["Month"] = filtered["Date"].dt.to_period("M").astype(str)
monthly = filtered.groupby("Month", as_index=False)["Sales"].sum()
region_sales = filtered.groupby("Region", as_index=False)["Sales"].sum()
category_sales = filtered.groupby("Category", as_index=False)["Sales"].sum()
product_quantity = filtered.groupby("Product", as_index=False)["Quantity"].sum()

st.subheader("Sales Analysis")
left, right = st.columns(2)

with left:
    fig, ax = plt.subplots(figsize=(7, 4))
    sns.lineplot(data=monthly, x="Month", y="Sales", marker="o", ax=ax, label="Sales")
    ax.set_title("Monthly Sales Trend")
    ax.set_xlabel("Month")
    ax.set_ylabel("Sales (₹)")
    ax.tick_params(axis="x", rotation=35)
    ax.legend(title="Metric")
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

with right:
    fig, ax = plt.subplots(figsize=(7, 4))
    sns.barplot(data=region_sales, x="Region", y="Sales", ax=ax, hue="Region", legend=False)
    ax.set_title("Sales by Region")
    ax.set_xlabel("Region")
    ax.set_ylabel("Sales (₹)")
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

left, right = st.columns(2)
with left:
    fig, ax = plt.subplots(figsize=(7, 4))
    sns.barplot(data=category_sales, x="Category", y="Sales", ax=ax,
                hue="Category", legend=False)
    ax.set_title("Sales by Category")
    ax.set_xlabel("Category")
    ax.set_ylabel("Sales (₹)")
    ax.tick_params(axis="x", rotation=15)
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

with right:
    fig, ax = plt.subplots(figsize=(7, 4))
    sns.barplot(data=product_quantity, x="Product", y="Quantity", ax=ax,
                hue="Product", legend=False)
    ax.set_title("Quantity Sold by Product")
    ax.set_xlabel("Product")
    ax.set_ylabel("Quantity")
    ax.tick_params(axis="x", rotation=20)
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

st.subheader("Filtered Dataset")
st.dataframe(filtered.drop(columns=["Month"], errors="ignore"), use_container_width=True)

# Save a combined PNG dashboard (5 panels: four charts + metric summary)
if st.button("Save dashboard as PNG"):
    fig, axes = plt.subplots(2, 2, figsize=(14, 9))
    sns.lineplot(data=monthly, x="Month", y="Sales", marker="o", ax=axes[0, 0], label="Sales")
    axes[0, 0].set_title("Monthly Sales Trend")
    axes[0, 0].set_xlabel("Month")
    axes[0, 0].set_ylabel("Sales (₹)")
    axes[0, 0].tick_params(axis="x", rotation=35)
    sns.barplot(data=region_sales, x="Region", y="Sales", ax=axes[0, 1], hue="Region", legend=False)
    axes[0, 1].set_title("Sales by Region")
    axes[0, 1].set_xlabel("Region")
    axes[0, 1].set_ylabel("Sales (₹)")
    sns.barplot(data=category_sales, x="Category", y="Sales", ax=axes[1, 0],
                hue="Category", legend=False)
    axes[1, 0].set_title("Sales by Category")
    axes[1, 0].set_xlabel("Category")
    axes[1, 0].set_ylabel("Sales (₹)")
    sns.barplot(data=product_quantity, x="Product", y="Quantity", ax=axes[1, 1],
                hue="Product", legend=False)
    axes[1, 1].set_title("Quantity Sold by Product")
    axes[1, 1].set_xlabel("Product")
    axes[1, 1].set_ylabel("Quantity")
    for ax in axes.flat:
        ax.tick_params(axis="x", rotation=25)
    fig.suptitle(f"Sales Metrics Dashboard | Total Sales: ₹{total_sales:,.0f}", fontsize=16)
    fig.tight_layout(rect=[0, 0, 1, 0.96])
    output_path = Path(__file__).parent / "sales_dashboard.png"
    fig.savefig(output_path, dpi=200, bbox_inches="tight")
    plt.close(fig)
    st.success(f"Dashboard saved as {output_path.name} in the project folder.")
