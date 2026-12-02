# Lab 05 — Kerberos Authentication and Ticket-Based SSH Access

## Objective

Configure a Kerberos realm and verify SSH authentication using service tickets.

## Environment

Ubuntu 22.04 containers, Docker Desktop, MIT Kerberos, OpenSSH and GSSAPI.

## Work completed

- Configured a Key Distribution Center (KDC) and user and host principals.
- Verified host keytab entries and ticket acquisition.
- Troubleshot hostname resolution and service principal mismatches.
- Verified SSH authentication using GSSAPI and inspected the credential cache.

## Result

The documented SSH test authenticated successfully using GSSAPI. The credential cache contained both a ticket-granting ticket (TGT) and a host service ticket.

## Security takeaways

Protect keytabs and credential caches, maintain reliable time synchronization, and enforce appropriate ticket lifetimes.

## Evidence

Full report and selected screenshots pending publication review.
