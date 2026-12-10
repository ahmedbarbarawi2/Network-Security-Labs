# Network Security Labs

Experiments 04–07 were performed in Docker. For packet analysis, I captured traffic inside the lab containers with `tcpdump` and opened the capture files in Wireshark on Windows. Experiment 08 was performed in Cisco Packet Tracer using its built-in sniffer.

| Lab | Experiment and findings | Report |
| --- | --- | --- |
| 04 | [ARP and Telnet](Experiment-04-ARP-MITM/README.md) · Compared six ARP cache scenarios and observed packet loss and changes to Telnet input. | [PDF summary](Experiment-04-ARP-MITM/Public-Lab-Report.pdf) |
| 05 | [Kerberos and SSH](Experiment-05-Kerberos/README.md) · Verified ticket-based SSH login, renewed a ticket and measured the effect of a shorter renewal policy. | [Full report · 13 pages](Experiment-05-Kerberos/Kerberos_Lab_Report.pdf) |
| 06 | [X.509 and PKI](Experiment-06-X509-PKI-TLS/README.md) · Issued a server certificate, detected a modified message through signature verification and inspected a TLS 1.2 certificate exchange. | [Full report · 19 pages](Experiment-06-X509-PKI-TLS/Lab6_X509_PKI_Report.pdf) |
| 07 | TLS server and client · Configured Apache HTTPS, tested certificate trust with curl and compared TLS 1.2 and TLS 1.3 in Wireshark. | [Full report · 24 pages](Experiment-07-TLS-Docker/Experiment_07_TLS_Report.pdf) |
| 08 | [WPA2-Enterprise and RADIUS](Experiment-08-WPA2-Enterprise-RADIUS/README.md) · Configured centralized wireless authentication, verified client connectivity and inspected RADIUS traffic. | [Lab documentation](Experiment-08-WPA2-Enterprise-RADIUS/README.md) |

## Packet captures

Experiment 06 used `tls.pcap` to inspect the certificate exchange on port 8443. Experiment 07 used `https12.pcap` and `https13.pcap` on port 443 to compare handshake visibility. The reports contain the Wireshark screenshots. In Experiment 05 the optional capture recorded zero packets; the SSH trace and ticket cache document the successful login.

## Docker configurations

The full reports document the original runs, with sensitive values redacted. The separate `docker-compose.example.yml` files are later examples based on the lab topologies. They have not been independently run. For the original Kerberos Compose configuration, see pages 12–13 of the [Kerberos report](Experiment-05-Kerberos/Kerberos_Lab_Report.pdf).
