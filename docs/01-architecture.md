# Lab Architecture

This document explains how the SOC lab is designed and why.

## Design goals

- **Isolated** — attacks never leave the lab. All VMs sit on a host-only / internal virtual network with no route to the real network or internet (except a controlled NAT adapter for updates, disabled during attack exercises).
- **Realistic telemetry** — endpoints produce the same kinds of logs a real environment does (Windows Event Logs + Sysmon, Linux auditd/syslog).
- **Reproducible** — anyone can rebuild it from the [setup guide](02-setup-guide.md).

## Components

| Component | Role | OS / Tool |
|---|---|---|
| **Attacker** | Launches simulated attacks | Kali Linux |
| **Windows endpoint** | Monitored "victim" workstation | Windows 10/11 Eval + Sysmon |
| **Linux endpoint** | Monitored server | Ubuntu Server + auditd |
| **SIEM** | Collects logs, runs detections, raises alerts | Wazuh / Splunk Free / Elastic |

## Network diagram

```mermaid
flowchart TB
    subgraph host["Host machine (your laptop)"]
        subgraph vnet["Host-only virtual network 10.10.10.0/24"]
            kali["Kali Linux<br/>10.10.10.5<br/>🔴 attacker"]
            win["Windows + Sysmon<br/>10.10.10.10<br/>🟦 endpoint"]
            lin["Ubuntu + auditd<br/>10.10.10.20<br/>🟦 endpoint"]
            siem["SIEM<br/>10.10.10.100<br/>🟩 monitoring"]
        end
    end

    kali -. attacks .-> win
    kali -. attacks .-> lin
    win == logs ==> siem
    lin == logs ==> siem
```

## Data flow

1. Endpoints (Windows, Linux) generate logs locally.
2. An agent/forwarder ships those logs to the **SIEM**.
3. The SIEM normalises the logs and runs **detection rules** against them.
4. Matching activity raises an **alert**.
5. The **analyst** (you) investigates the alert, pivots through related logs, and writes an [incident report](../incident-reports/).

## Minimum host requirements

| Resource | Minimum | Comfortable |
|---|---|---|
| RAM | 8 GB | 16 GB+ |
| Disk (SSD) | 100 GB free | 150 GB+ |
| CPU | Dual-core w/ virtualization | Quad-core+ |

> Tip: if the host is tight on RAM, run the SIEM + one target at a time rather than all VMs at once.
