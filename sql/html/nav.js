// Page list for the sidebar and previous/next links.
window.COURSE_NAV = {
  title: "Relational Databases notes",
  home: "index.html",
  items: [
    { title: "Index", href: "index.html" },
    { group: "Fundamentals", items: [
      { title: "SQL Basics", href: "fundamentals/SQL-Basics.html" },
      { title: "Writing Queries", href: "fundamentals/Writing-Queries.html" },
      { title: "Keys", href: "fundamentals/Keys.html" },
      { title: "Normalization and Denormalization", href: "fundamentals/Normalization.html" },
      { title: "Views", href: "fundamentals/Views.html" },
      { title: "Isolation Levels", href: "fundamentals/Isolation-Levels.html" }
    ] },
    { group: "Performance", items: [
      { title: "Indexes", href: "performance/Indexes.html" },
      { title: "Optimizing Queries", href: "performance/Query-Optimization.html" }
    ] },
    { group: "Differences", items: [
      { title: "MySQL vs PostgreSQL vs Oracle", href: "differences/MySQL-PostgreSQL-Oracle.html" }
    ] }
  ]
};
