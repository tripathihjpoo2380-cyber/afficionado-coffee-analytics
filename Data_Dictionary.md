# Data Dictionary and Data Quality Notes

The original upload was a PDF export of a spreadsheet, not an `.xlsx` workbook. The export contains a transaction sheet followed by a product-description sheet. The rows were extracted and paired in their original row order. The resulting product metadata is consistent within each `product_id` across the extracted records.

| Field | Meaning |
|---|---|
| `transaction_id` | Source transaction identifier |
| `year` | Year recorded in the source |
| `transaction_time` | Time of day recorded in the source (`HH:MM:SS`) |
| `transaction_qty` | Quantity recorded for the transaction line |
| `store_id` | Store identifier |
| `store_location` | Store location name |
| `product_id` | Product identifier |
| `unit_price` | Unit price as recorded; 735 rows are blank/missing |
| `product_category` | Product category |
| `product_type` | Product type |
| `product_detail` | Product detail/name |

## Quality summary
- 149,116 transaction rows.
- 149,116 unique transaction IDs.
- 80 unique product IDs.
- 9 product categories and 29 product types.
- Only year 2025 is represented.
- 3 store locations.
- 735 missing `unit_price` values (0.49% of rows). These are not imputed.
- Revenue is computed as `transaction_qty × unit_price`; rows without a unit price are excluded from revenue totals but remain included in unit counts.
- There is no calendar date field, no cost field, and no explicit currency field.
- Therefore the project analyzes recorded revenue contribution, not profit, gross margin, monthly seasonality, or daily trends.
