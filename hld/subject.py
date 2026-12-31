# The High Level Design subject: card text for index.html, chapter list and index groups. tools/md2html.py reads this.
ORDER = 5
LABEL = "System Design notes"
ICON = "HLD"
TITLE = "High Level Design"
BLURB = "Architecture, estimation, load balancing, caching, scaling, reliability and microservice patterns."
NAV_TITLE = "High Level Design notes"

SECTIONS = [  # label, md folder, html folder, pages (file, title)
    ("Foundations", "Foundations", "foundations", [
        ("High-Level-Design", "High-Level Design"),
        ("Networking-Basics", "Networking Basics"),
        ("Monolith-and-Microservices", "Monolith and Microservices"),
        ("Client-Server-and-P2P", "Client-Server and Peer to Peer"),
        ("CAP-Theorem", "CAP Theorem"),
        ("Back-of-the-Envelope-Estimation", "Back-of-the-Envelope Estimation"),
    ]),
    ("Traffic and Scale", "Traffic", "traffic", [
        ("Scaling-to-Millions", "From Zero to Millions of Users"),
        ("Load-Balancer", "Load Balancer"),
        ("Proxy-Server", "Proxy Server"),
        ("Content-Delivery-Network", "Content Delivery Network"),
        ("Consistent-Hashing", "Consistent Hashing"),
        ("Caching", "Caching"),
        ("Distributed-Caching", "Distributed Caching"),
    ]),
    ("Data", "Data", "data", [
        ("Database-Replication", "Database Replication"),
        ("Database-Scaling", "Database Scaling"),
        ("Database-per-Service", "Shared Database or Database per Service"),
    ]),
    ("Reliability and Communication", "Reliability", "reliability", [
        ("High-Availability", "High Availability"),
        ("Rate-Limiters", "Rate Limiters"),
        ("Idempotent-APIs", "Idempotent APIs"),
        ("Message-Queues", "Message Queues"),
    ]),
    ("Microservices", "Microservices", "microservices", [
        ("Migrating-to-Microservices", "Migrating to Microservices"),
        ("CQRS", "CQRS"),
        ("Distributed-Transactions", "Distributed Transactions"),
    ]),
    ("Revision", "Revision", "revision", [
        ("Concepts-to-AWS", "HLD Concepts and AWS Services"),
    ]),
]
PARTS = {"Foundations": "High Level Design"}
