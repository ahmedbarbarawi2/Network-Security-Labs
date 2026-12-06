# Lab 06 — X.509, PKI & TLS

[Full Docker lab report (PDF)](Lab6_X509_PKI_Report.pdf)

**Objective:** Build a minimal certificate hierarchy and demonstrate digital signatures, message encryption and TLS certificate exchange.

**Tools:** Docker, OpenSSL, RSA, S/MIME, tcpdump, Wireshark.

## 1. Lab environment

```mermaid
flowchart TD
  CA["Root CA · ca.example.test<br/>192.168.56.12"]
  S["Server1 · server1.example.test<br/>192.168.56.10"]
  C["Client1 · client1.example.test<br/>192.168.56.11"]
  S -->|"Certificate signing request"| CA
  CA -->|"Signed server certificate"| S
  CA -->|"Trusted root certificate"| C
  S <-->|"Signed messages / TLS"| C
```

Hostnames in this public guide have been anonymized consistently; the original results remain unchanged.

The original environment contained three containers based on a SEED Ubuntu image with a shared directory. The public [Compose example](docker-compose.example.yml) is independently written and uses Ubuntu 22.04; it has not been rerun. No service ports are published. Commands below follow the reported procedure.

```bash
docker compose -f docker-compose.example.yml up -d
docker compose -f docker-compose.example.yml exec ca bash
# Repeat package installation on server1 and client1:
apt-get update
apt-get install -y openssl ca-certificates
# On Client1 also:
apt-get install -y tcpdump
```

The CA and server private keys remain inside their respective containers. The shared folder is for public certificates, CSRs and disposable test messages only.

## 2. Part A — Build the PKI

### A1. Root CA (on CA)

```bash
mkdir -p ~/pki-lab/{certs,private,csr}
chmod 700 ~/pki-lab/private
openssl genrsa -aes256 -out ~/pki-lab/private/ca.key.pem 4096
openssl req -x509 -new -key ~/pki-lab/private/ca.key.pem -sha256 -days 3650 -out ~/pki-lab/certs/ca.cert.pem
```

Use Common Name ca.example.test when prompted and choose a new lab passphrase.

### A2. Server key and certificate signing request (on Server1)

```bash
mkdir -p ~/pki-lab/{certs,private,csr}
chmod 700 ~/pki-lab/private
openssl genrsa -out ~/pki-lab/private/server1.key.pem 2048
openssl req -new -key ~/pki-lab/private/server1.key.pem -out ~/pki-lab/csr/server1.csr.pem
cp ~/pki-lab/csr/server1.csr.pem /shared/
```

Use Common Name server1.example.test.

### A3. Sign and verify (on CA)

```bash
cp /shared/server1.csr.pem ~/pki-lab/csr/
openssl x509 -req -in ~/pki-lab/csr/server1.csr.pem -CA ~/pki-lab/certs/ca.cert.pem -CAkey ~/pki-lab/private/ca.key.pem -CAcreateserial -out ~/pki-lab/certs/server1.cert.pem -days 825 -sha256
openssl verify -CAfile ~/pki-lab/certs/ca.cert.pem ~/pki-lab/certs/server1.cert.pem
cp ~/pki-lab/certs/{ca.cert.pem,server1.cert.pem} /shared/
```

### A4. Inspect the certificate (on Server1)

```bash
cp /shared/ca.cert.pem /shared/server1.cert.pem ~/pki-lab/certs/
openssl verify -CAfile ~/pki-lab/certs/ca.cert.pem ~/pki-lab/certs/server1.cert.pem
openssl x509 -in ~/pki-lab/certs/server1.cert.pem -text -noout
```

Reported issuer CN (anonymized): ca.example.test; subject CN (anonymized): server1.example.test; signature algorithm: sha256WithRSAEncryption; public key: RSA 2048-bit.

On Client1:

```bash
cp /shared/ca.cert.pem ~/
```

## 3. Part B — Sign and encrypt messages

### B1. Sign a message (on Server1)

```bash
echo 'This message was written on server1.' > ~/message.txt
openssl smime -sign -in ~/message.txt -out ~/message.sig -signer ~/pki-lab/certs/server1.cert.pem -inkey ~/pki-lab/private/server1.key.pem
cp ~/message.sig ~/message.txt /shared/
```

### B2. Verify and modify a disposable signed message (on Client1)

```bash
cp /shared/message.sig ~/
openssl smime -verify -in ~/message.sig -CAfile ~/ca.cert.pem -out ~/verified.txt
cat ~/verified.txt
sed -i 's/written/forged/' ~/message.sig
openssl smime -verify -in ~/message.sig -CAfile ~/ca.cert.pem -out ~/verified2.txt
```

![Original verification success and failure](screenshots/signature-verification.png)

*Original report, Figure 8, p. 11. Two actual output lines cropped and placed together for clarity, in monochrome.*

The original signed message verified successfully; modifying one word caused verification to fail. The signature detects changes in the signed content.

### B3. Encrypt and decrypt a reply

On Client1:

```bash
echo 'Secret reply from client1.' > ~/secret.txt
openssl smime -encrypt -aes256 -in ~/secret.txt -out ~/secret.enc /shared/server1.cert.pem
cp ~/secret.enc /shared/
```

On Server1:

```bash
cp /shared/secret.enc ~/
openssl smime -decrypt -in ~/secret.enc -recip ~/pki-lab/certs/server1.cert.pem -inkey ~/pki-lab/private/server1.key.pem
```

The original server recovered the message "Secret reply from client1." (p. 12).

## 4. Part D — Inspect TLS 1.2 in Wireshark

Part C was removed from the assignment. The original report started a minimal TLS session for Part D, deliberately using TLS 1.2 so the Certificate message could be inspected without session keys. This was not a recommendation to prefer TLS 1.2 over newer versions in production.

On Server1:

```bash
openssl s_server -accept 8443 -cert ~/pki-lab/certs/server1.cert.pem -key ~/pki-lab/private/server1.key.pem -CAfile ~/pki-lab/certs/ca.cert.pem
```

On Client1 (first terminal):

```bash
tcpdump -i eth0 -w /shared/tls.pcap tcp port 8443
```

On Client1 (second terminal):

```bash
openssl s_client -connect server1.example.test:8443 -CAfile ~/ca.cert.pem -tls1_2
```

Stop the capture after the test, open the resulting file locally in Wireshark, and use filter:

```text
tcp.port == 8443
```

```mermaid
sequenceDiagram
  participant C as Client1
  participant S as Server1
  C->>S: Client Hello (SNI)
  S->>C: Server Hello
  S->>C: Certificate
  S->>C: Server Key Exchange / Server Hello Done
  Note over C,S: Key exchange and Finished messages
  C<<->>S: Encrypted application data
```

Original observations: 21 packets; OpenSSL verify return code 0; the server handshake record showed Server Hello, Certificate, Server Key Exchange and Server Hello Done (pp. 13–18).

## 5. Results and security implications

| Test | Observed result |
|---|---|
| Certificate chain verification | Successful |
| Original signature | Verified |
| Modified signature | Failed |
| Encrypted reply | Decrypted |
| TLS 1.2 capture | 21 packets |

Chain verification does not independently establish hostname verification. The original command did not explicitly enforce hostname matching or abort on verification error. For production, use appropriate certificate extensions (including SAN), explicit service-identity checks, current TLS configuration and protected private keys. Optional mutual TLS was not attempted in the original report.

[Observed results CSV](results/observations.csv)

Source: original Experiment 6 report, pp. 2–19. The diagrams are newly written explanatory representations of the documented lab.
