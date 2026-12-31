# Document Databases
A document database stores each record as a JSON-like document. Documents in the same collection may have different fields.

![One document holding an order with its items](../../diagrams/document.svg)

# Why it exists
- An object in code can be saved as it is, without splitting it into many tables.
- The shape can change without altering every existing record.

```
{
  "_id": 901,
  "customer": { "id": 42, "name": "Asha" },
  "items": [
    { "sku": "PEN", "qty": 10 },
    { "sku": "BOOK", "qty": 1 }
  ],
  "status": "PAID"
}
```

# Embed or reference
| Choice | Use when | Example |
|---|---|---|
| Embed (nest inside) | Read together, and the list stays small. | Items inside an order |
| Reference (store the ID) | Shared by many, or grows without limit. | Comments on a popular post |

# When to use it
- Records are read and written as a whole.
- Fields differ between records.
- The model is still changing quickly.

# When to avoid it
- Data is highly connected and needs many joins.
- Most operations update several documents together.
- Reports must combine many collections.

# Practical applications
- Product catalogues, where a laptop and a shirt have different attributes.
- Content management, such as articles and pages.
- User profiles and preferences.

# Design points to know
- **Design for queries**: shape documents around how the screen reads them.
- **Duplication**: copying a customer name into orders is normal, but you must decide whether copies are updated.
- **Atomic writes**: a change to one document is atomic. MongoDB also has multi-document transactions, at a higher cost.
- **Size limit**: a MongoDB document can be at most 16 MiB (about 16.8 million bytes).
- **Indexes and shard key**: still needed, and a poor shard key overloads one node.

> Remember: Flexible schema does not mean no schema. The rules move into your code or into validation rules.
