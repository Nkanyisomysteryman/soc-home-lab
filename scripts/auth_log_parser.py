#!/usr/bin/env python3
"""
auth_log_parser.py - Detect SSH brute-force activity in a Linux auth log.

A small SOC helper that parses /var/log/auth.log (or any file in that format),
counts failed SSH logins per source IP, and flags any source that exceeds a
threshold within a sliding time window. Also reports successful logins that
immediately follow a failure burst -- the high-value "possible compromise" signal.

Usage:
    python3 auth_log_parser.py /var/log/auth.log
    python3 auth_log_parser.py auth.log --threshold 10 --window 60
"""

import argparse
import re
import sys
from collections import defaultdict
from datetime import datetime, timedelta

# Syslog line example:
# Dec  3 14:01:58 ubuntu sshd[2841]: Failed password for labuser from 10.10.10.5 port 51234 ssh2
FAILED_RE = re.compile(
    r"^(?P<ts>\w{3}\s+\d+\s+\d{2}:\d{2}:\d{2}).*"
    r"Failed password for (?:invalid user )?(?P<user>\S+) from (?P<ip>\d+\.\d+\.\d+\.\d+)"
)
ACCEPTED_RE = re.compile(
    r"^(?P<ts>\w{3}\s+\d+\s+\d{2}:\d{2}:\d{2}).*"
    r"Accepted password for (?P<user>\S+) from (?P<ip>\d+\.\d+\.\d+\.\d+)"
)


def parse_ts(ts: str, year: int) -> datetime:
    """Parse a syslog timestamp (which has no year) into a datetime."""
    return datetime.strptime(f"{year} {ts}", "%Y %b %d %H:%M:%S")


def parse_file(path: str):
    """Return (failures, successes) as lists of (datetime, ip, user)."""
    year = datetime.now().year
    failures, successes = [], []
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            for line in fh:
                m = FAILED_RE.search(line)
                if m:
                    failures.append((parse_ts(m["ts"], year), m["ip"], m["user"]))
                    continue
                m = ACCEPTED_RE.search(line)
                if m:
                    successes.append((parse_ts(m["ts"], year), m["ip"], m["user"]))
    except FileNotFoundError:
        sys.exit(f"[!] File not found: {path}")
    return failures, successes


def find_bruteforce(failures, threshold: int, window: int):
    """Flag IPs with > threshold failures inside any `window`-second span."""
    by_ip = defaultdict(list)
    for ts, ip, user in failures:
        by_ip[ip].append((ts, user))

    alerts = []
    for ip, events in by_ip.items():
        events.sort()
        times = [e[0] for e in events]
        # sliding window
        start = 0
        for end in range(len(times)):
            while times[end] - times[start] > timedelta(seconds=window):
                start += 1
            count = end - start + 1
            if count > threshold:
                alerts.append({
                    "ip": ip,
                    "count": len(events),
                    "burst": count,
                    "first": times[0],
                    "last": times[-1],
                    "users": sorted({u for _, u in events}),
                })
                break
    return alerts


def main():
    ap = argparse.ArgumentParser(description="Detect SSH brute-force in an auth log.")
    ap.add_argument("logfile", help="Path to auth.log")
    ap.add_argument("--threshold", type=int, default=10,
                    help="Failures within the window to trigger an alert (default 10)")
    ap.add_argument("--window", type=int, default=60,
                    help="Sliding window in seconds (default 60)")
    args = ap.parse_args()

    failures, successes = parse_file(args.logfile)
    print(f"[i] Parsed {len(failures)} failed and {len(successes)} successful logins.\n")

    alerts = find_bruteforce(failures, args.threshold, args.window)
    if not alerts:
        print("[+] No brute-force activity detected.")
    else:
        print(f"[!] {len(alerts)} brute-force source(s) detected:\n")
        for a in alerts:
            print(f"  Source IP : {a['ip']}")
            print(f"  Failures  : {a['count']} total ({a['burst']} in {args.window}s)")
            print(f"  Window    : {a['first']} -> {a['last']}")
            print(f"  Users     : {', '.join(a['users'])}")
            # Did a success follow from the same IP? -> possible compromise
            follow = [s for s in successes if s[1] == a["ip"] and s[0] >= a["first"]]
            if follow:
                ts, ip, user = follow[0]
                print(f"  ⚠️  SUCCESSFUL login from this IP as '{user}' at {ts} "
                      f"-- POSSIBLE COMPROMISE")
            print()


if __name__ == "__main__":
    main()
