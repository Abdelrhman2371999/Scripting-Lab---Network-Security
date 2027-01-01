#!/usr/bin/env python3
"""Ping sweep and TCP port check for a small network.

Scan only networks that you own or have written permission to test.

Example:
    python network_scanner.py 192.168.1.0/28 --ports 22,80,443 --output online.txt
"""

import argparse
import ipaddress
import platform
import socket
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

MAX_HOSTS = 1024


def parse_ports(text: str) -> list[int]:
    """Turn '22,80,8000-8010' into a sorted list of ports."""
    ports = set()
    try:
        for part in text.split(","):
            first, _, last = part.partition("-")
            ports.update(range(int(first), int(last or first) + 1))
    except ValueError:
        raise argparse.ArgumentTypeError(f"invalid port list: {text!r}") from None
    if not ports or min(ports) < 1 or max(ports) > 65535:
        raise argparse.ArgumentTypeError("ports must be between 1 and 65535")
    return sorted(ports)


def is_online(ip: str) -> bool:
    """Send one ICMP echo request with the system ping command."""
    if platform.system() == "Windows":
        command = ["ping", "-n", "1", "-w", "1000", ip]
    else:
        command = ["ping", "-c", "1", ip]
    try:
        result = subprocess.run(
            command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=2
        )
    except subprocess.TimeoutExpired:
        return False
    return result.returncode == 0


def is_port_open(ip: str, port: int, timeout: float = 1.0) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(timeout)
        return sock.connect_ex((ip, port)) == 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Ping sweep and TCP port check.")
    parser.add_argument("network", help="IPv4 address or CIDR, such as 192.168.1.0/24")
    parser.add_argument("--ports", type=parse_ports, default=parse_ports("22,80,443"),
                        help="ports to check, such as 22,80,8000-8010")
    parser.add_argument("--output", help="write online hosts to this file")
    parser.add_argument("--skip-ping", action="store_true",
                        help="check ports even if a host does not answer ping")
    args = parser.parse_args()

    try:
        network = ipaddress.IPv4Network(args.network, strict=False)
    except ValueError as error:
        parser.error(str(error))
    if network.num_addresses > MAX_HOSTS:
        parser.error(f"network is too large, the limit is {MAX_HOSTS} addresses")

    hosts = [str(ip) for ip in network.hosts()]
    with ThreadPoolExecutor(max_workers=50) as pool:
        if args.skip_ping:
            online = hosts
        else:
            online = [ip for ip, up in zip(hosts, pool.map(is_online, hosts)) if up]

        print(f"{len(online)} of {len(hosts)} hosts to check")
        for ip in online:
            states = pool.map(lambda port: is_port_open(ip, port), args.ports)
            open_ports = [str(p) for p, is_open in zip(args.ports, states) if is_open]
            print(f"{ip}: {', '.join(open_ports) or 'no open ports found'}")

    if args.output:
        with open(args.output, "w", encoding="utf-8") as file:
            file.writelines(f"{ip}\n" for ip in online)
    return 0


if __name__ == "__main__":
    sys.exit(main())
