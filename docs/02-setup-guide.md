# Setup Guide

Step-by-step build instructions. Follow in order. Times are approximate.

> Replace the SIEM section with whichever SIEM you chose. The rest is the same.

## 0. Prerequisites (~15 min)

- A host machine meeting the [requirements](01-architecture.md#minimum-host-requirements).
- Virtualization enabled in BIOS/UEFI (often on by default; look for "VT-x" / "AMD-V" / "SVM").
- Downloaded installers (links in each step below).

## 1. Install virtualization software (~15 min)

Pick one:
- **VirtualBox** — https://www.virtualbox.org (free, beginner-friendly)
- **VMware Workstation Player** — free for personal use

Install it and create a **Host-only network** named something like `10.10.10.0/24`. All lab VMs attach to this network so they can talk to each other but not to the outside world.

## 2. Build the SIEM (~45 min)

> Example: **Wazuh** (single-node, all-in-one). Swap for Splunk Free or Elastic if preferred.

1. Create an Ubuntu Server VM (2 vCPU, 4 GB RAM, 50 GB disk). Static IP `10.10.10.100`.
2. Install Wazuh using the official quickstart:
   ```bash
   curl -sO https://packages.wazuh.com/4.x/wazuh-install.sh
   sudo bash ./wazuh-install.sh -a
   ```
3. Note the generated admin password. Log into the dashboard at `https://10.10.10.100`.

## 3. Build the Windows endpoint (~45 min)

1. Download a **free Windows evaluation VM** from Microsoft (search "Windows 10/11 evaluation VM"). Import it.
2. Set a static IP `10.10.10.10` on the host-only network.
3. Install **Sysmon** with a good config (SwiftOnSecurity's config is a popular starting point):
   ```powershell
   # From an elevated PowerShell prompt
   Invoke-WebRequest -Uri https://download.sysinternals.com/files/Sysmon.zip -OutFile Sysmon.zip
   Expand-Archive Sysmon.zip
   .\Sysmon\Sysmon64.exe -accepteula -i sysmonconfig.xml
   ```
4. Install the SIEM agent (e.g. Wazuh agent) and point it at `10.10.10.100`.
5. Confirm Windows Event Logs + Sysmon logs are arriving in the SIEM dashboard.

## 4. Build the Linux endpoint (~30 min)

1. Create an Ubuntu Server VM. Static IP `10.10.10.20`.
2. Ensure `auditd` and SSH are installed:
   ```bash
   sudo apt update && sudo apt install -y auditd openssh-server
   ```
3. Install the SIEM agent and point it at `10.10.10.100`.
4. Confirm auth logs (`/var/log/auth.log`) are arriving in the SIEM.

## 5. Build the attacker (~20 min)

1. Download **Kali Linux** VM image from https://www.kali.org/get-kali/ and import it.
2. Set a static IP `10.10.10.5` on the host-only network.
3. Verify it can reach the targets:
   ```bash
   ping 10.10.10.10   # Windows
   ping 10.10.10.20   # Linux
   ```

## 6. Load the detections (~10 min)

The Sigma rules in [`/detections/sigma`](../detections/sigma) are SIEM-neutral. Convert them to your SIEM's format with [`sigma-cli`](https://github.com/SigmaHQ/sigma-cli):

```bash
pip install sigma-cli
# Example: convert to Splunk SPL
sigma convert -t splunk detections/sigma/ssh-brute-force.yml
```

Then add the converted query/rule to your SIEM.

## 7. Verify end to end

Run [Scenario 01](../scenarios/01-brute-force-ssh.md). If the brute-force attack raises an alert in your SIEM, the whole pipeline works. 🎉

## Snapshots

Take a VM **snapshot** of each machine in a clean state once everything works. After an exercise you can roll back instantly.
