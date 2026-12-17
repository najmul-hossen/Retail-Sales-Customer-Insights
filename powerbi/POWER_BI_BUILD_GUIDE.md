# Build the report in Power BI Desktop

1. Open Power BI Desktop.
2. Select **Get Data → Text/CSV** and import `data/retail_sales.csv` (generate it first).
3. Confirm `order_date` is Date type; numeric fields should be Decimal Number or Whole Number.
4. Create the DAX measures from `DAX_measures.txt`.
5. Add Card visuals for Total Revenue, Total Orders, Unique Customers, Average Order Value and Units Sold.
6. Add a Line chart: `order_date` (Month) on X-axis and Total Revenue on Y-axis.
7. Add Bar charts: `category`, `region` and `sales_channel` against Total Revenue.
8. Add slicers for `order_date`, `region`, `category` and `sales_channel`.
9. Save as `Retail_Sales_Customer_Insights.pbix`.

A native .pbix file must be saved from Power BI Desktop. This repository includes the prepared data generator, measures and layout instructions, not a prebuilt PBIX file.
