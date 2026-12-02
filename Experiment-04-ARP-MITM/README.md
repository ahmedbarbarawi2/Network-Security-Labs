# Lab 04 — ARP Poisoning and Man-in-the-Middle

**Public portfolio report** · CSEC3310 · Birzeit University

**Tools:** Docker Desktop, Ubuntu 22.04, Python, Scapy, Wireshark

## Objective

Investigate how unauthenticated ARP messages affect address-resolution caches and how local-network interception threatens plaintext application traffic.

## Environment

Three Ubuntu containers on an isolated Docker bridge network represented two endpoints and a third test host. All observations concern this authorized educational environment only.

## ARP cache findings

The experiment compared three ARP message types against an existing cache entry and an absent entry. The unicast request updated or created an entry. The unsolicited reply and gratuitous ARP updated an existing entry but did not create a new one in the tested environment.

| ARP message | Existing entry | Absent entry |
| --- | --- | --- |
| Unicast request | Updated | Created |
| Unsolicited reply | Updated | Not created |
| Gratuitous ARP | Updated | Not created |

## Traffic and availability

During redirection without relay, the baseline connectivity test reported 100% packet loss. In the controlled Telnet test, the report observed modification of plaintext client input. After the interception process stopped, normal command responses returned.

## Detection evidence

The Wireshark capture recorded repeated conflicting ARP address announcements and duplicate-address warnings. These are useful indicators to investigate, not conclusive proof of malicious activity on their own.

## Defensive takeaways

Monitor changes in IP-to-MAC mappings; investigate duplicate-IP warnings; use Dynamic ARP Inspection on supported switches; prefer encrypted protocols such as SSH over Telnet.

## Evidence and scope

Original report: page 16 (cache results), pages 24 and 27 (availability and integrity observations), page 30 (Wireshark evidence). The public edition omits raw interception scripts, credentials, screenshots and personal identifiers. Findings are specific to the test configuration.

## Reference

Wenliang Du, Computer & Internet Security: A Hands-on Approach, 2nd ed., chapter 15; https://www.handsonsecurity.net. Scapy documentation: https://scapy.readthedocs.io/.

[Download public PDF report](Public-Lab-Report.pdf) · [All labs](../README.md)
