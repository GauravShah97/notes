# Search Engines
A search engine builds an **inverted index**: for every word, a list of the documents that contain it.

![Words pointing to the documents that contain them](../../diagrams/search.svg)

# Why it exists
- A SQL search such as LIKE '%shoe%' usually scans every row and cannot rank by relevance.

```
GET products/_search
{
  "query": {
    "match": { "name": { "query": "runing shoes", "fuzziness": "AUTO" } }
  }
}
```

The spelling mistake is deliberate: fuzziness still finds "running shoes".

# What it gives you
- **Relevance ranking**: best matches first.
- **Text analysis**: matches word forms, such as run and running.
- **Typo tolerance** and autocomplete.
- **Facets**: counts by brand, price or colour.

# When to use it
- Users search free text.
- You filter and rank over many fields.
- You search large volumes of logs.

# When to avoid it
- It would be the only copy of important data.
- You need transactions.
- Every query is a simple lookup by ID.

# Practical applications
- Product and site search.
- Log search, as in the ELK (Elasticsearch, Logstash, Kibana) stack.
- Document and support article search.

# Design points to know
- **Keeping it in step**: feed changes from the main database, often through a queue or CDC (Change Data Capture).
- **Near real time**: new documents become searchable after a short delay, about one second by default.
- **Mapping**: decide whether a field is text (searched by words) or keyword (matched exactly).
- **Reindexing**: many mapping changes require building the index again.

# Related
- HLD: [CQRS](../../../hld/html/microservices/CQRS.md)

> Remember: Treat the search index as a copy you can rebuild.
