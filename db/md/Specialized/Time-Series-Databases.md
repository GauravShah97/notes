# Time-Series Databases
A time-series database stores measurements stamped with time, usually added in order and rarely changed.

![Raw readings being summarized and then deleted over time](../../diagrams/time-series.svg)

# Why it exists
- Data arrives constantly and grows fast, and queries are almost always about a time range.

```
SELECT time_bucket('5 minutes', time) AS slot, avg(cpu)
FROM metrics
WHERE host = 'web-1' AND time > now() - interval '1 hour'
GROUP BY slot
ORDER BY slot;
```

This example uses TimescaleDB.

# What it gives you
- **Compression**: neighbouring values are similar, so they pack tightly.
- **Retention**: old data is removed automatically.
- **Downsampling**: detail is replaced by averages, for example per hour.
- **Time functions**: buckets, rates and moving averages.

# When to use it
- Writes are continuous and append-only.
- You ask about trends, ranges and averages over time.

# When to avoid it
- Records are updated often.
- You need complex relationships between entities.
- Volume is small: an indexed relational table is enough.

# Practical applications
- Server and application monitoring.
- Sensor readings.
- Stock and market prices.

# Design points to know
- **Tags**: labels such as host and region, used to filter.
- **Cardinality**: the number of different tag combinations. Too many (for example a user ID as a tag) hurts many time-series databases.

> Remember: Prometheus, InfluxDB and TimescaleDB are common choices.
