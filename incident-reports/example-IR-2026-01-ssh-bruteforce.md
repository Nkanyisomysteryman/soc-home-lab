# Incident Report: SSH Brute-Force Against Linux Server

| Field | Value |
|---|---|
| **Report ID** | IR-2026-01 |
| **Date/Time detected** | 2026-12-03 14:02 (SAST) |
| **Analyst** | SOC Home Lab |
| **Severity** | Medium |
| **Status** | Closed |
| **MITRE ATT&CK** | T1110 – Brute Force |

## Executive summary

At 14:02 SAST the SIEM alerted on a burst of failed SSH logins against the Linux server (10.10.10.20) from a single internal host (10.10.10.5). Investigation confirmed a brute-force attempt against the `labuser` account. The attack **did not succeed** — no successful authentication followed. The source was blocked and password-based SSH was disabled.

## Timeline

| Time (SAST) | Event |
|---|---|
| 14:01 | Attacker begins Hydra dictionary attack from 10.10.10.5 |
| 14:02 | SIEM rule "SSH Brute Force Attempt" fires (>10 failures/min) |
| 14:03 | Analyst begins triage |
| 14:07 | Confirmed no successful login; attack failed |
| 14:10 | Source IP blocked; password auth disabled |
| 14:15 | Incident closed |

## Detection

- **How it was detected:** Sigma rule [ssh-brute-force.yml](../detections/sigma/ssh-brute-force.yml)
- **Data source(s):** Linux `auth` service (`/var/log/auth.log`)

## Investigation & analysis

The alert showed 100+ failed authentications in under a minute from 10.10.10.5, all targeting `labuser`:

```
Dec  3 14:01:58 ubuntu sshd[2841]: Failed password for labuser from 10.10.10.5 port 51234 ssh2
Dec  3 14:01:58 ubuntu sshd[2843]: Failed password for labuser from 10.10.10.5 port 51236 ssh2
... (repeated) ...
```

I searched the same window for `Accepted password` / successful logins from that IP and found **none**, confirming the brute force did not break in.

## Impact

- **Systems affected:** Ubuntu server 10.10.10.20 (login availability only)
- **Accounts affected:** `labuser` (targeted, not compromised)
- **Data at risk:** None
- **Confirmed compromise?** No

## Response & containment

- Blocked 10.10.10.5 at the host firewall.
- Disabled SSH password authentication (key-based only).
- Installed `fail2ban` to auto-ban repeated failures.

## Root cause

SSH was exposed with password authentication enabled and no rate-limiting, allowing unlimited rapid guesses.

## Recommendations

- Enforce key-based authentication everywhere.
- Deploy `fail2ban` / rate-limiting on all SSH hosts.
- Alert specifically on a successful login following a failure burst.

## Indicators of Compromise (IOCs)

| Type | Value |
|---|---|
| IP | 10.10.10.5 |
| Account | labuser (targeted) |
| Hostname | ubuntu (10.10.10.20) |
