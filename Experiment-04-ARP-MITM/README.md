# Lab 04 — ARP Poisoning & Man-in-the-Middle

**Objective:** Understand why unauthenticated ARP mappings can affect availability and integrity on a local network, and recognize evidence of the attack.

**Tools:** Docker Desktop, Ubuntu 22.04, Python, Scapy, tcpdump, Wireshark.

## 1. Lab topology

```mermaid
flowchart TD
  B["Host B · Telnet server<br/>10.9.0.6"] --- LAN["Isolated Docker bridge · 10.9.0.0/24"]
  A["Host A · Client<br/>10.9.0.5"] --- LAN
  M["Host M · Test host<br/>10.9.0.105"] --- LAN
```

| Host | Role |
|---|---|
| Host A | Client and ARP-cache observation point |
| Host B | Peer and Telnet server |
| Host M | Controlled security-test host |

The original lab used Ubuntu 22.04 containers. MAC addresses changed when the containers were rebuilt between Part 1 and Part 2, so do not assume a MAC address is permanent.

## 2. Prepare an observation environment

The [Compose example](docker-compose.example.yml) is a newly written starting point, not the instructor's original file. No attack automation is included. It has no published ports.

```bash
docker compose -f docker-compose.example.yml up -d
docker compose -f docker-compose.example.yml exec hosta bash
# Inside Host A
apt-get update
apt-get install -y iproute2 iputils-ping net-tools
ip link show eth0
ping -c 4 10.9.0.6
arp -n
ip neigh show
```

Repeat the interface and neighbor inspection on the other containers as appropriate. Record legitimate IP-to-MAC mappings before examining any changes. The original report used ping and arp -n to compare cache state.

## 3. Part 1 — Compare ARP cache behavior

The original controlled Scapy experiment examined three ARP message types: request (opcode 1), reply (opcode 2), and gratuitous ARP. Each was evaluated with a pre-existing peer entry and with no peer entry. The experiment checked the ARP cache before and after each test. Packet-injection scripts are not redistributed here; the table preserves the actual findings.

| Message tested | Existing peer entry | No peer entry |
|---|---|---|
| Unicast ARP request | Changed | Created |
| Unsolicited ARP reply | Changed | Not created |
| Gratuitous ARP | Changed | Not created |

These observations describe the tested Linux environment, not a universal rule for all operating systems or configurations. Source: original report, pp. 4–17, especially p. 16.

## 4. Part 2 — Telnet and integrity

The original experiment first established a normal Telnet connection between A and B. It then observed the effect of bidirectional cache poisoning, followed by a controlled traffic-modification experiment. This section explains the workflow and outcomes without publishing traffic-redirection or payload-rewriting code.

```mermaid
flowchart LR
  A["Baseline: A"] <-->|"Normal traffic"| B["B"]
  C["Controlled test: A"] <-->|"Redirected path"| M["M"]
  M <-->|"Relayed traffic"| D["B"]
```

For baseline service checks on the authorized lab server:

```bash
ss -lntp
grep -n telnet /etc/inetd.conf
ip addr show eth0
```

In the original setup inetutils-inetd listened on TCP port 23. The baseline session succeeded before the test.

### Availability result

With redirection active but no relay running, Host A observed four ping requests and zero replies.

![Original packet-loss evidence](screenshots/packet-loss.png)

*Original report, Figure 28, p. 24. Cropped terminal output, converted to monochrome; no recreated output.*

### Integrity result

The report records that client input was displayed as Z characters during the controlled Telnet interception. After the interception stopped, normal commands (whoami, pwd and ls) returned expected results. See original report pp. 26–28, Figures 31–33.

## 5. Defensive packet analysis

On an authorized lab interface, observe ARP only:

```bash
tcpdump -ni eth0 arp
```

For an existing authorized capture in Wireshark, use display filter:

```text
arp
```

Compare claimed sender IP/MAC mappings with the known baseline. Investigate repeated conflicting mappings and duplicate-IP warnings; legitimate failover or configuration changes can also cause changes. The original Wireshark evidence (p. 30, Figure 35) showed repeated conflicting ARP announcements and duplicate-address warnings.

The included [offline analysis script](analysis/check_arp.py) is an optional new exercise that analyzes a local packet capture without transmitting packets or reading application payloads. It was not part of the original submission. With Scapy installed, run `python analysis/check_arp.py path/to/capture.pcap` from this lab folder using your own capture.

## 6. Defensive takeaways

- Monitor ARP mapping changes and investigate duplicate-address warnings.
- Deploy Dynamic ARP Inspection where supported and properly configured.
- Use SSH instead of Telnet to protect application traffic.
- Segment untrusted endpoints.

## 7. Results and references

[Observed results CSV](results/observations.csv) · [Public PDF summary](Public-Lab-Report.pdf)

Source: original Experiment 4 report, pp. 2–31. Background references cited in that report include Wenliang Du's Computer & Internet Security and the [Scapy documentation](https://scapy.readthedocs.io/).
