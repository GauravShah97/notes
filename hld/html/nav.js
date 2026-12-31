// Page list for the sidebar and previous/next links.
window.COURSE_NAV = {
  title: "High Level Design notes",
  home: "index.html",
  items: [
    { title: "Index", href: "index.html" },
    { group: "Foundations", items: [
      { title: "High-Level Design", href: "foundations/High-Level-Design.html" },
      { title: "Networking Basics", href: "foundations/Networking-Basics.html" },
      { title: "Monolith and Microservices", href: "foundations/Monolith-and-Microservices.html" },
      { title: "Client-Server and Peer to Peer", href: "foundations/Client-Server-and-P2P.html" },
      { title: "CAP Theorem", href: "foundations/CAP-Theorem.html" },
      { title: "Back-of-the-Envelope Estimation", href: "foundations/Back-of-the-Envelope-Estimation.html" }
    ] },
    { group: "Traffic and Scale", items: [
      { title: "From Zero to Millions of Users", href: "traffic/Scaling-to-Millions.html" },
      { title: "Load Balancer", href: "traffic/Load-Balancer.html" },
      { title: "Proxy Server", href: "traffic/Proxy-Server.html" },
      { title: "Content Delivery Network", href: "traffic/Content-Delivery-Network.html" },
      { title: "Consistent Hashing", href: "traffic/Consistent-Hashing.html" },
      { title: "Caching", href: "traffic/Caching.html" },
      { title: "Distributed Caching", href: "traffic/Distributed-Caching.html" }
    ] },
    { group: "Data", items: [
      { title: "Database Replication", href: "data/Database-Replication.html" },
      { title: "Database Scaling", href: "data/Database-Scaling.html" },
      { title: "Shared Database or Database per Service", href: "data/Database-per-Service.html" }
    ] },
    { group: "Reliability and Communication", items: [
      { title: "High Availability", href: "reliability/High-Availability.html" },
      { title: "Rate Limiters", href: "reliability/Rate-Limiters.html" },
      { title: "Idempotent APIs", href: "reliability/Idempotent-APIs.html" },
      { title: "Message Queues", href: "reliability/Message-Queues.html" }
    ] },
    { group: "Microservices", items: [
      { title: "Migrating to Microservices", href: "microservices/Migrating-to-Microservices.html" },
      { title: "CQRS", href: "microservices/CQRS.html" },
      { title: "Distributed Transactions", href: "microservices/Distributed-Transactions.html" }
    ] },
    { group: "Revision", items: [
      { title: "HLD Concepts and AWS Services", href: "revision/Concepts-to-AWS.html" }
    ] }
  ]
};
