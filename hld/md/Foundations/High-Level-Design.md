# High-Level Design (HLD)
**High-Level Design (HLD)** describes the whole system and how its parts interact. It is a phase of the SDLC (Software Development Life Cycle), followed by [Low-Level Design](../../../lld/html/foundations/Low-Level-Design.md).

![Requirements leading to high-level design, then low-level design, then code](../../diagrams/hld-lld.svg)

# Why it exists
- Large decisions are agreed before code is written, when they are cheap to change.
- Every team sees the same picture of the system.

# Comparison
| Feature | HLD | LLD |
|---|---|---|
| **Focus** | System architecture and major components | Modules, classes and functions |
| **Detail** | Broad and abstract | Detailed and specific |
| **Audience** | Architects, managers, clients | Developers, testers |
| **Output** | Diagrams, module descriptions, tech stack | Class diagrams, database schema, algorithms |

# What HLD covers
- **System architecture**: the overall structure of components and modules.
- **Module breakdown**: the major functional units and their responsibilities.
- **Technology stack**: languages, frameworks, databases and APIs.
- **Data flow**: how data moves between components and external systems.
- **Security**: authentication, encryption and access control.
- **Performance and scalability**: growth, load balancing and fault tolerance.

# Deliverables
- System architecture diagram
- Component diagram
- Data flow diagram (DFD)
- Use case diagram
- Technology stack specification

# Example: an online shop at HLD level
- **Frontend**: React.
- **Backend**: Node.js with Express.
- **Database**: PostgreSQL for relational data, Redis for caching.
- **Authentication**: OAuth 2.0 and JWT (JSON Web Token).
- **Payments**: Stripe or PayPal.
- **Services**: user, product, order and payment.
- **Communication**: REST or GraphQL.

> Remember: HLD says what the pieces are. LLD says how each piece works.
