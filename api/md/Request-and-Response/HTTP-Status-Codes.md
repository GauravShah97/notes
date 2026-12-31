# HTTP Status Codes
Every HTTP (Hypertext Transfer Protocol) response carries a three digit status code. HTTPS (Hypertext Transfer Protocol Secure) uses the same codes, because it is HTTP over an encrypted connection.

| Class | Meaning |
|---|---|
| 1xx | Informational: the request was received, carry on. |
| 2xx | Success: the request worked. |
| 3xx | Redirection: more action is needed, usually at another address. |
| 4xx | Client error: the caller did something wrong. |
| 5xx | Server error: the server failed to handle a valid request. |

# Which success code to return
| You did this | Return | Notes |
|---|---|---|
| Read a resource (GET) | 200 OK | An empty list is still 200, not 404. |
| Created a resource (POST) | 201 Created | Add a `Location` header with the new URL (Uniform Resource Locator). |
| Accepted work that will finish later | 202 Accepted | Give the caller a way to check the status. |
| Updated and returned the result (PUT, PATCH) | 200 OK | The body holds the new version. |
| Updated or deleted with nothing to return | 204 No Content | The response must have no body. |
| Returned part of a file | 206 Partial Content | For resumable downloads and video. |

# 1xx Informational
| Code | Name | Meaning |
|---|---|---|
| 100 | Continue | The headers are fine, send the body. |
| 101 | Switching Protocols | Changing protocol, for example to WebSocket. |
| 102 | Processing | Still working (WebDAV, Web Distributed Authoring and Versioning). Deprecated. |
| 103 | Early Hints | Headers sent early so the browser can start loading files. |

# 2xx Success
| Code | Name | Meaning |
|---|---|---|
| 200 | OK | The request succeeded. |
| 201 | Created | A new resource was created. |
| 202 | Accepted | Received, but processing is not finished. |
| 203 | Non-Authoritative Information | The response was modified on the way by a proxy. |
| 204 | No Content | Success, with no body. |
| 205 | Reset Content | Success, the client should clear the form or view. |
| 206 | Partial Content | Only the requested range is returned. |
| 207 | Multi-Status | Several results in one response (WebDAV). |
| 208 | Already Reported | Items already listed are not repeated (WebDAV). |
| 226 | IM Used | The response holds only the changes (IM means instance manipulation). |

# 3xx Redirection
| Code | Name | Meaning |
|---|---|---|
| 300 | Multiple Choices | Several versions are available. |
| 301 | Moved Permanently | New permanent address. The method may change to GET. |
| 302 | Found | Temporary redirect. The method may change to GET. |
| 303 | See Other | Fetch the result from another address with GET. |
| 304 | Not Modified | Your cached copy is still good. |
| 305 | Use Proxy | Deprecated. |
| 306 | (Unused) | Reserved. |
| 307 | Temporary Redirect | Temporary, and the method must not change. |
| 308 | Permanent Redirect | Permanent, and the method must not change. |

# 4xx Client errors
| Code | Name | Meaning |
|---|---|---|
| 400 | Bad Request | The request is malformed or invalid. |
| 401 | Unauthorized | Not authenticated: log in or send a valid token. |
| 402 | Payment Required | Reserved, used by some APIs (Application Programming Interfaces) for billing. |
| 403 | Forbidden | Authenticated or not, you are not allowed to do this. |
| 404 | Not Found | No such resource. |
| 405 | Method Not Allowed | The URL exists but not for this method. |
| 406 | Not Acceptable | Cannot produce a format the client accepts. |
| 407 | Proxy Authentication Required | Authenticate with the proxy first. |
| 408 | Request Timeout | The client took too long to send the request. |
| 409 | Conflict | Clashes with the current state, such as a duplicate email. |
| 410 | Gone | Removed on purpose and not coming back. |
| 411 | Length Required | The `Content-Length` header is missing. |
| 412 | Precondition Failed | A condition such as `If-Match` was not met. |
| 413 | Content Too Large | The body is too big. |
| 414 | URI Too Long | The URI (Uniform Resource Identifier) is too long. |
| 415 | Unsupported Media Type | The body format is not supported. |
| 416 | Range Not Satisfiable | The requested range does not exist. |
| 417 | Expectation Failed | The `Expect` header cannot be met. |
| 418 | I'm a teapot | An April Fools joke, now reserved. |
| 421 | Misdirected Request | Sent to a server that cannot answer for this address. |
| 422 | Unprocessable Content | Well formed, but fails the rules, such as a negative age. |
| 423 | Locked | The resource is locked (WebDAV). |
| 424 | Failed Dependency | An earlier action it relied on failed (WebDAV). |
| 425 | Too Early | Refused because the request might be replayed. |
| 426 | Upgrade Required | Switch to a newer protocol. |
| 428 | Precondition Required | The request must be conditional, to avoid lost updates. |
| 429 | Too Many Requests | Rate limit reached. Send `Retry-After`. |
| 431 | Request Header Fields Too Large | The headers are too big. |
| 451 | Unavailable For Legal Reasons | Blocked for legal reasons. |

# 5xx Server errors
| Code | Name | Meaning |
|---|---|---|
| 500 | Internal Server Error | Something unexpected failed. |
| 501 | Not Implemented | The server does not support this functionality. |
| 502 | Bad Gateway | A gateway got an invalid response from the server behind it. |
| 503 | Service Unavailable | Temporarily overloaded or down for maintenance. |
| 504 | Gateway Timeout | A gateway got no response in time. |
| 505 | HTTP Version Not Supported | The HTTP version is not supported. |
| 506 | Variant Also Negotiates | A content negotiation setup error. |
| 507 | Insufficient Storage | Not enough space to complete the request (WebDAV). |
| 508 | Loop Detected | An endless loop was found (WebDAV). |
| 510 | Not Extended | Obsolete. |
| 511 | Network Authentication Required | Log in to the network first, such as hotel Wi-Fi. |

> Note: Some products add their own codes, such as 499 in nginx (the client closed the connection) and 520 to 526 in Cloudflare. They are not part of the standard.

# Commonly confused pairs
| Pair | Difference |
|---|---|
| 401 vs 403 | 401: I do not know who you are. 403: I will not let you do this. |
| 400 vs 422 | 400: I cannot read the request. 422: I read it, but the values are not acceptable. |
| 404 vs 410 | 404: not found. 410: it was here and is permanently gone. |
| 409 vs 412 | 409: clashes with the current state. 412: a condition you sent was false. |
| 301 vs 308 | Both permanent. Only 308 guarantees a POST stays a POST. |
| 302 vs 307 | Both temporary. Only 307 guarantees the method stays the same. |
| 502 vs 503 vs 504 | Bad answer from upstream, not able to serve now, no answer from upstream in time. |

# What to say in an interview
- **Never return 200 for a failure**: clients, caches and monitoring rely on the code.
- **Retries**: 408, 429, 502, 503 and 504 are often safe to retry with backoff, if the operation is idempotent.
- **Hiding resources**: you may return 404 instead of 403 so outsiders cannot tell the resource exists.
- **Error body**: send a consistent structure, such as Problem Details (RFC 9457, RFC means Request for Comments).

# Related
- HLD: [Rate Limiters](../../../hld/html/reliability/Rate-Limiters.md)
- HLD: [Idempotent APIs](../../../hld/html/reliability/Idempotent-APIs.md)
