# BrewHouse Coffee Co. — Enterprise Network Infrastructure

**Cisco Packet Tracer | Branch networking | VLAN segmentation | Network security**

**Status:** Store 01 physical interface checks completed on December 21, 2026; logical configuration and end-to-end acceptance testing pending.

## Project overview

I am developing a network infrastructure model for BrewHouse Coffee Co., a fictional coffee retailer. My objective is to design a secure, maintainable branch network that separates point-of-sale, employee and guest traffic, while providing controlled access to shared services. Store 01 is the initial implementation scope; a corporate office and additional locations are planned after branch validation.

## Architecture

```mermaid
flowchart TD
  M["Menu server · 192.0.2.10"] ---|G0/1| R["R1 · 2911 · DHCP and ACLs"]
  R ---|"G0/0 to Gi0/1 · 802.1Q"| S["SW1 · 2960"]
  S ---|"Fa0/1 · VLAN 10"| P["Register"]
  S ---|"Fa0/2 · VLAN 20"| B["Staff PC"]
  S ---|"Fa0/3 · VLAN 30"| A["Guest AP"]
  A -.- G["Customer phone"]
```

## IP addressing and segmentation

| VLAN | Network | Gateway | Assignment | Purpose |
|---|---|---|---|---|
| 10 | 10.10.10.0/28 | .1 | .2 static | Register |
| 20 | 10.10.20.0/27 | .1 | .10–.30 DHCP | Staff |
| 30 | 10.10.30.0/26 | .1 | .10–.62 DHCP | Guests |

I allocated a /26 guest subnet to accommodate 53 DHCP leases after reserving addresses .1 through .9. The register uses a static address for predictable diagnostics. The menu server represents an external service on a separate simulated network; no real payment processing, Internet connectivity or customer data is involved.

## Engineering decisions

- **Router-on-a-stick:** A single 802.1Q trunk provides three VLAN gateways while conserving physical ports. Its failure would affect all three gateways.
- **Layer 2 segmentation:** Separate VLANs constrain broadcast domains.
- **Layer 3 access control:** Inbound IPv4 ACLs restrict routed traffic to authorized services. These rules do not provide same-VLAN client isolation or filter traffic originating on the server link.
- **Address management:** DHCP supports staff and guest endpoints; the register retains a predictable static address.

The current design assumes a trusted menu server and console-only administration.

## Implementation and verification

| Resource | Purpose |
|---|---|
| [Implementation specification](BUILD.md) | Device inventory, cabling and endpoint configuration |
| [Router configuration](configs/R1.txt) | Subinterfaces, DHCP and access policies |
| [Switch configuration](configs/SW1.txt) | VLANs, access ports and trunk |
| [Physical implementation record](evidence/2026-12-21-physical-implementation.md) | Observed interface states, commands and troubleshooting evidence |
| [Acceptance tests](evidence/RESULTS.md) | Acceptance criteria and proposed fault analysis |
| [Configuration checker](check.py) | Offline checks of selected reference configuration lines |
| [Development roadmap](ROADMAP.md) | Engineering delivery milestones |

My validation methodology combines positive connectivity controls with denied-traffic tests to distinguish policy enforcement from connectivity failures. The acceptance record currently contains expected outcomes, not measured results. I will publish sanitized Packet Tracer evidence and update the validation status after executing the tests.

The Python 3 configuration checker performs static validation of selected reference configuration statements. Runtime forwarding and policy enforcement require separate simulation evidence.

## Next milestones

1. Configure VLANs, trunking and Layer 3 services on the established Store 01 physical baseline, then execute acceptance tests.
2. Document a guest connectivity incident with before-and-after evidence.
3. Expand to redundant switching and a corporate office.

## Engineering documentation

[Technical documentation standard](DOCUMENTATION-STANDARD.md) — investigation methodology, command provenance, engineering decisions and verification evidence.

## Author

Javier Guevara — Enterprise IT support and network infrastructure portfolio.
