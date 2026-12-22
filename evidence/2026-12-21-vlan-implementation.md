# Store 01 — VLAN implementation checkpoint

Date: 2026-12-21 | Environment: Cisco Packet Tracer (simulated branch)

## Objective
Separate POS, staff and guest access into distinct Layer 2 broadcast domains using the existing design.

## Verified access membership

| VLAN | Name | Interface | Status |
|---|---|---|---|
| 10 | POS | Fa0/1 | Active |
| 20 | STAFF | Fa0/2 | Active |
| 30 | GUEST | Fa0/3 | Active |

The final `show vlan brief` screenshot confirms all three memberships. Gi0/1 and Gi0/2 remain listed under VLAN 1. An unexpected VLAN 2 (VLAN0002) is active with no listed access ports; its origin and intended use are unverified. No removal has been verified.

## Configuration methodology

The intended configuration sequence below represents the verified membership and naming outcome; it is not a verbatim transcript of every command entered.

```text
configure terminal
vlan 10
 name POS
exit
vlan 20
 name STAFF
exit
vlan 30
 name GUEST
exit
interface FastEthernet0/1
 switchport mode access
 switchport access vlan 10
exit
interface FastEthernet0/2
 switchport mode access
 switchport access vlan 20
exit
interface FastEthernet0/3
 switchport mode access
 switchport access vlan 30
end
show vlan brief
```

## Troubleshooting and validation

Initially VLAN 10 existed without assigned ports; creating a VLAN alone does not change endpoint membership. During staff configuration, IOS automatically created missing VLAN 20 when Fa0/2 was assigned; the default name VLAN0020 was subsequently corrected to STAFF. Invalid interface selection syntax and a misspelled access command were corrected during independent practice. Final CLI evidence confirms the intended memberships, not actual traffic isolation or end-to-end delivery.

Rollback: restore each changed access port to its recorded baseline VLAN 1; restore its prior switchport mode if changed, after checking the baseline. Remove newly created VLANs only after confirming no dependencies. No rollback was performed.

## Next checkpoint — 2026-12-22

1. Confirm saved Packet Tracer state and inspect unexpected VLAN 2 before any cleanup.
2. Run `show interfaces gigabitEthernet 0/1 switchport` and `show interfaces trunk` on BH-SW1.
3. Configure the router-facing 802.1Q trunk according to the reference design, then verify.
4. Implement router subinterfaces and addressing, then test connectivity and security policies.

Original screenshots and the .pkt file are not included. Startup configuration persistence, trunking, routing, DHCP, ACLs and traffic isolation remain unverified. See [physical implementation evidence](2026-12-21-physical-implementation.md).
