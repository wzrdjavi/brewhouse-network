# Store 01 — Acceptance and Validation Record

**Execution status:** Pending. No measured test outcomes are available.

## Acceptance criteria

| ID | Action | Expected | Observed |
|---|---|---|---|
| 01 | SW1 show vlan brief and show interfaces trunk | Fa0/1–3 in 10/20/30 respectively, Gi0/1 forwarding all three | Pending |
| 02 | R1 show ip interface brief and show ip route | Three subinterfaces up/up, four connected networks | Pending |
| 03 | R1 show ip dhcp binding | Staff and guest leases in assigned ranges | Pending |
| 04 | Each endpoint pings its own gateway | All three succeed | Pending |
| 05 | Guest and staff browse http://192.0.2.10 | Both display menu | Pending |
| 06 | Guest pings 10.10.10.2 and staff lease | Both denied at R1 | Pending |
| 07 | Staff pings 10.10.10.2 | Denied at R1 | Pending |
| 08 | Guest pings 192.0.2.10 | Denied despite HTTP success | Pending |
| 09 | Register browses http://192.0.2.10 | Denied | Pending |

## Validation methodology

I use positive connectivity controls and ACL counter comparisons to distinguish policy enforcement from unrelated forwarding failures. Where counters are unavailable, Packet Tracer Simulation mode provides an alternative means of inspecting packet drops. Initial ARP resolution is accounted for during connectivity testing.

## Planned incident recovery exercise

**Scenario:** Guest clients associate with the access point but cannot reach the menu service.

**Fault model:** VLAN 30 omitted from the SW1 uplink allowed VLAN list.

**Diagnostic methodology:** Correlation of staff service availability, guest gateway reachability, DHCP behavior, VLAN membership and trunk forwarding state.

**Proposed remediation:** Restoration of VLAN 30 on the trunk, renewal of guest addressing and regression testing against criteria 03–06.

**Evidence status:** Pending execution. This is a proposed fault-injection exercise, not an observed incident.

## Evidence retention

The final record will include the simulator version, configuration revision, actual outcomes, relevant CLI output and sanitized screenshots. Failed tests and subsequent retests will be retained for traceability.
