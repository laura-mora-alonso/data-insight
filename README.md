# DataInsight

A sales analytics project using synthetic transaction data, JavaScript, Python and SQL. The interactive dashboard filters by region and category, recalculates revenue, gross profit, volume and margin, and exports the filtered data to CSV. No external dependencies or credentials are required.

## Run
`python -m http.server 8000` and visit http://localhost:8000. Run `npm test` with Node.js 20+ for the aggregation tests. Run `python analysis.py --region Centro` for an independent SQLite analysis of the same CSV data. The [Power BI source project](power-bi/DataInsight.pbip) includes a TMDL model and PBIR report definition. See [opening and verification instructions](power-bi/README.md). Desktop rendering is not yet verified.

## Data and design
All records are fictional. Revenue = units × selling price; gross profit = units × (price − cost); margin = gross profit / revenue × 100. The browser and SQL pipeline use the same synthetic source values. This is a portfolio prototype, not a financial reporting product.
