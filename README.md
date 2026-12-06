# Network Security Labs

I completed these four network security experiments in Docker. For the packet-analysis exercises, I captured traffic on the lab containers with `tcpdump`, then opened the resulting `.pcap` files in Wireshark on the Windows host.

| Experiment | What I tested | Report |
| --- | --- | --- |
| 04 · ARP and Telnet | Compared ARP cache behavior across three Docker hosts and examined duplicate address warnings and packet loss. | [Results and screenshots](Experiment-04-ARP-MITM/README.md) · [PDF summary](Experiment-04-ARP-MITM/Public-Lab-Report.pdf) |
| 05 · Kerberos and SSH | Obtained a ticket, authenticated to SSH with GSSAPI, and tested ticket renewal and expiration. | [Full report · 13 pages](Experiment-05-Kerberos/Kerberos_Lab_Report.pdf) |
| 06 · X.509 and PKI | Built a certificate chain, verified a signed message, detected tampering, decrypted a reply, and inspected the TLS 1.2 certificate exchange in Wireshark. | [Full report · 19 pages](Experiment-06-X509-PKI-TLS/Lab6_X509_PKI_Report.pdf) |
| 07 · TLS server and client | Configured OpenSSL and Apache HTTPS, tested certificate trust with curl, and compared TLS 1.2 and 1.3 handshakes in Wireshark. | [Full report · 24 pages](Experiment-07-TLS-Docker/Experiment_07_TLS_Report.pdf) |

In Experiment 06, the client captured the handshake on port 8443 in `tls.pcap`. Experiment 07 used separate HTTPS captures on port 443, `https12.pcap` and `https13.pcap`. Comparing them shows where the server certificate is visible in TLS 1.2 and where handshake encryption begins in TLS 1.3.

[Publication notes](PUBLICATION-NOTES.md)
