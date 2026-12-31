# Consistent Hashing
A way to spread keys across servers so that adding or removing a server moves only a small part of the keys.

![A hash ring with three servers and keys going clockwise](../../diagrams/consistent-hashing.svg)

# Why it exists
- With ordinary hashing, **hash(key) mod N**, changing N moves most keys to another server.
- For a cache, that means a flood of misses.

# How it works
1. Hash each server (by name or IP) to a position on a **hash ring**, for example 0 to 2³² - 1.
2. Hash each key to a position on the same ring.
3. A key belongs to the **next server clockwise**.
4. If a server goes away, only its keys move, to the next server.

# Virtual nodes
Each physical server is placed at several positions, which evens out the load.

| Server | Positions |
|---|---|
| S1 | 10, 100, 250 |
| S2 | 50, 200, 300 |
| S3 | 150, 400, 500 |

# Practical applications
- Distributed caches, using client libraries for Memcached.
- Databases such as Cassandra.
- Load balancing where the same key should reach the same server.

> Remember: Redis Cluster uses a related but different scheme: 16,384 fixed hash slots.
