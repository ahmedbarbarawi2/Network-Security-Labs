# Network Security Labs

Practical network security portfolio | Independent educational lab portfolio

This repository documents three hands-on experiments: the original lab environments, procedures, commands, observed results, troubleshooting and defensive lessons. Each lab can be read directly on GitHub without opening a PDF.

## Experiments

| Lab | Practical guide | Evidence | PDF summary |
|---|---|---|---|
| 04 | [ARP poisoning and MITM](Experiment-04-ARP-MITM/README.md) | [Packet-loss screenshot](Experiment-04-ARP-MITM/screenshots/packet-loss.png) | [PDF](Experiment-04-ARP-MITM/Public-Lab-Report.pdf) |
| 05 | [Kerberos authentication and SSH](Experiment-05-Kerberos/README.md) | [GSSAPI authentication screenshot](Experiment-05-Kerberos/screenshots/gssapi-success.png) | [PDF](Experiment-05-Kerberos/Public-Lab-Report.pdf) |
| 06 | [X.509, PKI and TLS](Experiment-06-X509-PKI-TLS/README.md) | [Signature verification screenshot](Experiment-06-X509-PKI-TLS/screenshots/signature-verification.png) | [PDF](Experiment-06-X509-PKI-TLS/Public-Lab-Report.pdf) |

## What each lab demonstrates

- **ARP:** compare cache behavior, inspect the impact of interception and analyze network-defense indicators.
- **Kerberos:** establish ticket-based identity, troubleshoot service principals, authenticate to SSH and evaluate ticket policy.
- **PKI:** build a certificate chain, verify message integrity, encrypt a reply and inspect a TLS handshake.

## How to use this repository

Start with a lab README. Each guide distinguishes reported observations from newly written example setup files and suggested exercises. The Compose files are independently written public examples; the original instructor files are not redistributed. These examples have not been rerun as part of the publication update.

## Scope and privacy

All original tests were performed in authorized educational Docker environments. The public guides include selected original screenshot crops, not complete desktop screenshots. No student numbers, passwords, private keys, ticket caches or raw traffic captures are published. The ARP lab includes defensive inspection and documented observations rather than reusable interception scripts. Do not expose these environments publicly.

Original academic reports remain private. See [publication notes](PUBLICATION-NOTES.md).
