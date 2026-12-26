// Page list for the sidebar and previous/next links.
window.COURSE_NAV = {
  title: "API Communication notes",
  home: "index.html",
  items: [
    { title: "Index", href: "index.html" },
    { group: "Overview", items: [
      { title: "Choosing a Pattern", href: "overview/Choosing-a-Pattern.html" }
    ] },
    { group: "Request and Response", items: [
      { title: "SOAP", href: "request-and-response/SOAP.html" },
      { title: "REST", href: "request-and-response/REST.html" },
      { title: "HTTP Status Codes", href: "request-and-response/HTTP-Status-Codes.html" },
      { title: "GraphQL", href: "request-and-response/GraphQL.html" },
      { title: "gRPC", href: "request-and-response/gRPC.html" }
    ] },
    { group: "Asynchronous", items: [
      { title: "Message Queues and Streams", href: "asynchronous/Message-Queues.html" },
      { title: "Webhooks", href: "asynchronous/Webhooks.html" }
    ] },
    { group: "Real Time", items: [
      { title: "WebSockets", href: "real-time/WebSockets.html" },
      { title: "Server-Sent Events", href: "real-time/Server-Sent-Events.html" }
    ] }
  ]
};
