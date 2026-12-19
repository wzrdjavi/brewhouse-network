# Store 01 — Implementation Specification

**Status:** Reference implementation; execution and validation pending.

## Device inventory

| Device | Model | Quantity |
|---|---|---:|
| Router | Cisco 2911 | 1 |
| Switch | Cisco 2960-24TT | 1 |
| Workstation | PC-PT | 2 |
| Access point | AccessPoint-PT | 1 |
| Wireless endpoint | Smartphone-PT | 1 |
| Menu server | Server-PT | 1 |

## Interface mapping

| From | To |
|---|---|
| SW1 Gi0/1 | R1 G0/0 |
| SW1 Fa0/1 | Register FastEthernet0 |
| SW1 Fa0/2 | Staff FastEthernet0 |
| SW1 Fa0/3 | AP wired Port 0 |
| R1 G0/1 | Menu FastEthernet0 |

## Configuration baseline

The switch reference configuration defines VLAN membership, trunking and unused-port shutdowns. The router reference configuration defines VLAN subinterfaces, DHCP and IPv4 access policies.

- [SW1 reference configuration](configs/SW1.txt)
- [R1 reference configuration](configs/R1.txt)

## Endpoint configuration

| Endpoint | Address | Mask | Gateway |
|---|---|---|---|
| Register | 10.10.10.2 | 255.255.255.240 | 10.10.10.1 |
| Staff | DHCP | Assigned by DHCP | Assigned by DHCP |
| Guest | DHCP | Assigned by DHCP | Assigned by DHCP |
| Menu server | 192.0.2.10 | 255.255.255.0 | 192.0.2.1 |

The guest AP design specifies bridge mode with SSID BrewHouse-Guest and WPA2-PSK/AES using a disposable lab-only passphrase. The menu server provides a simulated HTTP service.

## Deployment and rollback

The intended deployment sequence is physical connectivity, VLAN configuration, gateway configuration, endpoint services, then access policies. The rollback strategy specifies configuration checkpoints before policy changes. The validated configuration will be saved to startup-config and a sanitized Packet Tracer project.

## Verification

Acceptance criteria and observed results are maintained in the [validation record](evidence/RESULTS.md). No live forwarding results are claimed at this stage.
