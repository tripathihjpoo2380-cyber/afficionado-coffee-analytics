# Source Extraction Notes

- Uploaded source: `Afficionado Coffee Roasters.xlsx - Transactions.pdf`.
- The file is a 5,848-page PDF export, not a native Excel workbook.
- The first 2,924 pages contain transaction rows.
- The following 2,924 pages contain the product category, product type and product detail sheet.
- 149,116 transaction rows and 149,116 product metadata rows were extracted and paired by their original row order.
- Validation: each of the 80 product IDs maps consistently to one product category, one product type and one product detail in the extracted dataset.
- The extracted dataset is saved as `transactions.csv`.

This is an extraction of the supplied PDF. If the original `.xlsx` workbook becomes available later, it is preferable to validate the extracted CSV against the native workbook.
