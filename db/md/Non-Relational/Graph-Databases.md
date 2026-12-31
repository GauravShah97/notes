# Graph Databases
A graph database stores **nodes** (things) and **relationships** (connections between them). Both can have properties.

![People, a device and accounts connected in a graph](../../diagrams/graph.svg)

# Why it exists
- Following several levels of connections needs repeated joins in SQL, which get slow and hard to write. A graph database follows stored links directly.

```
MATCH (me:Person {name: "Asha"})-[:FRIEND]->()-[:FRIEND]->(other)
WHERE other <> me AND NOT EXISTS { (me)-[:FRIEND]->(other) }
RETURN DISTINCT other.name;
```

This Cypher query (the Neo4j query language) finds friends of friends.

# When to use it
- The relationships are the question.
- Paths have many steps, or an unknown number of them.
- New kinds of connection appear often.

# When to avoid it
- Data has few or simple relationships.
- Most work is totals over all records.
- Very large write volume that must be split across many servers.

# Practical applications
- Fraud detection: accounts sharing a device or card.
- Recommendations: people who bought this also bought that.
- Social networks.
- Access control and dependency maps.

# Design points to know
- **Direction and type**: each relationship has both, such as FRIEND or OWNS.
- **Starting node**: index the property used to find where the traversal begins.
- **Supernode**: a node with millions of links slows queries through it.

> Remember: One level of friends is easy in SQL. Choose a graph when you keep asking about three or more levels.
