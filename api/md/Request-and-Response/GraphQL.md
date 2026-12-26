# GraphQL
GraphQL is a query language for APIs (Application Programming Interfaces): the client asks for exactly the fields it needs from a typed schema. Facebook created it in 2012 and open sourced it in 2015.

![One GraphQL query gathering data from several services](../../diagrams/graphql.svg)

# Why it exists
- Facebook's mobile apps needed a lot of connected data without many wasteful calls.
- Different screens and devices need different shapes of the same data.

# How it works
- **Schema**: defines every type and field the server offers.
- **Query**: reads data.
- **Mutation**: changes data.
- **Subscription**: receives live updates, often over WebSockets.
- **Resolver**: the server function that fetches the value of a field.
- There is usually one endpoint, such as `/graphql`.

```
query {
  user(id: 42) {
    name
    orders { total }
  }
}

{
  "data": {
    "user": { "name": "Asha", "orders": [ { "total": 450 }, { "total": 120 } ] }
  }
}
```

# Advantages
- **No over-fetching**: only the requested fields are returned.
- **Fewer round trips**: related data comes back in one request.
- **Strong typing**: tools can validate queries and generate client code.
- **Easier evolution**: add new fields and deprecate old ones without a new version.

# Disadvantages
- **N+1 problem**: fetching a list and then one related item per row causes many database queries. Batching (DataLoader) solves it.
- **Harder caching**: requests are usually POSTs to one URL (Uniform Resource Locator).
- **Expensive queries**: limit query depth and complexity.
- **Errors look like success**: many servers return 200 with an `errors` list.

# Practical applications
- Apps with web, iOS and Android clients.
- A single layer in front of many microservices.
- Dashboards that combine data from several sources.

# When to use it
- **Use**: several clients need different views of connected data.
- **Avoid**: the API is a simple CRUD (Create, Read, Update, Delete) service, or HTTP (Hypertext Transfer Protocol) caching matters a lot.

> Remember: The client chooses the fields, but only from what the schema defines.
