# Data Warehouses
A data warehouse collects data from many systems for analysis. It usually stores data **by column**.

![Several source databases loading into a warehouse used for reports](../../diagrams/warehouse.svg)

# Why it exists
- Large reports would slow down the live database.
- A report reads a few columns of millions of rows, so reading only those columns is far faster.

# OLTP and OLAP
| | OLTP (Online Transaction Processing) | OLAP (Online Analytical Processing) |
|---|---|---|
| Work | Many small reads and writes | Few large queries |
| Data | Current | Years of history |
| Storage | By row | By column |
| Example | Place an order | Sales by region for three years |

```
SELECT region, SUM(amount)
FROM sales
WHERE sold_on >= '2026-01-01'
GROUP BY region;
```

# When to use it
- Reporting and dashboards over large history.
- Combining data from several systems.

# When to avoid it
- Serving live application requests.
- Frequent single-row updates.

# Practical applications
- Business intelligence.
- Sales, finance and product analysis.

# Design points to know
- **ETL and ELT**: Extract, Transform, Load, or load first and transform inside the warehouse.
- **Star schema**: a central fact table (sales) with dimension tables (product, date, shop).
- **Partitioning**: split by date so queries skip what they do not need.
- **Cost**: some services charge by data scanned, so select only the columns you need.
- **Data lake**: cheap storage for raw files of any shape, often loaded into the warehouse later.

> Remember: Redshift, Snowflake and BigQuery are warehouses. They use SQL, but they are built for analysis, not for running your application.
