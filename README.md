# 🛡️ SOC Home Lab

A hands-on Security Operations Center (SOC) lab built to practise **threat detection, log analysis, and incident response**. This repository documents the lab architecture, the detections I built, the attacks I simulated, and how I investigated them — the same workflow a SOC / blue-team analyst uses day to day.

> **Why this project exists:** Reading about security only goes so far. This lab lets me generate real malicious activity in a safe, isolated environment and then detect, investigate, and report on it — and document the whole process the way an analyst would.

---

## �‑ Contents

| Section | What's inside |
|---|---|
| [Architecture](docs/01-architecture.md) | How the lab is wired together + diagram |
| [Setup Guide](docs/02-setup-guide.md) | Step-by-step build instructions (reproducible) |
| [Detections](detections/) | Sigma detection rules I wrote |
| [Scenarios](scenarios/) | Attacks I simulated, with analysis |
| [Incident Reports](incident-reports/) | Full investigation write-ups |
| [Scripts](scripts/) | Python tooling (log parser / helper) |

---

## 🗺️ Architecture at a glance

```mermaid
flowchart LR
    subgraph attacker["🔴 Attacker"]
        kali["Kali Linux<br/>(attack tools)"]
    end
    subgraph targets["🟦 Monitored Endpoints"]
        win["Windows VM<br/>+ Sysmon"]
        lin["Linux Server VM<br/>+ auditd"]
    end
    subgraph soc["🟩 SOC"]
        siem["SIEM<br/>(log collection,<br/>detection, alerting)"]
        analyst["Analyst<br/>(investigation)"]
    end

    kali -->|simulated attacks| win
    kali -->|simulated attacks| lin
    win -->|forwards logs| siem
    lin -->|forwards logs| siem
    siem -->|alerts| analyst
```

*(GitHub renders this diagram automatically. A fuller version lives in [docs/01-architecture.md](docs/01-architecture.md).)*

---

## 🧰 Tech stack

| Layer | Tool | Notes |
|---|---|---|
| Virtualization | VirtualBox / VMware | Runs all VMs on one host |
| Attacker | Kali Linux | Pre-loaded offensive tooling |
| Target (Windows) | Windows 10/11 eval + **Sysmon** | Rich endpoint telemetry |
| Target (Linux) | Ubuntu Server + **auditd** | Linux audit logs |
| SIEM | *Wazuh / Splunk Free / Elastic* | Log aggregation + detection |
| Detection format | **Sigma** (YAML) | SIEM-neutral detection rules |
| Tooling | **Python 3** | Log parsing + reporting helper |
| Docs | **Markdown** | Everything you're reading |

> This lab is written **tool-neutral**. Each scenario shows the detection logic in [Sigma](https://github.com/SigmaHQ/sigma), which translates to Splunk SPL, Elastic KQL, Wazuh rules, and others.

---

## 🎯 Detection scenarios

Each scenario documents an attack technique, how it was simulated, the telemetry it produced, and the detection that caught it — mapped to [MITRE ATT&CK](https://attack.mitre.org/).

| # | Scenario | MITRE Technique | Detection |
|---|---|---|---|
| 01 | [SSH brute-force](scenarios/01-brute-force-ssh.md) | T1110 – Brute Force | [Sigma rule](detections/sigma/ssh-brute-force.yml) |
| 02 | [Suspicious PowerShell](scenarios/02-suspicious-powershell.md) | T1059.001 – PowerShell | [Sigma rule](detections/sigma/suspicious-powershell.yml) |
| 03 | [New local admin account](scenarios/03-new-local-admin.md) | T1136.001 – Create Account | [Sigma rule](detections/sigma/new-local-admin.yml) |

*(Use [scenarios/TEMPLATE.md](scenarios/TEMPLATE.md) to add your own.)*

---

## 🧪 Skills demonstrated

- Building and configuring a SIEM and log pipeline
- Endpoint telemetry with Sysmon / auditd
- Writing detection rules (Sigma / YAML)
- Simulating attacks and mapping them to MITRE ATT&CK
- Log analysis and threat hunting
- Incident investigation and professional reporting
- Scripting and automation in Python

---

## 🚀 Getting started

1. Read the [Architecture](docs/01-architecture.md) to understand the design.
2. Follow the [Setup Guide](docs/02-setup-guide.md) to build the lab.
3. Work through a [scenario](scenarios/) end to end.
4. Write up what you found using the [incident report template](incident-reports/IR-TEMPLATE.md).

---

## ⚠️ Disclaimer

This lab runs in an **isolated, host-only virtual network**. All attacks are performed against machines I own, inside that sandbox. Nothing here should be used against systems you do not own or have explicit written permission to test.

---

## 📄 License

[MIT](LICENSE) — free to use and adapt.
