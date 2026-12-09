---
title: "OPC UA Protocol Security & Analysis"
linkTitle: "06. OPC UA"
weight: 60
description: "10-part technical guide to OPC Unified Architecture (IEC 62541, port 4840/TCP): Client-Server/PubSub model, X.509 mutual auth, SecurityPolicies (SignAndEncrypt), common misconfigurations, Wireshark inspection, and monitoring."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "opc-ua"
  - "iec-62541"
  - "industrial-protocols"
  - "cryptography"
---

## 1. Protocol Overview

**OPC UA (OPC Unified Architecture)**, standardized as **IEC 62541** by the OPC Foundation, is the modern, cross-platform, vendor-independent industrial interoperability standard replacing legacy Windows-only **OPC Classic (DCOM/RPC)**. Crucially, OPC UA was **designed from the ground up with built-in cryptographic security**—though insecure default deployments frequently disable it!

## 2. Typical Industrial Use Cases

- Secure data exchange between **PLCs (S7-1500, Beckhoff, B&R), SCADA servers, HMIs, Historians, and Level 3/3.5 MES platforms** across discrete manufacturing, pharma, energy, and Industry 4.0 integrations.

## 3. Architecture and Communication Model

OPC UA exposes industrial data as a rich, typed **Information Model (Address Space)** of Nodes (Objects, Variables, Methods) supporting two communication patterns:
- **Client–Server:** Stateful session-based Request/Response and Subscriptions (monitored items pushing changes cleanly).
- **PubSub (Part 14):** Decoupled one-to-many publishing over UDP multicast (UADP) or MQTT/AMQP brokers for scalable edge/cloud telemetry.

## 4. Network Ports and Transport Characteristics

- **Standard Discovery & Binary Transport:** **`4840/TCP`** (`opc.tcp://host:4840`, default binary encoding — fast, compact, cross-platform).
- **Optional HTTPS Transport:** `443/TCP` (JSON/binary over TLS).
- **PubSub UADP:** Configurable UDP multicast (`4840/UDP`).

## 5. Packet Structure and Protocol Fields

Every OPC UA TCP (`opc.tcp`) message starts with an **8-byte Message Header**:
- **Message Type (3 bytes ASCII):** `HEL` (Hello), `ACK` (Acknowledge), `OPN` (OpenSecureChannel), `MSG` (Secure Service Message), `CLO` (CloseSecureChannel), `ERR` (Error).
- **Chunk Type (1 byte):** `F` (Final), `C` (Intermediate), `A` (Abort).
- **Message Size (4 bytes uint32)**, followed by `SecureChannelId`, Security Header (Policy URI, sender cert thumbprint), Sequence Header, and Service Body (`GetEndpoints`, `CreateSession`, `ActivateSession`, `Browse`, `Read`, `Write`, `Call`).

## 6. Security Mechanisms and Limitations

Unlike Modbus or IEC 104, OPC UA provides **native application-layer security** across three layers:
1. **Transport / SecureChannel:** Mutual X.509 application instance certificates + Message Security Mode: `None`, `Sign`, or **`SignAndEncrypt`** using modern **SecurityPolicies** (`Basic256Sha256`, `Aes128_Sha256_RsaOaep`, `Aes256_Sha256_RsaPss`).
2. **Session User Authentication:** X.509 user certificates, Username/Password (encrypted over SecureChannel), or Kerberos/JWT tokens (avoid `Anonymous`!).
3. **Authorization / Auditing:** Per-node Read/Write/Execute access controls and built-in security audit events.
- **Limitation:** Because OPC UA encrypts payloads properly when configured with `SignAndEncrypt`, passive network sensors cannot inspect inner `Read`/`Write` payloads—shifting deep visibility to **OPC UA Server Audit Logs** and **certificate/policy handshake monitoring**!

## 7. Common Misconfigurations (High Real-World Frequency!)

- **Leaving `SecurityPolicy = None` and `Anonymous` Login Enabled** alongside secure endpoints ("for commissioning convenience")—allowing any host on the network to bypass encryption and write arbitrary PLC tags!
- **Auto-Accepting Untrusted Client Certificates** ("Trust All") instead of maintaining an explicit certificate trust list / Global Discovery Server (GDS) PKI.
- Retaining deprecated SHA-1 policies (`Basic128Rsa15`, `Basic256`) or exposing `4840/TCP` directly across unsegmented networks.

## 8. Network Traffic Analysis

Even when sessions are encrypted, the initial **`HEL`/`ACK` and `OPN` (`OpenSecureChannel`)** headers reveal the negotiated `SecurityPolicyUri` and `MessageSecurityMode`. Flag immediately:
- Any `OpenSecureChannel` negotiating **`#None`** (`http://opcfoundation.org/UA/SecurityPolicy#None`) or deprecated SHA-1 policies,
- Any cleartext `WriteRequest` or `CallRequest` visible on the wire (proves `SignAndEncrypt` is disabled!),
- Repeated `ERR` / `BadSecurityChecksFailed` or `BadUserAccessDenied` authentication failures.

## 9. Wireshark Packet Inspection Examples

```text
# All OPC UA binary traffic on TCP 4840
opcua

# Detect INSECURE SecurityPolicy#None handshakes (critical misconfiguration alert!)
opcua.security.policy contains "None"

# Inspect cleartext Write / Method Call services (visible only when encryption is OFF)
opcua.servicenodeid.numeric in {673, 712}
```

## 10. Defensive Monitoring Recommendations

- Disable `SecurityPolicy#None` and `Anonymous` authentication on every production OPC UA server (except discovery `GetEndpoints` if strictly scoped); mandate **`SignAndEncrypt`** with **`Aes256_Sha256_RsaPss`** or **`Basic256Sha256`** and explicit client certificate allowlisting.
- Forward **OPC UA Server Security Audit Events** (`AuditOpenSecureChannelEvent`, `AuditSessionEvent`, `AuditWriteUpdateEvent`) directly into the OT SIEM, and use passive **Zeek (`icsnpp-opcua-binary`)** to alert if any host ever negotiates `#None`!

## References

- OPC Foundation Security Model & Practical Security Guidelines (IEC 62541-2) — [https://reference.opcfoundation.org/Core/Part2/v105/docs/](https://reference.opcfoundation.org/Core/Part2/v105/docs/)
- BSI (German Federal Office for Information Security) OPC UA Security Analysis — [https://www.bsi.bund.de/](https://www.bsi.bund.de/)
- CISA ICSNPP OPC UA Zeek Parser (`icsnpp-opcua-binary`) — [https://github.com/cisagov/icsnpp-opcua-binary](https://github.com/cisagov/icsnpp-opcua-binary)
