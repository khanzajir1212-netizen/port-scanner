#!/usr/bin/env python3
"""
Simple TCP Port Scanner
Scans a target host for open TCP ports on a given range.

For educational use only. Only scan systems you own or have permission to test.

Author: Zajir Khan
"""

import socket
import argparse
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed

# Common service names for well-known ports
COMMON_SERVICES = {
    21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP",
    53: "DNS", 80: "HTTP", 110: "POP3", 111: "RPC",
    135: "MSRPC", 139: "NetBIOS", 143: "IMAP", 443: "HTTPS",
    445: "SMB", 993: "IMAPS", 995: "POP3S", 1723: "PPTP",
    3306: "MySQL", 3389: "RDP", 5900: "VNC", 8080: "HTTP-Proxy"
}


def scan_port(target, port, timeout=1):
    """Attempt a TCP connection. Return (port, True) if open."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            result = s.connect_ex((target, port))
            if result == 0:
                return port, True
    except (socket.gaierror, socket.error):
        pass
    return port, False


def resolve_target(target):
    """Resolve hostname to IP address."""
    try:
        ip = socket.gethostbyname(target)
        return ip
    except socket.gaierror:
        return None


def scan_range(target, start_port, end_port, threads=100, timeout=1):
    """Scan a range of ports concurrently."""
    open_ports = []
    total = end_port - start_port + 1

    print(f"\nScanning {total} ports on {target}...\n")

    with ThreadPoolExecutor(max_workers=threads) as executor:
        futures = {
            executor.submit(scan_port, target, port, timeout): port
            for port in range(start_port, end_port + 1)
        }
        for future in as_completed(futures):
            port, is_open = future.result()
            if is_open:
                service = COMMON_SERVICES.get(port, "Unknown")
                print(f"  [OPEN] Port {port:5d}  ({service})")
                open_ports.append((port, service))

    return sorted(open_ports)


def main():
    parser = argparse.ArgumentParser(
        description="Simple TCP Port Scanner — only use on systems you own or have permission to test."
    )
    parser.add_argument("target", help="Target hostname or IP (e.g. 127.0.0.1 or scanme.nmap.org)")
    parser.add_argument("-s", "--start", type=int, default=1, help="Start port (default: 1)")
    parser.add_argument("-e", "--end", type=int, default=1024, help="End port (default: 1024)")
    parser.add_argument("-t", "--threads", type=int, default=100, help="Threads (default: 100)")
    parser.add_argument("--timeout", type=float, default=1.0, help="Socket timeout (default: 1.0s)")
    args = parser.parse_args()

    # Validate
    if not (1 <= args.start <= 65535 and 1 <= args.end <= 65535):
        print("Error: ports must be between 1 and 65535.")
        return
    if args.start > args.end:
        print("Error: start port must be less than or equal to end port.")
        return

    # Resolve target
    ip = resolve_target(args.target)
    if not ip:
        print(f"Error: could not resolve '{args.target}'.")
        return

    print("=" * 55)
    print("  TCP Port Scanner")
    print("=" * 55)
    print(f"  Target:   {args.target} ({ip})")
    print(f"  Ports:    {args.start}-{args.end}")
    print(f"  Started:  {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 55)

    start_time = datetime.now()
    open_ports = scan_range(ip, args.start, args.end, args.threads, args.timeout)
    elapsed = (datetime.now() - start_time).total_seconds()

    print("\n" + "=" * 55)
    print(f"  Scan complete in {elapsed:.2f} seconds")
    print(f"  Open ports: {len(open_ports)}")
    print("=" * 55)

    if open_ports:
        print("\nSummary of open ports:")
        for port, service in open_ports:
            print(f"  {port:5d}/tcp   {service}")


if __name__ == "__main__":
    main()
