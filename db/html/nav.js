// Page list for the sidebar and previous/next links.
window.COURSE_NAV = {
  title: "Database Overview notes",
  home: "index.html",
  items: [
    { title: "Index", href: "index.html" },
    { group: "Overview", items: [
      { title: "Choosing a Database", href: "overview/Choosing-a-Database.html" },
      { title: "ACID, BASE and CAP", href: "overview/ACID-BASE-and-CAP.html" }
    ] },
    { group: "Relational", items: [
      { title: "Relational Databases", href: "relational/Relational-Databases.html" }
    ] },
    { group: "Non-Relational", items: [
      { title: "Document Databases", href: "non-relational/Document-Databases.html" },
      { title: "Key-Value Databases", href: "non-relational/Key-Value-Databases.html" },
      { title: "Wide-Column Databases", href: "non-relational/Wide-Column-Databases.html" },
      { title: "Graph Databases", href: "non-relational/Graph-Databases.html" },
      { title: "Search Engines", href: "non-relational/Search-Engines.html" }
    ] },
    { group: "Specialized", items: [
      { title: "Time-Series Databases", href: "specialized/Time-Series-Databases.html" },
      { title: "Vector Databases", href: "specialized/Vector-Databases.html" },
      { title: "Data Warehouses", href: "specialized/Data-Warehouses.html" }
    ] }
  ]
};
