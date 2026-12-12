# Project Explanation Video — Suggested 3–4 Minute Script

Use your own words and show the dashboard while speaking. Do not claim work or results you did not personally complete or understand.

## 1. Introduction
Hello, my name is Rohit Tripathi. This project is titled “Product Optimization & Revenue Contribution Analysis for Afficionado Coffee Roasters.” The objective is to understand how products and categories contribute to recorded sales revenue and identify areas that deserve further review.

## 2. Dataset
The dataset contains 149,116 transaction rows from 2025, 80 product IDs, and three store locations: Astoria, Hell's Kitchen, and Lower Manhattan. The fields include transaction quantity, unit price, product category, product type and product detail.

## 3. Tools and methodology
I used Python, Pandas for data processing, Plotly for interactive visualizations, and Streamlit for the dashboard. Recorded revenue is calculated as transaction quantity multiplied by unit price. Missing unit prices are not guessed; those rows are excluded from revenue calculations but retained in unit counts.

## 4. Findings
The analysis shows that Coffee contributes about 39.29% and Tea about 28.59% of recorded revenue. Coffee, Tea and Bakery together contribute about 79.86%. The highest-revenue individual product in this dataset is Sustainably Grown Organic Lg in Drinking Chocolate.

## 5. Dashboard walkthrough
Show the filters, revenue overview, category contribution, store comparison, product performance scatter plot, and product opportunity segments. Explain that the median-based segments are screening indicators, not automatic decisions to remove products.

## 6. Limitations and conclusion
The data does not include product costs, so this is revenue analysis and not profit analysis. It contains year and time-of-day but no calendar date, so monthly and daily trends cannot be calculated. The project provides a data-based starting point for menu review, pricing experiments and better inventory decisions.

Thank you.
