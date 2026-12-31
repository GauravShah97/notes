# Back-of-the-Envelope Estimation
A rough, quick calculation to find the scale of a system, using simple assumptions and basic math.

![Users leading to requests, storage, memory and servers](../../diagrams/estimation.svg)

# Why it exists
- It shows the number of servers, the RAM and the storage needed.
- It tells you early which trade-offs matter.

# Numbers to work with
| Zeros | Number | Storage |
|---|---|---|
| 3 | Thousand | KB |
| 6 | Million | MB |
| 9 | Billion | GB |
| 12 | Trillion | TB |
| 15 | Quadrillion | PB |

| Item | Assumed size |
|---|---|
| Character | 2 bytes |
| Int | 4 bytes |
| Long, double | 8 bytes |
| Image | 300 KB |

# Traffic
| Step | Example |
|---|---|
| Total users | 1 billion |
| DAU (Daily Active Users), 25% | 250 million |
| Queries per user per day | 5 reads and 2 posts = 7 |
| Queries per day | 250 million × 7 = 1,750 million |
| Queries per second (a day is about 100,000 seconds) | about **18,000** |

# Storage
| Step | Example |
|---|---|
| Status updates: 2 per user, about 500 bytes each | 250 million × 1 KB = 250 GB a day |
| Images: 10% of users upload one | 25 million × 300 KB = about 8 TB a day |
| Total per day | about 8.25 TB |
| Kept for 5 years (about 2,000 days) | about **17 PB** |

# RAM
| Step | Example |
|---|---|
| Cache the last 5 posts per daily user | 5 × 500 bytes = 2,500 bytes |
| All daily users | 250 million × 2,500 bytes = about **700 GB** |
| 70 GB per machine | 10 cache nodes |

# Database servers
| Step | Example |
|---|---|
| Time per request | 0.5 seconds |
| Threads per server | 50 |
| Requests per second per server | 50 ÷ 0.5 = **100** |
| Servers for 18,000 per second | 18,000 ÷ 100 = about **180** |

# Design points to know
- **Round hard**: the goal is the order of magnitude.
- **State assumptions**: say them aloud in an interview.
- **Peak load**: real traffic has peaks, often 2 to 3 times the average.

> Remember: Users, then requests per second, then storage, then memory, then servers.
