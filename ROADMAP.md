# Engineering Roadmap

## Scope and delivery milestones

I am developing Store 01 as the baseline for a scalable retail network. Each milestone has a defined technical deliverable and acceptance criterion.

| Phase | Deliverable | Acceptance criterion | Status |
|---|---|---|---|
| 1 | Requirements and addressing plan | Defined VLANs, subnet capacity and access policy | Design documented |
| 2 | Physical and logical topology | Device inventory and interface mapping | Design documented |
| 3 | Layer 2 infrastructure | VLAN membership and 802.1Q trunk verified | Validation pending |
| 4 | Layer 3 infrastructure | Gateway interfaces and connected routes verified | Validation pending |
| 5 | Network services | Staff and guest DHCP leases; menu HTTP access | Validation pending |
| 6 | Security controls | Authorized traffic permitted; prohibited routed traffic denied | Validation pending |
| 7 | Incident recovery | Guest VLAN trunk fault isolated, corrected and retested | Planned |
| 8 | Infrastructure expansion | Redundant switching and corporate office design | Planned |

## Change management

I maintain reference configurations under version control and use incremental changes with documented verification and rollback procedures. Configuration changes are evaluated against the [acceptance criteria](evidence/RESULTS.md).

## Evidence requirements

Each validated milestone will include the simulator version, configuration revision, relevant CLI output, observed results and sanitized screenshots. Expected results are not represented as measured outcomes.

## Future development

After branch validation, I plan to evaluate EtherChannel, spanning tree, centralized services and multi-site connectivity. Expansion will be subject to revised addressing, security and availability requirements.
