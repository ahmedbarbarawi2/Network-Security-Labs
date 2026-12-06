# Lab 05 — Kerberos Authentication & Ticket-Based SSH

[Full Docker lab report (PDF)](Kerberos_Lab_Report.pdf)

**Objective:** Authenticate an SSH user through Kerberos rather than entering a separate SSH password during ticket-based access.

**Tools:** Docker, Ubuntu 22.04, MIT Kerberos, OpenSSH, GSSAPI.

## 1. Environment and topology

```mermaid
flowchart LR
  subgraph C["Client · 172.28.0.3"]
    U["User / kinit"]
    T["Ticket cache"]
  end
  subgraph S["Server · 172.28.0.2 · kerberos.netsec.net"]
    KD["Kerberos KDC"]
    SSH["OpenSSH / GSSAPI"]
  end
  U -->|"Request TGT"| KD
  KD -->|"TGT / service ticket"| T
  T -->|"SSH service ticket"| SSH
```

| Component | Original lab setting |
|---|---|
| Realm | NETSECLAB |
| KDC and SSH server | kerberos.netsec.net |
| Client | Ubuntu container |
| Host service principal | host/kerberos.netsec.net@NETSECLAB |

A second client existed but was not used in the login verification. For privacy and reuse, the example commands use the placeholder account labuser rather than the original personal account. The [Compose file](docker-compose.example.yml) and [Kerberos config](config/krb5.conf) are independently written examples based on the reported topology, not copies of course files.

## 2. Start the example lab

These setup commands are a public adaptation to help reproduce the workflow. They have not been executed during this publication update. Use a private Docker environment, no published ports, and new test passwords.

```bash
docker compose -f docker-compose.example.yml up -d
docker compose -f docker-compose.example.yml exec kdc bash
# On KDC
apt-get update
apt-get install -y krb5-kdc krb5-admin-server openssh-server
# Use NETSECLAB and kerberos.netsec.net if prompted.
# Install the provided example krb5.conf before initializing the realm.
cp /lab/krb5.conf /etc/krb5.conf
# Initialize only a NEW realm, never an existing KDC database.
krb5_newrealm
service krb5-kdc restart
service krb5-admin-server restart
```

On the client:

```bash
docker compose -f docker-compose.example.yml exec client bash
apt-get update
apt-get install -y krb5-user openssh-client
cp /lab/krb5.conf /etc/krb5.conf
getent hosts kerberos.netsec.net
```

## 3. User and host principals

On the KDC, in a fresh lab:

```bash
kadmin.local
# Commands at the kadmin.local prompt:
addprinc labuser@NETSECLAB
addprinc -randkey host/kerberos.netsec.net
ktadd host/kerberos.netsec.net
listprincs
quit
klist -k -e /etc/krb5.keytab
```

Enter a fresh test password when prompted. Never publish the keytab or credential cache. The original report (p. 4) lists AES-256 and AES-128 entries, both for the same service principal and key version 2.

## 4. Obtain a TGT

On the client:

```bash
kinit labuser@NETSECLAB
klist
```

The original report (p. 5) showed a ten-hour TGT. The TGT permits subsequent requests for service tickets; it is not itself the SSH service ticket.

### Troubleshooting hostname resolution

The first SSH attempt requested the wrong Docker-generated service name. The original fix was to use the server's fully qualified hostname, disable DNS canonicalization and reverse lookup in the lab configuration, and explicitly configure the KDC. See the provided config example. These settings reflect this isolated test, not a general production-hardening recommendation.

## 5. Verify SSH using Kerberos

On the KDC/SSH server, create a matching local Linux user:

```bash
adduser labuser
# In /etc/ssh/sshd_config set:
# GSSAPIAuthentication yes
# Check configuration and restart.
sshd -t
service ssh restart
```

On the client, request a TGT and restrict SSH to the GSSAPI authentication method:

```bash
kinit labuser@NETSECLAB
ssh -v -o GSSAPIAuthentication=yes -o GSSAPITrustDNS=no -o PreferredAuthentications=gssapi-with-mic labuser@kerberos.netsec.net whoami
klist
```

Verify the SSH host key when prompted. Successful authentication should return the local test username and a host service ticket in the cache.

![Original successful GSSAPI authentication](screenshots/gssapi-success.png)

*Original report, Figure 7, p. 6. Cropped from the actual SSH trace; monochrome conversion only.*

The original run obtained a TGT at 08:49:52, acquired the host ticket one second later, and the remote whoami returned the expected user. This confirmed GSSAPI authentication, not merely an ordinary password login.

### Password fallback

```bash
kdestroy
klist
# Ordinary SSH may use password fallback if enabled on the lab server.
ssh labuser@kerberos.netsec.net
```

The report's separate fallback test prompted for a password after tickets were removed (p. 7).

## 6. Ticket lifetime and renewal

```bash
kinit -l 1h -r 7d labuser@NETSECLAB
klist
kinit -R
klist
```

| Observed field | Original ticket | Renewed ticket |
|---|---|---|
| Valid starting | 08:42:13 | 08:42:42 |
| Expires | 09:42:11 | 09:42:40 |
| Renew until | 22 Nov, 08:42:11 | 22 Nov, 08:42:11 |

Renewal refreshed the current validity by 29 seconds without extending the overall renewal deadline (p. 8).

## 7. Apply principal limits

In the lab KDC, inspect and adjust the test principal:

```bash
kadmin.local
getprinc labuser@NETSECLAB
modprinc -maxlife "1 hour" -maxrenewlife "1 day" labuser@NETSECLAB
getprinc labuser@NETSECLAB
quit
```

Repeat the seven-day renewal request on the client. The original report observed that the KDC capped the renewal window to one day (pp. 9–10).

| Limit | Before | After |
|---|---|---|
| Maximum ticket life | 10 hours | 1 hour |
| Maximum renewable life | 7 days | 1 day |

## 8. Results and limitations

- Ticket-based SSH authentication succeeded.
- TGT renewal and maximum renewable lifetime were verified.
- The optional port-88 capture contained zero packets. No Kerberos packet exchange was verified in Wireshark; the evidence is the SSH trace and ticket-cache output.
- The KDC and SSH service shared the same container; stopping that container would stop both services.

Protect keytabs and caches, use appropriate principal policies and synchronize clocks.

[Observed results CSV](results/observations.csv)

Source: original Experiment 5 report, pp. 2–11. Pages 12–13 of the full report show the original three-container Compose configuration. The separate example uses the KDC and one client. Reference: [RFC 4120](https://www.rfc-editor.org/rfc/rfc4120).
