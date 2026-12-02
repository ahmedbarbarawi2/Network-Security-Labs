# Lab 04 — ARP Poisoning & Man-in-the-Middle

## Objective

Study ARP cache behavior and the security implications of unauthenticated address resolution in an isolated network.

## Environment

Three Ubuntu 22.04 containers on a dedicated Docker bridge network; Python and Scapy.

## Observations

The lab compared ARP requests, replies and gratuitous ARP messages under different cache conditions. The report documents changes in IP-to-MAC mappings and demonstrates why unencrypted local-network traffic is at risk.

## Defensive takeaways

- Monitor unexpected changes in IP-to-MAC mappings.
- Consider Dynamic ARP Inspection on supported managed switches.
- Prefer encrypted application protocols such as SSH over Telnet.

## Evidence

Full report and selected screenshots pending publication review.

## Scope

Authorized university lab only.
