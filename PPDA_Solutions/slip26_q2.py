# Slip 26 - Question 2: IPv4 and IPv6 extraction using regex
import re
import ipaddress

text = """Server 192.168.1.1, DNS 8.8.8.8, bad 999.10.10.10.
IPv6: 2001:0db8:85a3:0000:0000:8a2e:0370:7334, fe80::1 and ::1. Time 10:30:45."""

octet = r"(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)"
ipv4 = rf"(?<![\d.])(?:{octet}\.){{3}}{octet}(?!\.?\d)"
# candidate IPv6 text: hex groups with at least two colons
ipv6 = r"(?<![\w:])(?:[0-9A-Fa-f]{0,4}:){2,7}[0-9A-Fa-f]{0,4}(?![\w:])"

def valid_v6(s):
    try:
        ipaddress.IPv6Address(s)
        return True
    except ValueError:
        return False

print("IPv4:", re.findall(ipv4, text))
print("IPv6:", [s for s in re.findall(ipv6, text) if valid_v6(s)])
