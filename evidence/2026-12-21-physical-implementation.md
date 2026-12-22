# Store 01 — Physical infrastructure implementation

**Date:** 2026-12-21 | **Environment:** Cisco Packet Tracer | **Scope:** Simulated branch network

## Objective

Establish the branch's physical links and verify interface operational states before configuring VLANs, addressing or routing.

## Implementation and evidence

| Link | Interface | Observed result |
|---|---|---|
| POS to switch | SW1 Fa0/1 | connected; VLAN 1; STP designated forwarding |
| Staff to switch | SW1 Fa0/2 | connected; VLAN 1 |
| Guest AP to switch | SW1 Fa0/3 | connected; VLAN 1 |
| Router uplink | R1 Gi0/0 | up/up, IPv4 unassigned |
| Server-facing router interface | R1 Gi0/1 | up/up, IPv4 unassigned |

The router uplink and server-facing interface follow the existing design. Peer port identity is not independently established by the router CLI output alone. The guest phone shows an apparent wireless association; service delivery is untested.

## Commands and observed results

Switch inspection:

```text
show interfaces status
show spanning-tree interface fastEthernet 0/1
```

Selected observed STP output:

```text
Vlan      Role Sts Cost Prio.Nbr Type
VLAN0001  Desg FWD 19   128.1    P2p
```

The three access links reported connected, VLAN 1, speed and duplex auto, type 10/100BaseTX. Actual negotiated speed was not independently measured.

Router baseline: Gi0/0 and Gi0/1 were administratively down/down. The interfaces were enabled individually using the following configuration sequence (Gi0/0 guided, Gi0/1 independently reproduced):

```text
configure terminal
interface GigabitEthernet0/0
 no shutdown
exit
interface GigabitEthernet0/1
 no shutdown
end
show ip interface brief
```

Selected final observed output:

```text
Interface           IP-Address  OK? Method Status                 Protocol
GigabitEthernet0/0  unassigned  YES unset  up                     up
GigabitEthernet0/1  unassigned  YES unset  up                     up
GigabitEthernet0/2  unassigned  YES unset  administratively down  down
Vlan1               unassigned  YES unset  administratively down  down
```

## Troubleshooting methodology

The administrative state distinguished an intentionally disabled interface from a physical link failure. Enabling each interface and checking the resulting state established operational links without assigning IP addresses. During the independent Gi0/1 change, an EXEC verification command was rejected in configuration mode; returning to privileged EXEC resolved the command-context error. The existing Gi0/0 link remained operational.

Rollback for interface activation: apply `shutdown` under the affected interface. Rollback for new cabling: remove the affected cable. No rollback was required.

## Validation boundary and next milestone

Physical link checks passed for the displayed interfaces; explicit STP checks on Fa0/2 and Fa0/3, peer mapping, actual frame delivery, VLAN segmentation, trunking, routing, DHCP and ACL acceptance tests remain pending. Evidence above is transcribed from session screenshots; original images and the Packet Tracer project file are not included in this commit.

Next checkpoint: run `show vlan brief` on SW1, then implement VLANs 10, 20 and 30 according to the existing addressing and configuration specification. Preserve the verified physical baseline.
