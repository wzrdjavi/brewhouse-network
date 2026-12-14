# BrewHouse Coffee Co. | Store 01
**Cisco Packet Tracer · Branch networking lab · Design ready, simulation pending**

**[Start here · 11 hands-on lessons](ROADMAP.md)** — Make your first GitHub change, build the café in Packet Tracer, and document a guest Wi-Fi outage. Begin with lesson 1 before opening the answer keys.

Can a customer browse the menu without reaching the cash register? This fictional shop separates checkout, staff and guest devices on one switch. A single router carries all three networks over one cable and filters traffic as it enters each gateway.

```mermaid
flowchart TD
  M["Menu server · 192.0.2.10"] ---|G0/1| R["R1 · 2911 · DHCP and ACLs"]
  R ---|"G0/0 to Gi0/1 · 802.1Q"| S["SW1 · 2960"]
  S ---|"Fa0/1 · VLAN 10"| P["Register"]
  S ---|"Fa0/2 · VLAN 20"| B["Staff PC"]
  S ---|"Fa0/3 · VLAN 30"| A["Guest AP"]
  A -.- G["Customer phone"]
```

| VLAN | Network | Gateway | Assignment | Purpose |
|---|---|---|---|---|
| 10 | 10.10.10.0/28 | .1 | .2 static | Register |
| 20 | 10.10.20.0/27 | .1 | .10–.30 DHCP | Staff |
| 30 | 10.10.30.0/26 | .1 | .10–.62 DHCP | Guests |

The /26 leaves 53 guest leases after reserving .1 through .9. The register keeps a predictable address for diagnostics. The menu sits on a separate simulated external link. No Internet, payment processing or real customer data is involved.

**Design trade-off** — One trunk saves ports but its failure affects all three gateways. VLANs divide broadcasts. Inbound IPv4 access lists restrict routed traffic. They do not isolate guests from each other or filter connections originating on the server link. This exercise assumes a trusted server and console-only administration.

[Build the café](BUILD.md) · [Run acceptance tests and troubleshoot](evidence/RESULTS.md) · [Router](configs/R1.txt) · [Switch](configs/SW1.txt)

Run `python check.py` with Python 3 to check the reference files offline. The script checks selected configuration lines, not live forwarding. Save a sanitized .pkt and real results before calling the lab verified. A small corporate office is the next expansion after the store passes.
