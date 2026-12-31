# The Relational Databases (SQL) subject: card text for index.html, chapter list and index groups. tools/md2html.py reads this.
ORDER = 4
LABEL = "Database notes"
ICON = "SQL"
TITLE = "Relational Databases (SQL)"
BLURB = "For MySQL, PostgreSQL and Oracle: tables, keys, SQL commands, joins, queries, transactions, normalization, views, isolation levels, indexes and query optimization."
NAV_TITLE = "Relational Databases notes"

SECTIONS = [  # label, md folder, html folder, pages (file, title)
    ("Fundamentals", "Fundamentals", "fundamentals", [
        ("SQL-Basics", "SQL Basics"),
        ("Writing-Queries", "Writing Queries"),
        ("Keys", "Keys"),
        ("Normalization", "Normalization and Denormalization"),
        ("Views", "Views"),
        ("Isolation-Levels", "Isolation Levels"),
    ]),
    ("Performance", "Performance", "performance", [
        ("Indexes", "Indexes"),
        ("Query-Optimization", "Optimizing Queries"),
    ]),
    ("Differences", "Differences", "differences", [
        ("MySQL-PostgreSQL-Oracle", "MySQL vs PostgreSQL vs Oracle"),
    ]),
]
PARTS = {"Fundamentals": "SQL"}
