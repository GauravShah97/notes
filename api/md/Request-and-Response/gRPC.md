# gRPC
gRPC (gRPC Remote Procedure Calls) is a framework for calling a function on another server as if it were local. It uses Protocol Buffers (Protobuf, a compact binary format) over HTTP/2. Google open sourced it in 2015.

![A gRPC call through generated client and server code](../../diagrams/grpc.svg)

# Why it exists
- Text formats such as JSON (JavaScript Object Notation) are wasteful when services call each other very often.
- Teams using different languages need one contract that generates code for all of them.

# How it works
- You describe services and messages in a `.proto` file.
- The compiler generates client and server code.
- The client calls a method, and the library handles encoding and the network.

```
syntax = "proto3";

service UserService {
  rpc GetUser (GetUserRequest) returns (User);
}

message GetUserRequest { int64 id = 1; }
message User {
  int64 id = 1;
  string name = 2;
}
```

# Call types
| Type | Client sends | Server sends | Example |
|---|---|---|---|
| Unary | One | One | Get a user |
| Server streaming | One | Many | Download a large result |
| Client streaming | Many | One | Upload sensor readings |
| Bidirectional streaming | Many | Many | Live chat between services |

# Advantages
- **Fast**: small binary messages, and many calls share one connection.
- **Strict contract**: types are checked, and code is generated.
- **Streaming**: built in, in both directions.
- **Deadlines**: a caller can set a time limit that is passed down the chain.

# Disadvantages
- **Not human readable**: you need tools such as grpcurl to inspect calls.
- **Browser support**: browsers need gRPC-Web and a translating proxy.
- **Load balancing**: connections are long lived, so you need a balancer that works per request (layer 7).
- **Coupling**: both sides must share the `.proto` files.

# Practical applications
- Communication between microservices.
- Low latency and high volume systems.
- Mobile to backend communication where bandwidth is limited.

# When to use it
- **Use**: you control both ends and performance matters.
- **Avoid**: the API (Application Programming Interface) is public and must be easy to try from a browser.

# Related
- HLD: [Networking Basics](../../../hld/html/foundations/Networking-Basics.md)

> Careful: Never reuse or change a field number in a `.proto` file. Old clients will read the data wrongly.
