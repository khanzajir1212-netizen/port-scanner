# Simple TCP Port Scanner

A lightweight, multi-threaded TCP port scanner written in Python. Identifies open ports on a target host and labels common services.

## ⚠️ Legal Notice

**Only scan systems you own or have explicit written permission to test.** Unauthorized port scanning can violate computer-fraud laws including the U.S. CFAA. For practice, use [scanme.nmap.org](http://scanme.nmap.org) (provided by the Nmap project for testing) or a local VM you control.

## Features

- **Multi-threaded scanning** — uses `ThreadPoolExecutor` for fast concurrent connections
- **Service identification** — labels well-known ports (HTTP, SSH, SMB, etc.)
- **Configurable port range and timeout** — scan any range from 1-65535
- **DNS resolution** — accepts hostnames or IP addresses
- **Clean output** — shows open ports as they're discovered plus a summary

## Demo

```
=======================================================
  TCP Port Scanner
=======================================================
  Target:   scanme.nmap.org (45.33.32.156)
  Ports:    1-1024
  Started:  2026-05-19 14:30:12
=======================================================

Scanning 1024 ports on 45.33.32.156...

  [OPEN] Port    22  (SSH)
  [OPEN] Port    80  (HTTP)

=======================================================
  Scan complete in 4.32 seconds
  Open ports: 2
=======================================================
```

## Installation

No dependencies — uses only the Python standard library.

```bash
git clone https://github.com/khanzajir1212-netizen/port-scanner.git
cd port-scanner
python3 port_scanner.py 127.0.0.1
```

## Usage

```bash
# Scan default ports (1-1024) on localhost
python3 port_scanner.py 127.0.0.1

# Scan a specific range
python3 port_scanner.py 192.168.1.1 -s 1 -e 65535

# Adjust thread count and timeout
python3 port_scanner.py example.com -s 20 -e 100 -t 200 --timeout 0.5
```

### Arguments

| Flag | Description | Default |
|------|-------------|---------|
| `target` | Hostname or IP to scan (required) | — |
| `-s`, `--start` | Start port | 1 |
| `-e`, `--end` | End port | 1024 |
| `-t`, `--threads` | Number of concurrent threads | 100 |
| `--timeout` | Socket timeout in seconds | 1.0 |

## How It Works

The scanner uses `socket.connect_ex()` to attempt a TCP handshake on each port. A return code of `0` means the connection succeeded — the port is open. Multiple threads run scans in parallel via `ThreadPoolExecutor` to dramatically speed things up vs. a sequential scan.

## Why I Built This

Built while studying CCNA and Network+ at Collin College. Understanding what a port scan looks like from the inside helped me understand how attackers do recon and why firewall rules matter — concepts I've since seen reinforced in my Firewalls & Network Security and Intrusion Detection courses.

## Future Improvements

- [ ] UDP scanning support
- [ ] Banner grabbing on open ports
- [ ] Output to JSON/CSV for reporting
- [ ] OS fingerprinting via TTL analysis
- [ ] Rate limiting to avoid IDS triggers

## Author

**Zajir Khan** — Cybersecurity Student at Collin College  
GitHub: [@khanzajir1212-netizen](https://github.com/khanzajir1212-netizen)
