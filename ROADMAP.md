# BrewHouse | Store 01 learning roadmap

**The assignment** — Open a café where guests and staff can read the menu, the register stays isolated, and another technician can recover service after an outage. The menu server stands in for an external site. No real payments or internet connection are involved.

**Start with lesson 1.** Each lesson ends with a check. If you need a hint, use the [build guide](BUILD.md), then try the task again from memory. Keep the [switch](configs/SW1.txt) and [router](configs/R1.txt) files as answer keys. Work in a personal simulation using invented data.

| Milestone | Lessons | What you can show |
|---|---|---|
| [Record a change](#record-a-change) | 1–2 | A reviewed GitHub change and a requirements log |
| [Build the branch](#build-the-branch) | 3–6 | A labeled topology, address plan and working gateways |
| [Control access](#control-access) | 7–8 | Two DHCP leases and evidence of selective access |
| [Prove and recover](#prove-and-recover) | 9–11 | Nine observations, an incident report and a repeatable build |

## Record a change

### 1. Find your way around GitHub

1. Click the repository name, then **Code**. Confirm the branch selector says **main**. A repository holds the files and their history. A branch lets you work on a separate version.
2. Open README.md and trace the phone's path to the menu. Open BUILD.md for the cable map, then evidence → RESULTS.md for the tests. Use the repository name to return home.
3. Open **Commits** above the file list. Pick the change that added R1.txt. A commit is a saved change. Its diff shows additions in green and removals in red. Find the line that assigns a gateway to guests.
4. Find **Issues** (work to do) and **Pull requests** (changes to review). If Issues is enabled, create one called “Verify guest menu access and register isolation.” Write what success and failure would look like.

**Check** — Close the files. Which document would you use to wire a switch, and where would you record a failed test?

### 2. Make your first manual change

1. On **Code**, open the **main** selector. Type `learn/store01` and choose **Create branch** from main. Confirm the new branch name before editing.
2. Choose **Add file → Create new file**. Enter `notes/store01.md`. The slash creates the folder. Copy the template below and write your own first entry. Predict what happens when a guest opens the menu and when the same guest pings the register.
3. Use **Preview** to inspect the Markdown. Choose **Commit changes**, enter `Define guest access requirements for Store 01` and commit to your current learning branch.
4. Open the file again. Use the pencil to add a reason for separating the register. Preview and commit. Open **History** to find both changes.
5. Go to **Pull requests → New pull request**. Set base to main and compare to learn/store01. Review **Files changed**. Only your notes should appear. Create the pull request, describe how you will test your predictions, and merge it after reviewing the diff. Confirm the notes appear on main.

**Check** — Explain why saving a commit on your branch did not immediately change main. For later lessons, start from the latest main, use a fresh branch such as `lab/03-cabling`, and repeat the review cycle.

#### Lab notebook template

```markdown
## Date and lesson
- [ ] Repeated independently
- Goal and reason
- Prediction
- Device, interface and change
- Verification command or test
- Expected result
- Actual result and evidence link
- What surprised me and how I corrected it
- How to undo the change
- One thing I can explain without my notes
```

## Build the branch

### 3. Place and cable the devices

1. In Packet Tracer choose **File → New**, **Logical** and **Realtime**. Under Network Devices place a 2911 router, a 2960-24TT switch and an AccessPoint-PT. Under End Devices place two PCs, a phone and a server.
2. Rename the PCs Register and Staff. Label the other devices R1, SW1, Guest AP, Guest Phone and Menu. Select **Connections** (lightning bolt), choose a cable, click the first device and port, then the second. Follow the [five-link port map](BUILD.md). The phone connects wirelessly later.
3. Save a local copy as `Store01-03.pkt`. Wait for switch links to settle. Router ports may stay red until lesson 6. On R1 open **CLI**, decline the setup dialog if shown, press Enter, then type `enable` and `show ip interface brief`.

**Check** — Distinguish “administratively down” from a cable in the wrong port. Capture the labeled topology. In GitHub open evidence on your branch, choose **Add file → Upload files**, and commit a cropped screenshot as `03-topology.png`. Link it from your notes with `[Topology](../evidence/03-topology.png)`.

### 4. Plan addresses before configuring them

1. From the [address plan](README.md), write the mask, first and last usable IP, broadcast address and gateway for each VLAN. Reserve .1 through .9 in the two DHCP networks. Count the remaining leases.
2. A guest at 10.10.30.22/26 sends to 10.10.30.50 and then to 192.0.2.10. Predict which IP it resolves with ARP for each destination. ARP finds the local next hop's MAC address. Explain why the final destination IP stays the same as a packet crosses the router.
3. On Register and Menu open **Desktop → IP Configuration → Static**. Enter the addresses from BUILD.md. Record the plan in a Markdown table in your notes.

<details><summary>Check your arithmetic after trying it</summary>

All masks start with 255.255.255. The final octets are 240, 224 and 192. The usable ranges start at .1 and end at .14, .30 and .62. Broadcasts are .15, .31 and .63. Staff gets 21 leases and guests get 53. The phone resolves .50 directly for the first destination and its gateway 10.10.30.1 for the second, even if policy later blocks the packet.

</details>

### 5. Separate checkout, staff and guests

On SW1 open **CLI**. Type each line and watch how the prompt changes. This example builds one access port. An access port places untagged endpoint traffic into one VLAN.

```text
enable
configure terminal
hostname SW1
vlan 10
 name POS
exit
interface FastEthernet0/1
 switchport mode access
 switchport access vlan 10
end
show vlan brief
```

Repeat for STAFF on Fa0/2 and GUEST on Fa0/3 using VLANs 20 and 30. Configure Gi0/1 with `switchport mode trunk` and `switchport trunk allowed vlan 10,20,30`. This uplink carries all three VLANs using tags. Compare with SW1.txt and finish the unused-port shutdowns after checking your cable map.

**Check** — Save the three access-port assignments in your notes. Run `show interfaces trunk` again after the router link comes up in lesson 6. Explain why the uplink does not appear as an ordinary VLAN 10 access port.

### 6. Give each VLAN a gateway

1. On R1 enter privileged mode and global configuration mode. Set the hostname. Select G0/0 and enter `no shutdown`. Leave its physical interface unnumbered.
2. Create `interface GigabitEthernet0/0.10`. Enter `encapsulation dot1Q 10` and `ip address 10.10.10.1 255.255.255.240`. Repeat for .20 and .30 with the matching tag and mask. Each logical interface is a gateway on the same cable.
3. Configure G0/1 as 192.0.2.1/24 and enable it. Return to privileged mode with `end`. Check `show ip interface brief` and `show ip route`. Look for four connected networks marked C. Local /32 routes marked L are the router's own addresses.
4. Ping 10.10.10.1 from Register. Ping 192.0.2.10 from R1. Repeat a first failed ping after ARP completes. On both devices run `copy running-config startup-config` and accept the filename. Save a new .pkt checkpoint too.

**Check** — Record tests 01 and 02 in [RESULTS.md](evidence/RESULTS.md). Explain why enabling routing makes filtering necessary. Keep this unfinished version isolated.

## Control access

### 7. Deliver DHCP and guest Wi-Fi

1. On R1 exclude .1–.9 in each dynamic subnet. Create STAFF and GUEST pools, each with its own network, mask and default router. Compare just the DHCP section of R1.txt. No relay is needed because R1 serves directly attached VLANs.
2. Select DHCP on Staff. Configure the AP and phone using the wireless steps in BUILD.md. Use a disposable lab passphrase. On Menu enable HTTP and edit the page so it is recognizable.
3. Switch to **Simulation**, filter for DHCP and renew a client lease. Use **Capture/Forward** to trace Discover, Offer, Request and Acknowledge. Return to Realtime. Compare the client IP settings against `show ip dhcp binding`.
4. Before filtering, try guest-to-register ping and guest HTTP to `http://192.0.2.10`. Save both baseline observations. If either fails, resolve addressing or forwarding first.

**Check** — Record test 03. Explain how a phone can join an SSID yet fail to receive an IP address.

### 8. Apply the café access policy

Write your own permit and deny rules in plain English first. Staff and guests need DHCP, gateway ping and HTTP to the menu. The register needs its gateway ping only. Other routed traffic entering these VLAN gateways should be denied.

1. Save a local pre-filter copy. Compare your policy with the three extended ACLs in R1.txt. Read each list top to bottom. The first matching rule wins. Explain why DHCP must work before the client has an address.
2. Type the ACL definitions, then apply each with `ip access-group NAME in` on its matching subinterface, replacing NAME with the actual list name. Inbound means traffic arriving at R1 from that VLAN.
3. Renew the leases. Compare `show access-lists` before and after a blocked probe. If counters are unavailable, inspect the drop at R1 in Simulation mode. Save both router and switch configurations.

**Check** — Show the guest loading the menu over TCP port 80 while ICMP to that same server fails. Explain why a failed ping alone cannot prove a server is down. These rules do not isolate clients on the same VLAN.

## Prove and recover

### 9. Verify the finished branch

Run all nine [acceptance tests](evidence/RESULTS.md) on the same final build. On a new branch use the pencil to update **Observed** with measured outcomes. Upload cropped evidence into evidence and link it from RESULTS.md with a relative link like `[Guest HTTP](05-guest-http.png)`. Record failures honestly. Keep the first observation and add a dated retest after a fix.

**Check** — Pair each blocked test with a working control. For example, ping the register from R1 before testing a guest denial. Record the simulator version, date and configuration revision. A screenshot of a timeout by itself is insufficient.

### 10. Handle an outage ticket

Make a disposable copy of the passing lab. Follow the [incident drill](evidence/RESULTS.md) to remove VLAN 30 from the trunk. Predict which clients will be affected. Compare an existing lease with a new connection. Verify staff service before changing anything else.

Create `evidence/INCIDENT-01.md`. Include the symptom, scope, hypothesis, command output, root cause, repair, rollback and prevention. Restore the allowed list and repeat tests 03–06. Keep the baseline intact.

**Check** — Explain why the AP can still advertise its SSID while the guest gateway is unreachable. Show the decisive command output before and after repair.

### 11. Hand off the project

1. Review the final running configurations against the reference files. Document intentional differences. Redact credentials and personal details from text, screenshots and the .pkt itself. Use only dummy lab settings. Keep any unsanitized copies local.
2. In a fresh branch create `lab/README.md` with the simulator version and opening instructions. Open lab and upload a sanitized `Store01.pkt`. Reopen the saved file and repeat a permitted and a blocked test. Add links to the evidence and incident report in README.md. Update status only when justified.
3. Review the pull request. Check links, filenames, observed results and secrets before merging. Keep the repository private until you choose to publish.

**Check** — Rebuild one VLAN without notes and narrate a guest request through the AP, switch, trunk, router and server. Identify where a forbidden request stops and how to verify it. Move to a second switch and EtherChannel once you can recover the outage independently.

### Optional Git practice on your computer

After the browser workflow feels familiar, install Git if needed and authenticate with your own GitHub account. From a personal terminal run the following once. Use a new folder if this clone already exists.

```bash
git clone https://github.com/wzrdjavi/brewhouse-network.git
cd brewhouse-network
git switch -c notes/packet-walk
git status
```

Open notes/store01.md in your editor, add your packet walkthrough and save. Then run these commands from the repository root.

```bash
git diff
python check.py
git add notes/store01.md
git diff --staged
git commit -m "Explain the guest packet path and next-hop decision"
git push -u origin notes/packet-walk
```

Use `python3` or `py` if needed. The script checks selected lines of the reference files only. Open a pull request on GitHub and review the diff. After merging, run `git switch main` and `git pull --ff-only`. To undo a notes mistake, edit the line back and make a corrective commit so the history remains visible.
