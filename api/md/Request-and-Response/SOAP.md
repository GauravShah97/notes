# SOAP
SOAP (Simple Object Access Protocol) is a protocol for exchanging XML (Extensible Markup Language) messages between systems, with strict rules for how each message is built.

![A SOAP request and response](../../diagrams/soap.svg)

# Why it exists
- Systems written in different languages needed one standard, formal way to call each other.
- Large organisations wanted a written contract, plus security and reliability rules that everyone follows.

# How it works
- **Envelope**: the outer XML element of every message.
- **Header**: optional extra information, such as security tokens.
- **Body**: the actual request or response.
- **Fault**: the standard way to report an error, placed in the body.
- **WSDL** (Web Services Description Language): an XML contract that lists the operations, their inputs and outputs, and the address.
- It usually runs over HTTP (Hypertext Transfer Protocol) with POST, but it can also use other transports, such as SMTP (Simple Mail Transfer Protocol) or JMS (Java Message Service).

```
POST /AccountService
Content-Type: text/xml

<soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/">
  <soap:Body>
    <GetBalance>
      <AccountId>42</AccountId>
    </GetBalance>
  </soap:Body>
</soap:Envelope>
```

# Advantages
- **Strict contract**: client code can be generated from the WSDL, and mistakes are caught early.
- **Message-level security**: WS-Security can sign and encrypt parts of a message, even across intermediaries.
- **Standards**: there are agreed extensions for reliability and transactions (the WS-* family).
- **Transport independent**: it is not tied to HTTP.

# Disadvantages
- **Verbose**: XML messages are large and slower to parse.
- **Complex**: it needs libraries and tooling to work with comfortably.
- **Poor caching**: calls are usually POST, so normal HTTP caching does not help.
- **Rigid**: changing the contract can break existing clients.

# Practical applications
- Banking and payment networks.
- Insurance, healthcare and government systems.
- Older enterprise software, such as ERP (Enterprise Resource Planning) and CRM (Customer Relationship Management) integrations.

# When to use it
- **Use**: the other system only offers SOAP, or a formal contract or standard requires it.
- **Avoid**: you are designing a new public or mobile API (Application Programming Interface).

> Remember: SOAP is a protocol with a strict envelope. REST (Representational State Transfer) is a style.
