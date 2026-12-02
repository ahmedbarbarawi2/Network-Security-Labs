## Optional offline detection exercise

Install Scapy in an isolated Python environment and run `python check_arp.py path/to/authorized-capture.pcap`. The script only reads ARP sender mappings from a file. A mapping change is an observation, not proof of compromise. No original capture is provided; no packet transmission occurs. This is newly written example code, not a tested component of the original lab.
