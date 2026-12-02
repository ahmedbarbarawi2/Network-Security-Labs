"""Offline ARP mapping-change observer; optional public portfolio exercise."""
import argparse
from scapy.all import ARP, PcapReader

def main():
    parser = argparse.ArgumentParser(description="Report changing ARP sender mappings in a local capture")
    parser.add_argument("capture", help="Authorized local PCAP file")
    args = parser.parse_args()
    seen = {}
    with PcapReader(args.capture) as packets:
        for packet in packets:
            if ARP not in packet:
                continue
            arp = packet[ARP]
            ip = str(arp.psrc)
            mac = str(arp.hwsrc).lower()
            if ip == "0.0.0.0":
                continue
            if ip in seen and seen[ip] != mac:
                print(f"Mapping changed: {ip}: {seen[ip]} -> {mac}")
            seen[ip] = mac

if __name__ == "__main__":
    main()
