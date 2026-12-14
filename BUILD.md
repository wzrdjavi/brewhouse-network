# Build Store 01

1. Open a blank Packet Tracer project. Place a 2911, a 2960-24TT, two PC-PT devices, an AccessPoint-PT, a Smartphone-PT and a Server-PT. Rename them using the diagram. Use automatic cabling or straight-through to the switch and crossover for the direct router–server link. Verify the ports below.

| From | To |
|---|---|
| SW1 Gi0/1 | R1 G0/0 |
| SW1 Fa0/1 | Register FastEthernet0 |
| SW1 Fa0/2 | Staff FastEthernet0 |
| SW1 Fa0/3 | AP wired Port 0 |
| R1 G0/1 | Menu FastEthernet0 |

2. First try configuring the three VLANs and the uplink from memory. Predict which port will carry tagged frames. Compare with configs/SW1.txt. To use the reference files directly, start on fresh devices, decline the initial setup dialog and press Enter. Paste SW1 then R1 into their respective CLI tabs in small blocks from the user prompt. Check for errors after each block. Run `copy running-config startup-config` on each and accept the default filename.
3. In Desktop → IP Configuration set the register to 10.10.10.2, mask 255.255.255.240, gateway 10.10.10.1. Set staff to DHCP. Set the server to 192.0.2.10, mask 255.255.255.0, gateway 192.0.2.1. Enable Services → HTTP and edit index.html to read “BrewHouse • Espresso $3”.
4. On the AP wireless interface set SSID BrewHouse-Guest and WPA2-PSK with AES. Use a disposable lab-only passphrase. Match the phone's Wireless0 settings and select DHCP. Keep the AP in bridge mode. For a wired troubleshooting control, temporarily replace the AP with a DHCP PC on Fa0/3.
5. Save Store01.pkt locally. Run the results sheet. Record your Packet Tracer version and capture the topology, CLI output and test evidence. Use only simulated data and check the saved project for secrets before sharing.

**Explain it back** — When a phone requests the menu, whose MAC address does it resolve first? Where does VLAN 30 tagging begin? Why can a browser load the menu even when a ping to the same server fails?
