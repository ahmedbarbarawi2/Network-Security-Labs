# Publication and reproducibility notes

The three source reports are the student's CSEC3310 Experiments 4, 5 and 6. Public documentation is rewritten from the reported procedures and results. Page references refer to the original private academic submissions, not the two-page PDF summaries.

## Evidence handling

- ARP: Figure 28, page 24; crop of the ping statistics.
- Kerberos: Figure 7, page 6; crop of the successful GSSAPI trace.
- PKI: Figure 8, page 11; two cropped verification output lines placed together.

The crops were extracted from the original screenshots and converted to monochrome to focus on the relevant output. They are not generated terminal simulations. Personal identifiers, full desktop views, private keys, passwords, raw packet captures and instructor-provided files are not included.

## Reproducibility

The new Compose examples and Kerberos configuration are independently written from the documented network roles; they have not been run in this update. Docker subnet conflicts and distribution/package versions may require adjustments. Use fresh lab credentials. The offline ARP observer is newly written and was not part of the original report; no traffic interception or modification scripts are published.

The original source reports and third-party educational materials are not licensed for redistribution by this repository. No open-source license is asserted on behalf of the author or instructor.

All tests must be performed in a private, authorized lab. Do not publish credentials or host ports.
