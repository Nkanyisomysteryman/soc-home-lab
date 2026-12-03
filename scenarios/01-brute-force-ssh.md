# Scenario 01: SSH Brute Force

| | |
|---|---|
| **MITRE ATT&CK** | T1110 – Brute Force |
| **Target** | Ubuntu endpoint (10.10.10.20) |
| **Detection rule** | [ssh-brute-force.yml](../detections/sigma/ssh-brute-force.yml) |
| **Severity** | Medium |

## 1. Objective

Simulate an attacker trying to guess SSH credentials against the Linux server, and detect the flood of failed logins in the SIEM.

## 2. Attack simulation

From the Kali attacker, run a dictionary attack with Hydra against SSH:

```bash
# -l: username to try   -P: password wordlist   target service
hydra -l labuser -P /usr/share/wordlists/rockyou.txt ssh://10.10.10.20 -t 4
```

This produces many rapid failed authentication attempts from `10.10.10.5`.

## 3. Telemetry generated

Each failed attempt writes to `/var/log/auth.log` on the target, e.g.:

```
Failed password for labuser from 10.10.10.5 port 51234 ssh2
```

The SIEM agent forwards these auth events for analysis.

## 4. Detection

The [ssh-brute-force](../detections/sigma/ssh-brute-force.yml) rule fires when a single source IP produces **more than 10 failed logins in one minute**.

![SSH brute-force alert in the SIEM](../assets/sc01-alert.png)

> _Replace the image above with a screenshot of your SIEM alert._

## 5. Investigation

Pivoting on the alert, I confirmed:
- **Source IP:** 10.10.10.5 (the Kali box)
- **Target account:** `labuser`
- **Volume:** 100+ failed attempts in under a minute
- **Result:** no matching successful login (EventID / "Accepted password" absent) → the attack failed to gain access.

Checking for a successful login immediately after the burst is the critical step — it's the difference between "attempted" and "compromised."

## 6. Findings & response

A brute-force attempt occurred against `labuser` from 10.10.10.5. It did **not** succeed. Real-world response:
- Block the source IP at the firewall.
- Enforce key-based SSH auth and disable password login.
- Deploy `fail2ban` to auto-ban repeat offenders.
- Confirm no successful authentication followed.

## 7. Lessons learned

- Threshold of 10/min is a reasonable starting point; tune per environment to cut noise from users fat-fingering passwords.
- Pair this detection with an alert for a **successful login right after many failures** — that's the high-value signal.
