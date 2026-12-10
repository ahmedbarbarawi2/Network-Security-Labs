# Experiment 08 — WPA2-Enterprise Wireless Security with RADIUS

## Objective

Configure centralized, per-user wireless authentication in Cisco Packet Tracer using WPA2-Enterprise, 802.1X and a RADIUS server, then verify wireless association, IP connectivity and RADIUS traffic.

## Lab environment

| Component | Configuration |
| --- | --- |
| Simulator | Cisco Packet Tracer |
| Authenticator | WRT300N wireless router |
| Supplicant | Laptop0 |
| Authentication server | RADIUS-Server2, 192.168.0.2 |
| Router uplink | 192.168.1.2/24, gateway 192.168.1.1 |
| Wireless network | SSID Default, channel 1, WPA2, AES |
| Client authentication | PEAP, Token Card inner authentication, automatic IP configuration |
| RADIUS authentication port | UDP 1645 (legacy) |
| Traffic inspection | Packet Tracer Sniffer |

The topology also includes Router0, two switches, another laptop, two PCs, and HTTP and DNS servers. The addressing follows the configuration and packet evidence rather than the swapped subnet labels in the original topology screenshot.

## Authentication architecture

```mermaid
flowchart LR
    A["Laptop0<br/>802.1X supplicant"] <-->|EAP over LAN| B["WRT300N<br/>Authenticator"]
    B <-->|RADIUS / UDP 1645| C["RADIUS server<br/>192.168.0.2"]
```

The client authenticates with its own account. The authenticator relays authentication messages to the RADIUS server, which makes the access decision. The router and server use a matching RADIUS shared secret.

## Configuration workflow

1. Set the wireless router's static uplink address and gateway.
2. Configure the SSID, WPA2 authentication, AES encryption and RADIUS server address.
3. Enable AAA on the RADIUS server and register the router's uplink address as a RADIUS client.
4. Create two lab user accounts and configure a matching shared secret.
5. Create a WPA2-Enterprise wireless profile on Laptop0 using PEAP and automatic IP configuration.
6. Connect the client, test connectivity and inspect RADIUS events in the sniffer.

## Observed results

| Test | Result |
| --- | --- |
| Wireless association | Successful; infrastructure mode, 2.4 GHz |
| Ping to RADIUS server | 4/4 replies, 0% packet loss |
| Average round-trip time | 22 ms |
| RADIUS packet source | 192.168.0.2 |
| RADIUS packet destination | 192.168.1.2 |
| Transport protocol | UDP, source and destination port 1645 |

The selected packet was consistent with a server-to-authenticator RADIUS exchange. Packet Tracer displayed the payload as variable data, so the specific RADIUS message code was not independently decoded.

## Security considerations

- Per-user authentication enables individual account revocation without rotating a shared Wi-Fi password for every user.
- The simulated client used the **Trust Any** certificate option. A production PEAP deployment must validate the authentication server's certificate and expected identity.
- The original lab uses deliberately weak demonstration credentials and a shared secret. They are not suitable for real networks.
- UDP 1645 is a legacy RADIUS authentication port; modern deployments normally use UDP 1812.

## Scope

This experiment was performed in Cisco Packet Tracer, not Docker. The findings above are based on the original lab report and its screenshots; the simulation was not independently rerun. The Packet Tracer project file was not supplied.
