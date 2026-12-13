from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import streamlit as st

st.set_page_config(page_title="Sales Metrics Dashboard", page_icon="📊", layout="wide")
st.title("📊 Sales Metrics Dashboard")
st.write("Explore sales performance by date, region, and product category.")

# The CSV is stored in the same folder as app.py in this repository.
PROJECT_DIR = Path(__file__).resolve().parent
DATA_PATH = PROJECT_DIR / "sales_data.csv"
df = pd.read_csv(DATA_PATH)
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
df = df.dropna(subset=["Date", "Sales", "Quantity"])

st.sidebar.header("Dashboard Filters")
all_regions = sorted(df["Region"].dropna().unique().tolist())
all_categories = sorted(df["Category"].dropna().unique().tolist())
regions = st.sidebar.multiselect("Select region", all_regions, default=all_regions)
categories = st.sidebar.multiselect("Select category", all_categories, default=all_categories)

filtered = df[df["Region"].isin(regions) & df["Category"].isin(categories)].copy()
if filtered.empty:
    st.warning("No records match your filters. Select at least one region and category.")
    st.stop()

total_sales = filtered["Sales"].sum()
total_records = len(filtered)
units_sold = filtered["Quantity"].sum()
average_sale = filtered["Sales"].mean()

m1, m2, m3, m4 = st.columns(4)
m1.metric("Total Sales", f"₹{total_sales:,.0f}")
m2.metric("Number of Records", f"{total_records:,}")
m3.metric("Units Sold", f"{units_sold:,.0f}")
m4.metric("Average Sale", f"₹{average_sale:,.0f}")

sns.set_theme(style="whitegrid")
filtered["Month"] = filtered["Date"].dt.to_period("M").astype(str)
monthly = filtered.groupby("Month", as_index=False)["Sales"].sum()
by_region = filtered.groupby("Region", as_index=False)["Sales"].sum()
by_category = filtered.groupby("Category", as_index=False)["Sales"].sum()
by_product = filtered.groupby("Product", as_index=False)["Quantity"].sum()

st.subheader("Sales Analysis")
col1, col2 = st.columns(2)

with col1:
    fig, ax = plt.subplots(figsize=(7, 4))
    sns.lineplot(data=monthly, x="Month", y="Sales", marker="o", ax=ax, label="Sales")
    ax.set(title="Monthly Sales Trend", xlabel="Month", ylabel="Sales (₹)")
    ax.tick_params(axis="x", rotation=35)
    ax.legend(title="Metric")
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

with col2:
    fig, ax = plt.subplots(figsize=(7, 4))
    sns.barplot(data=by_region, x="Region", y="Sales", hue="Region", legend=False, ax=ax)
    ax.set(title="Sales by Region", xlabel="Region", ylabel="Sales (₹)")
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

col3, col4 = st.columns(2)
with col3:
    fig, ax = plt.subplots(figsize=(7, 4))
    sns.barplot(data=by_category, x="Category", y="Sales", hue="Category", legend=False, ax=ax)
    ax.set(title="Sales by Category", xlabel="Category", ylabel="Sales (₹)")
    ax.tick_params(axis="x", rotation=15)
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

with col4:
    fig, ax = plt.subplots(figsize=(7, 4))
    sns.barplot(data=by_product, x="Product", y="Quantity", hue="Product", legend=False, ax=ax)
    ax.set(title="Quantity Sold by Product", xlabel="Product", ylabel="Quantity")
    ax.tick_params(axis="x", rotation=20)
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

st.subheader("Filtered Dataset")
st.dataframe(filtered.drop(columns=["Month"]), use_container_width=True)

# Build and save a complete 2x2 PNG dashboard.
if st.button("Save dashboard as PNG", type="primary"):
    fig, axes = plt.subplots(2, 2, figsize=(14, 9))

    sns.lineplot(data=monthly, x="Month", y="Sales", marker="o", ax=axes[0, 0], label="Sales")
    axes[0, 0].set(title="Monthly Sales Trend", xlabel="Month", ylabel="Sales (₹)")
    axes[0, 0].tick_params(axis="x", rotation=30)
    axes[0, 0].legend(title="Metric")

    sns.barplot(data=by_region, x="Region", y="Sales", hue="Region", legend=False, ax=axes[0, 1])
    axes[0, 1].set(title="Sales by Region", xlabel="Region", ylabel="Sales (₹)")

    sns.barplot(data=by_category, x="Category", y="Sales", hue="Category", legend=False, ax=axes[1, 0])
    axes[1, 0].set(title="Sales by Category", xlabel="Category", ylabel="Sales (₹)")
    axes[1, 0].tick_params(axis="x", rotation=15)

    sns.barplot(data=by_product, x="Product", y="Quantity", hue="Product", legend=False, ax=axes[1, 1])
    axes[1, 1].set(title="Quantity Sold by Product", xlabel="Product", ylabel="Quantity")
    axes[1, 1].tick_params(axis="x", rotation=15)

    fig.suptitle(f"Sales Metrics Dashboard | Total Sales: ₹{total_sales:,.0f}", fontsize=16)
    fig.tight_layout(rect=[0, 0, 1, 0.96])
    output_file = PROJECT_DIR / "sales_dashboard.png"
    fig.savefig(output_file, dpi=200, bbox_inches="tight")
    plt.close(fig)
    st.success(f"Dashboard saved successfully: {output_file.name}")
    with open(output_file, "rb") as png_file:
        st.download_button(
            "Download dashboard PNG",
            data=png_file,
            file_name="sales_dashboard.png",
            mime="image/png",
        )
