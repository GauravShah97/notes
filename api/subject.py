# The API Communication subject: card text for index.html, chapter list and index groups. tools/md2html.py reads this.
ORDER = 2
LABEL = "API notes"
ICON = "API"
TITLE = "API Communication"
BLURB = "The eight common ways services talk to each other: how each works, its trade-offs and where to use it."
NAV_TITLE = "API Communication notes"

SECTIONS = [  # label, md folder, html folder, pages (file, title)
    ("Overview", "Overview", "overview", [
        ("Choosing-a-Pattern", "Choosing a Pattern"),
    ]),
    ("Request and Response", "Request-and-Response", "request-and-response", [
        ("SOAP", "SOAP"),
        ("REST", "REST"),
        ("HTTP-Status-Codes", "HTTP Status Codes"),
        ("GraphQL", "GraphQL"),
        ("gRPC", "gRPC"),
    ]),
    ("Asynchronous", "Asynchronous", "asynchronous", [
        ("Message-Queues", "Message Queues and Streams"),
        ("Webhooks", "Webhooks"),
    ]),
    ("Real Time", "Real-Time", "real-time", [
        ("WebSockets", "WebSockets"),
        ("Server-Sent-Events", "Server-Sent Events"),
    ]),
]
PARTS = {"Overview": "Start Here", "Request and Response": "Patterns"}
