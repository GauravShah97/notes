# The Low Level Design subject: card text for index.html, chapter list and index groups. tools/md2html.py reads this.
ORDER = 6
LABEL = "System Design notes"
ICON = "LLD"
TITLE = "Low Level Design"
BLURB = "SOLID principles and the strategy, observer, factory and decorator patterns, with Java examples."
NAV_TITLE = "Low Level Design notes"

SECTIONS = [  # label, md folder, html folder, pages (file, title)
    ("Foundations", "Foundations", "foundations", [("Low-Level-Design", "Low-Level Design")]),
    ("Principles", "Principles", "principles", [("SOLID-Principles", "SOLID Principles")]),
    ("Behavioral Patterns", "Behavioral", "behavioral", [("Strategy-Pattern", "Strategy Pattern"), ("Observer-Pattern", "Observer Pattern")]),
    ("Creational Patterns", "Creational", "creational", [("Factory-Patterns", "Factory Patterns")]),
    ("Structural Patterns", "Structural", "structural", [("Decorator-Pattern", "Decorator Pattern")]),
]
PARTS = {"Foundations": "Low Level Design"}
