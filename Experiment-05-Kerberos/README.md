# Lab 05 — Kerberos Authentication and Ticket-Based SSH

**Public portfolio report** · CSEC3310 · Birzeit University

**Tools:** Ubuntu 22.04, Docker, Kerberos, OpenSSH, GSSAPI

## Objective

Configure ticket-based authentication in an isolated lab and verify SSH access using Kerberos service tickets.

## Environment

Ubuntu containers on a dedicated Docker bridge network hosted a Key Distribution Center (KDC), SSH service and client. The instructor-provided environment is summarized rather than redistributed.

## Identity and trust

Created a user principal and host service principal, configured the server keytab and obtained a ticket-granting ticket (TGT). The initial hostname mismatch was resolved by configuring the client to request the correct service identity.

## Authentication result

SSH reported successful authentication using GSSAPI. A remote identity check returned the expected test user and the credential cache listed both a TGT and host service ticket. Removing cached tickets caused a separate ordinary SSH test to prompt for a password.

## Ticket policy results

Renewing a one-hour TGT extended its expiry by 29 seconds while the original seven-day renewal deadline stayed unchanged. The administrator then changed the maximum ticket lifetime from 10 hours to 1 hour and the renewable lifetime from 7 days to 1 day. A subsequent seven-day request was capped at one day.

| Policy | Original | Updated |
| --- | --- | --- |
| Maximum ticket lifetime | 10 hours | 1 hour |
| Maximum renewable lifetime | 7 days | 1 day |

## Security takeaways

Protect keytabs and credential caches, synchronize clocks, require pre-authentication and enforce suitable ticket lifetimes. KDC availability affects acquisition of new tickets.

## Evidence and limitations

Original report: page 6 (successful SSH authentication), pages 8-10 (renewal and policy), page 11 (discussion). The optional port-88 capture contained zero packets; no packet-level Kerberos exchange was verified. Original screenshots, personal identifiers and instructor-provided configuration are omitted.

## Reference

IETF RFC 4120, The Kerberos Network Authentication Service (V5), https://www.rfc-editor.org/rfc/rfc4120.

[Download public PDF report](Public-Lab-Report.pdf) · [All labs](../README.md)
