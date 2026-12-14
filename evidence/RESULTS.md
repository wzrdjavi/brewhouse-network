# Store acceptance record
Date / simulator version / commit / tester — pending

Wait for links to turn green. Repeat initial pings after ARP resolution. Use a Simple PDU if the phone lacks a command prompt. Record actual observations and link screenshots here.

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

A timeout alone proves little. Ping the register from R1 first. Compare R1 `show access-lists` before and after a single denied probe. If counters are missing, inspect the drop at R1 in Simulation mode. Save both the positive control and the denial.

## Incident drill • Customers connect but cannot load the menu

Work in a copy after baseline tests pass. On SW1 in configuration mode select `interface Gi0/1` then `switchport trunk allowed vlan 10,20`. Leave startup-config unchanged. Test staff HTTP and guest gateway reachability. A phone may retain its old lease. Reconnect a fresh client to test DHCP.

Compare `show vlan brief` with `show interfaces trunk`. Explain why a correct access VLAN does not guarantee delivery to R1. Restore `switchport trunk allowed vlan 10,20,30` on Gi0/1. Wait for forwarding, renew DHCP and rerun 03–06. If needed, reopen the saved baseline.

**Incident report** — Record impact, first hypothesis, decisive command output, root cause, change, retest and one prevention measure. Include before/after evidence.
