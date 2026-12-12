import pandas as pd

def category_summary(data):
    priced = data.dropna(subset=["unit_price", "revenue"]).copy()
    summary = priced.groupby("product_category", as_index=False).agg(
        revenue=("revenue", "sum"),
        units_sold=("transaction_qty", "sum"),
        transaction_lines=("transaction_id", "count"),
        average_unit_price=("unit_price", "mean"),
    )
    total = summary["revenue"].sum()
    summary["revenue_share_pct"] = summary["revenue"] / total * 100 if total else 0
    return summary.sort_values("revenue", ascending=False)

def product_summary(data):
    priced = data.dropna(subset=["unit_price", "revenue"]).copy()
    summary = priced.groupby(
        ["product_id", "product_category", "product_type", "product_detail"],
        as_index=False
    ).agg(
        revenue=("revenue", "sum"),
        units_sold=("transaction_qty", "sum"),
        transaction_lines=("transaction_id", "count"),
        average_unit_price=("unit_price", "mean"),
    )
    total = summary["revenue"].sum()
    summary["revenue_share_pct"] = summary["revenue"] / total * 100 if total else 0
    return summary.sort_values("revenue", ascending=False)

def store_summary(data):
    priced = data.dropna(subset=["unit_price", "revenue"]).copy()
    return priced.groupby("store_location", as_index=False).agg(
        revenue=("revenue", "sum"),
        units_sold=("transaction_qty", "sum"),
        transaction_lines=("transaction_id", "count"),
    ).sort_values("revenue", ascending=False)

def product_opportunity_segments(products):
    """Median-based descriptive segments, not automatic delete/keep decisions."""
    if products.empty:
        return products.assign(segment=[])
    median_units = products["units_sold"].median()
    median_revenue = products["revenue"].median()
    median_price = products["average_unit_price"].median()

    result = products.copy()
    result["segment"] = "Core portfolio"
    result.loc[
        (result["units_sold"] >= median_units) &
        (result["revenue"] <= median_revenue),
        "segment"
    ] = "Higher volume / lower revenue"
    result.loc[
        (result["average_unit_price"] >= median_price) &
        (result["units_sold"] <= median_units),
        "segment"
    ] = "Higher price / lower frequency"
    return result

def pareto_summary(products):
    result = products.sort_values("revenue", ascending=False).copy()
    total = result["revenue"].sum()
    if total:
        result["cumulative_revenue_share_pct"] = result["revenue"].cumsum() / total * 100
    else:
        result["cumulative_revenue_share_pct"] = 0
    return result
