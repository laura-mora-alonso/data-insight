# DataInsight — Power BI project

The source project includes a TMDL semantic model, embedded synthetic data, DAX measures, a PBIR report page with KPI cards, month/category/region charts and region/category slicers. It uses the same 24 records as the web demo and SQLite analysis. No external data source or account is required.

## Open in Power BI Desktop (Windows)
1. Clone the repository or download its ZIP and extract it.
2. Open `power-bi/DataInsight.pbip` in an up-to-date Power BI Desktop installation with the project/PBIR format enabled if prompted.
3. Refresh the semantic model and verify the visuals and slicers.
4. Save as PBIX if a single binary report is needed. The PBIP source is designed for Git; do not rename a ZIP as PBIX.

## Reconciliation
Unfiltered expected values from the CSV: revenue €66890, gross profit €36565, units 561, margin 54.66%. `python power-bi/validate_project.py` checks the source data and report references; it does not run the DAX engine. The file definitions are authored against Microsoft's published PBIP/PBIR/TMDL formats. Power BI Desktop rendering and DAX evaluation still need to be verified on Windows.

If a report file cannot open in a particular Desktop version, recreate the semantic model from `Sales.pq` in a blank query named Sales, add the four measures from `measures.dax`, and use the visual definitions as the layout specification. No claims of a published Fabric report or completed Desktop rendering are made.
