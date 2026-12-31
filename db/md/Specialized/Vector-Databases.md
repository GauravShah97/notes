# Vector Databases
An **embedding** is a list of numbers, made by a machine learning model, that represents the meaning of text, an image or audio. A vector database finds the embeddings closest to a given one.

![A question being turned into a vector and matched to near documents](../../diagrams/vector.svg)

# Why it exists
- Keyword search misses matches that use different words: "cannot sign in" and "login failure".

```
SELECT title
FROM documents
ORDER BY embedding <=> $1
LIMIT 5;
```

This uses pgvector: $1 is the question's embedding and <=> is cosine distance.

# When to use it
- Search by meaning rather than exact words.
- Finding similar items.
- RAG (Retrieval-Augmented Generation): find relevant passages and give them to an LLM (Large Language Model).

# When to avoid it
- You need exact matches, such as an order number.
- A keyword search already works well.

# Practical applications
- Chatbots that answer from company documents.
- Similar product and image search.
- Duplicate detection.

# Design points to know
- **Approximate search**: indexes such as HNSW (Hierarchical Navigable Small World) trade a little accuracy for much more speed.
- **Chunking**: long documents are split into passages before embedding.
- **Same model**: questions and documents must be embedded by the same model. Changing it means embedding everything again.
- **Filtering**: restrict by metadata, such as which user may see a document.
- **Hybrid search**: combine keyword and vector results.

> Remember: If you already run PostgreSQL, try pgvector before adding another database.
