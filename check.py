"""Offline reference checks only. Run from any directory."""
from pathlib import Path

base = Path(__file__).parent / "configs"
router, switch = [(base / f"{name}.txt").read_text() for name in ("R1", "SW1")]

def block(config, heading):
    return config.split(heading + "\n", 1)[1].split("\nexit", 1)[0].split("\nend", 1)[0].strip()

assert "switchport trunk allowed vlan 10,20,30" in block(switch, "interface GigabitEthernet0/1")
for port, (vid, name, mask) in enumerate([(10,"POS",240),(20,"STAFF",224),(30,"GUEST",192)], 1):
    assert block(switch, f"vlan {vid}") == f"name {name}"
    assert f"switchport access vlan {vid}" in block(switch, f"interface FastEthernet0/{port}")
    subnet = f"10.10.{vid}."
    sub = block(router, f"interface GigabitEthernet0/0.{vid}")
    assert sub.splitlines() == [f"encapsulation dot1Q {vid}", f" ip address {subnet}1 255.255.255.{mask}", f" ip access-group {name}-IN in"]
    acl = block(router, f"ip access-list extended {name}-IN")
    expected = ["permit icmp host 10.10.10.2 host 10.10.10.1 echo"]
    if vid != 10:
        assert f"ip dhcp excluded-address {subnet}1 {subnet}9" in router
        assert block(router, f"ip dhcp pool {name}") == f"network {subnet}0 255.255.255.{mask}\n default-router {subnet}1"
        source = f"{subnet}0 0.0.0.{255-mask}"
        expected = ["permit udp any eq 68 any eq 67", f"permit icmp {source} host {subnet}1 echo", f"permit tcp {source} host 192.0.2.10 eq 80"]
    assert acl.splitlines() == [expected[0]] + [" " + line for line in expected[1:] + ["deny ip any any"]]
    print(f"VLAN {vid} {name} reference checks passed")
