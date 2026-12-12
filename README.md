# Afficionado Coffee Roasters
## Product Optimization & Revenue Contribution Analysis

A complete Python + Streamlit analytics project built from the supplied transaction PDF export.

### What is included
- `app.py` — interactive Streamlit dashboard with filters, charts, product segments and data-quality checks.
- `transactions.csv` — extracted transaction dataset with product-category/type/detail fields.
- `data_processing.py` — reusable data loading and validation.
- `analysis.py` — category, product, store, opportunity-segment and Pareto calculations.
- `Research_Paper.pdf` — project research paper with methodology, findings, limitations and recommendations.
- `Executive_Summary.pdf` — short management summary.
- `Project_Explanation_Script.md` — script for the project walkthrough video.
- `Internship_Feedback_Video_Guide.md` — honest video outline; personalize it to your real experience.
- `Data_Dictionary.md` — column definitions and data-quality notes.

### Key findings from the supplied file
- 149,116 transaction rows and 80 unique product IDs.
- 2025 is the only year present.
- 3 store locations: Astoria, Hell's Kitchen and Lower Manhattan.
- 214,470 units sold across all transaction rows.
- 148,381 rows have a recorded unit price; 735 rows (about 0.49%) have missing unit prices.
- Recorded revenue on rows with known prices: 687,059.84 source currency units.
- Coffee contributes 39.29% of recorded revenue; Tea contributes 28.59%.
- Coffee, Tea and Bakery together contribute 79.86% of recorded revenue.

**Important:** Revenue is calculated as `transaction_qty × unit_price`. The source does not contain product cost, so this project does not calculate profit or gross margin. The source includes year and time-of-day but no calendar date, so monthly/daily trend analysis is not supported. The source does not explicitly state a currency, so values are shown as recorded source units.

### Run locally (optional)
You do not need to run this locally if you deploy through Streamlit Community Cloud.

1. Install Python 3.11 or later.
2. Open a terminal in this folder.
3. Install packages:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the dashboard:
   ```bash
   streamlit run app.py
   ```

### Publish using GitHub + Streamlit Community Cloud
1. Create a new GitHub repository, e.g. `afficionado-coffee-analytics`.
2. Extract this ZIP on your computer.
3. In the repository, choose **Add file → Upload files**.
4. Upload the project files from the extracted folder. Keep `app.py`, `analysis.py`, `data_processing.py`, `requirements.txt` and `transactions.csv` in the repository root. Upload the two PDFs and Markdown guides too.
5. Choose **Commit changes**.
6. Open Streamlit Community Cloud: https://share.streamlit.io/
7. Sign in with GitHub, choose **Create app**, select your repository and the `main` branch, then set the main file path to `app.py`.
8. Select **Deploy**. When deployment succeeds, copy the generated `https://...streamlit.app` URL.

GitHub stores the project code and data; Streamlit Community Cloud runs the interactive dashboard. GitHub by itself does not host the running Streamlit dashboard.

### Suggested repository description
`Product optimization and revenue contribution analysis for a specialty coffee retailer using Python, Pandas, Plotly and Streamlit.`

### Submission links
Only submit links after you have created and tested them:
1. GitHub repository URL.
2. Research paper PDF URL (open the PDF in GitHub and copy its URL).
3. Live Streamlit dashboard URL.
4. Project explanation video URL (YouTube Unlisted is suitable).
5. Internship experience/feedback video URL (YouTube Unlisted is suitable).

Do not submit example URLs or links that have not been created.
