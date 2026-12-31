# The Databases subject: card text for index.html, chapter list and index groups. tools/md2html.py reads this.
ORDER = 3
LABEL = "Database notes"
ICON = "DB"
TITLE = "Database Overview"
BLURB = "The main kinds of database: how each stores data, when to use it, when not to and what to watch for."
NAV_TITLE = "Database Overview notes"

SECTIONS = [  # label, md folder, html folder, pages (file, title)
    ("Overview", "Overview", "overview", [
        ("Choosing-a-Database", "Choosing a Database"),
        ("ACID-BASE-and-CAP", "ACID, BASE and CAP"),
    ]),
    ("Relational", "Relational", "relational", [
        ("Relational-Databases", "Relational Databases"),
    ]),
    ("Non-Relational", "Non-Relational", "non-relational", [
        ("Document-Databases", "Document Databases"),
        ("Key-Value-Databases", "Key-Value Databases"),
        ("Wide-Column-Databases", "Wide-Column Databases"),
        ("Graph-Databases", "Graph Databases"),
        ("Search-Engines", "Search Engines"),
    ]),
    ("Specialized", "Specialized", "specialized", [
        ("Time-Series-Databases", "Time-Series Databases"),
        ("Vector-Databases", "Vector Databases"),
        ("Data-Warehouses", "Data Warehouses"),
    ]),
]
PARTS = {"Overview": "Start Here", "Relational": "Database Types"}
