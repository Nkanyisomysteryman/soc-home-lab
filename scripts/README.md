# Scripts

Python tooling for the lab.

## `auth_log_parser.py`

Parses a Linux `auth.log`, counts failed SSH logins per source IP, and flags brute-force bursts. If a **successful** login follows a failure burst from the same IP, it raises a "possible compromise" warning — the signal that matters most.

### Usage

```bash
python3 auth_log_parser.py /var/log/auth.log
python3 auth_log_parser.py auth.log --threshold 10 --window 60
```

### Example output

```
[i] Parsed 13 failed and 1 successful logins.

[!] 1 brute-force source(s) detected:

  Source IP : 10.10.10.5
  Failures  : 12 total (11 in 60s)
  Window    : 2026-12-03 14:01:55 -> 2026-12-03 14:02:01
  Users     : admin, labuser, root
  ⚠️  SUCCESSFUL login from this IP as 'labuser' -- POSSIBLE COMPROMISE
```

No third-party dependencies — standard library only. Requires Python 3.8+.
