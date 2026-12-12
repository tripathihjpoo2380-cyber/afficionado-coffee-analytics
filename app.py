import streamlit as st
import pandas as pd
import plotly.express as px
from data_processing import load_transactions
from analysis import (
    category_summary, product_summary, store_summary,
    product_opportunity_segments, pareto_summary
)

st.set_page_config(
    page_title="Afficionado Coffee | Product & Revenue Analytics",
    page_icon="☕",
    layout="wide"
)

st.title("☕ Afficionado Coffee Roasters")
st.subheader("Product Optimization & Revenue Contribution Analysis")
st.caption("Interactive analysis of 2025 transaction records")

@st.cache_data
def get_data():
    return load_transactions()

try:
    data = get_data()
except Exception as error:
    st.error(f"Could not load the dataset: {error}")
    st.stop()

# Sidebar filters
st.sidebar.header("Dashboard Filters")
stores = sorted(data["store_location"].dropna().unique().tolist())
categories = sorted(data["product_category"].dropna().unique().tolist())
selected_stores = st.sidebar.multiselect("Store location", stores, default=stores)
selected_categories = st.sidebar.multiselect("Product category", categories, default=categories)

filtered = data[
    data["store_location"].isin(selected_stores) &
    data["product_category"].isin(selected_categories)
].copy()

if filtered.empty:
    st.warning("No rows match the selected filters. Change the filters in the sidebar.")
    st.stop()

priced = filtered.dropna(subset=["unit_price", "revenue"])
revenue_total = priced["revenue"].sum()
units_total = filtered["transaction_qty"].sum()
line_count = filtered["transaction_id"].nunique()
missing_price = filtered["unit_price"].isna().sum()
price_coverage = (len(priced) / len(filtered) * 100) if len(filtered) else 0

k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Recorded revenue", f"{revenue_total:,.2f}")
k2.metric("Units sold", f"{units_total:,.0f}")
k3.metric("Transaction lines", f"{line_count:,.0f}")
k4.metric("Products", f"{filtered['product_id'].nunique():,.0f}")
k5.metric("Price coverage", f"{price_coverage:.1f}%")

st.info(
    f"{missing_price:,} selected rows have no unit price. "
    "They remain in unit counts but are excluded from revenue calculations; "
    "no missing prices are imputed."
)

cat = category_summary(filtered)
products = product_summary(filtered)
stores_df = store_summary(filtered)
segments = product_opportunity_segments(products)
pareto = pareto_summary(products)

tab1, tab2, tab3, tab4 = st.tabs([
    "Revenue Overview", "Product Performance", "Optimization Opportunities", "Data Quality"
])

with tab1:
    left, right = st.columns(2)
    with left:
        st.markdown("#### Revenue by product category")
        if not cat.empty:
            fig = px.bar(
                cat.sort_values("revenue", ascending=True),
                x="revenue", y="product_category", orientation="h",
                text_auto=".2s", labels={"revenue": "Recorded revenue", "product_category": "Category"}
            )
            fig.update_layout(height=430, yaxis_title="")
            st.plotly_chart(fig, use_container_width=True)
    with right:
        st.markdown("#### Category revenue contribution")
        if not cat.empty:
            fig = px.pie(cat, names="product_category", values="revenue", hole=0.48)
            fig.update_layout(height=430)
            st.plotly_chart(fig, use_container_width=True)

    left, right = st.columns(2)
    with left:
        st.markdown("#### Revenue by store")
        if not stores_df.empty:
            fig = px.bar(
                stores_df.sort_values("revenue", ascending=True),
                x="revenue", y="store_location", orientation="h",
                text_auto=".2s", labels={"revenue": "Recorded revenue", "store_location": "Store"}
            )
            fig.update_layout(height=350, yaxis_title="")
            st.plotly_chart(fig, use_container_width=True)
    with right:
        st.markdown("#### Transactions by hour")
        hourly = filtered.dropna(subset=["hour"]).groupby("hour", as_index=False).agg(
            transaction_lines=("transaction_id", "count"),
            revenue=("revenue", "sum")
        )
        if not hourly.empty:
            fig = px.line(hourly, x="hour", y="transaction_lines", markers=True,
                          labels={"hour": "Hour of day", "transaction_lines": "Transaction lines"})
            fig.update_layout(height=350)
            st.plotly_chart(fig, use_container_width=True)

    st.markdown("#### Category contribution table")
    st.dataframe(cat.round(2), use_container_width=True, hide_index=True)

with tab2:
    left, right = st.columns(2)
    with left:
        st.markdown("#### Top 10 products by recorded revenue")
        if not products.empty:
            top = products.head(10).sort_values("revenue", ascending=True)
            fig = px.bar(top, x="revenue", y="product_detail", orientation="h",
                         color="product_category", labels={"revenue": "Revenue", "product_detail": "Product"})
            fig.update_layout(height=470, yaxis_title="")
            st.plotly_chart(fig, use_container_width=True)
    with right:
        st.markdown("#### Units sold vs recorded revenue")
        if not products.empty:
            fig = px.scatter(
                products, x="units_sold", y="revenue", color="product_category",
                size="average_unit_price", hover_name="product_detail",
                hover_data=["product_id", "average_unit_price", "revenue_share_pct"],
                labels={"units_sold": "Units sold", "revenue": "Recorded revenue"}
            )
            fig.update_layout(height=470)
            st.plotly_chart(fig, use_container_width=True)

    st.markdown("#### Product-level performance")
    st.dataframe(
        products[["product_id", "product_category", "product_type", "product_detail",
                  "units_sold", "revenue", "average_unit_price", "revenue_share_pct"]].round(2),
        use_container_width=True, hide_index=True
    )

with tab3:
    st.markdown("#### Product opportunity segments")
    st.caption(
        "Segments use median units and median revenue in the currently filtered dataset. "
        "They are screening signals for review—not automatic product removal decisions."
    )
    if not segments.empty:
        fig = px.scatter(
            segments, x="units_sold", y="revenue", color="segment",
            hover_name="product_detail",
            hover_data=["product_category", "average_unit_price"],
            labels={"units_sold": "Units sold", "revenue": "Recorded revenue"}
        )
        fig.update_layout(height=450)
        st.plotly_chart(fig, use_container_width=True)

        high_volume_low_revenue = segments[segments["segment"] == "Higher volume / lower revenue"]
        high_price_low_frequency = segments[segments["segment"] == "Higher price / lower frequency"]
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("**Higher volume / lower revenue**")
            st.dataframe(high_volume_low_revenue[
                ["product_detail", "product_category", "units_sold", "revenue", "average_unit_price"]
            ].round(2), use_container_width=True, hide_index=True)
        with c2:
            st.markdown("**Higher price / lower frequency**")
            st.dataframe(high_price_low_frequency[
                ["product_detail", "product_category", "units_sold", "revenue", "average_unit_price"]
            ].round(2), use_container_width=True, hide_index=True)

    st.markdown("#### Pareto contribution")
    if not pareto.empty:
        fig = px.line(
            pareto, x=range(1, len(pareto) + 1), y="cumulative_revenue_share_pct",
            markers=True, labels={"x": "Products ranked by revenue", "cumulative_revenue_share_pct": "Cumulative revenue share (%)"}
        )
        fig.add_hline(y=80, line_dash="dash", annotation_text="80% reference")
        fig.update_layout(height=380)
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("#### Practical recommendations")
    st.markdown("""
    - Protect availability and service consistency for the leading revenue categories and products.
    - Review higher-volume/lower-revenue products for pricing, portion, and bundle opportunities; check customer demand before changing the menu.
    - For higher-price/lower-frequency products, test visibility, staff recommendations, and limited bundles before considering delisting.
    - Use product cost and waste data in a future phase before making profitability decisions.
    """)

with tab4:
    st.markdown("#### Source data checks")
    quality = pd.DataFrame({
        "Check": [
            "Rows in selected data", "Unique transaction IDs", "Rows with missing unit price",
            "Rows with valid unit price", "Unique product IDs", "Store locations", "Years represented"
        ],
        "Result": [
            f"{len(filtered):,}",
            f"{filtered['transaction_id'].nunique():,}",
            f"{filtered['unit_price'].isna().sum():,}",
            f"{filtered['unit_price'].notna().sum():,}",
            f"{filtered['product_id'].nunique():,}",
            f"{filtered['store_location'].nunique():,}",
            ", ".join(map(str, sorted(filtered['year'].dropna().unique())))
        ]
    })
    st.dataframe(quality, use_container_width=True, hide_index=True)
    st.warning(
        "The source file contains year and time-of-day but no calendar date column, "
        "so this dashboard does not claim monthly or daily trends. It also has no product cost, "
        "so revenue must not be interpreted as profit or gross margin."
    )

st.divider()
st.caption("Afficionado Coffee Roasters | Academic analytics project | Built with Python, Pandas, Plotly and Streamlit")
csv = filtered.to_csv(index=False).encode("utf-8")
st.download_button("Download filtered data (CSV)", data=csv,
                   file_name="afficionado_filtered_transactions.csv", mime="text/csv")
