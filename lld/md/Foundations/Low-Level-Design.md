# Low-Level Design (LLD)
**Low-Level Design (LLD)** describes how each part of a system is built inside. It is a phase of the SDLC (Software Development Life Cycle) that follows [High-Level Design](../../../hld/html/foundations/High-Level-Design.md).

![Requirements leading to high-level design, then low-level design, then code](../../diagrams/hld-lld.svg)

# Why it exists
- Developers and testers get enough detail to build and test each module.
- Design problems are found before they are written into code.

# Comparison
| Feature | HLD | LLD |
|---|---|---|
| **Focus** | System architecture and major components | Modules, classes and functions |
| **Detail** | Broad and abstract | Detailed and specific |
| **Audience** | Architects, managers, clients | Developers, testers |
| **Output** | Diagrams, module descriptions, tech stack | Class diagrams, database schema, algorithms |

# What LLD covers
- **Class design**: classes, objects, methods and attributes.
- **Database schema**: tables, relationships, keys and constraints.
- **Functions and algorithms**: how they work and interact.
- **API design**: endpoints, requests, responses and parameters.
- **State management**: data flow, caching and session handling.

# Deliverables
- Class diagrams
- Sequence diagrams
- ER (Entity-Relationship) diagrams
- Pseudocode and algorithms
- API documentation

# Related
- API: [Choosing a Pattern](../../../api/html/overview/Choosing-a-Pattern.md)
- API: [REST](../../../api/html/request-and-response/REST.md)
- SQL: [Keys](../../../sql/html/fundamentals/Keys.md)
- SQL: [Normalization and Denormalization](../../../sql/html/fundamentals/Normalization.md)

> Remember: HLD says what the pieces are. LLD says how each piece works.
