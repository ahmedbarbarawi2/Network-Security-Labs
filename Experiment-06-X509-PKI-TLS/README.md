# Lab 06 — X.509, Public Key Infrastructure and TLS

**Public portfolio report** · CSEC3310 · Birzeit University

**Tools:** Docker, OpenSSL, RSA, S/MIME, tcpdump, Wireshark

## Objective

Establish a minimal certificate hierarchy and demonstrate certificate-based trust, message integrity, confidentiality and TLS handshake inspection.

## Environment

Three isolated Docker containers represented a root CA, TLS server and client. The root CA used an encrypted 4096-bit RSA key; the server generated a 2048-bit RSA key and certificate signing request.

## Certificate lifecycle

The root CA generated a self-signed certificate and issued the server certificate using SHA-256, with 825 days of validity. OpenSSL successfully verified the certificate chain against the lab CA. Private keys were kept separate from public certificates.

## Signing and encryption

A signed test message was verified successfully. Changing one word caused signature verification to fail. The client encrypted a reply using the server certificate and the server successfully decrypted it using its private key.

| Test | Observed result |
| --- | --- |
| Certificate chain verification | Successful |
| Original signed message | Verified |
| Modified signed message | Verification failed |
| Encrypted reply | Decrypted successfully |
| TLS 1.2 capture | 21 packets |

## TLS evidence

A TLS 1.2 test session was captured for certificate inspection; tcpdump recorded 21 packets. OpenSSL reported certificate-chain verification success. Wireshark displayed the Client Hello and server handshake messages, including the X.509 certificate and SHA-256/RSA signature algorithm. Chain validation was demonstrated; hostname verification was not separately established.

## Security takeaways

Protect CA and server private keys, validate certificate chains and service identities, and distinguish encryption from authentication. TLS 1.2 was used for the educational capture rather than as a production recommendation.

## Evidence and limitations

Original report: pages 6-7 (certificate verification), page 11 (tamper test), pages 13-18 (TLS analysis). Part C was excluded by the instructor, and optional mutual TLS was not attempted. The public edition omits screenshots, personal identifiers and sensitive key material.

## Reference

Original CSEC3310 Experiment 6 lab report. OpenSSL and Wireshark were the tools used in the experiment.

[Download public PDF report](Public-Lab-Report.pdf) · [All labs](../README.md)
