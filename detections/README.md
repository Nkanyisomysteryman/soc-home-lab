# Detections

Detection rules written in [Sigma](https://github.com/SigmaHQ/sigma) — a generic, SIEM-neutral format. One rule file = one detection, each mapped to a [MITRE ATT&CK](https://attack.mitre.org/) technique.

## Why Sigma?

Writing detections in Sigma means they aren't locked to one product. The same rule converts to Splunk SPL, Elastic KQL/EQL, Wazuh, Microsoft Sentinel, and more — which is exactly how detection engineering works in the real world.

## Rules

| File | Detects | MITRE | Level |
|---|---|---|---|
| [ssh-brute-force.yml](sigma/ssh-brute-force.yml) | Repeated failed SSH logins | T1110 | medium |
| [suspicious-powershell.yml](sigma/suspicious-powershell.yml) | Encoded / download PowerShell | T1059.001 | high |
| [new-local-admin.yml](sigma/new-local-admin.yml) | New account / added to Administrators | T1136.001 | high |

## Converting a rule to your SIEM

```bash
pip install sigma-cli

# Splunk
sigma convert -t splunk sigma/ssh-brute-force.yml

# Elastic (Lucene)
sigma convert -t lucene sigma/ssh-brute-force.yml
```

Paste the output into your SIEM as a saved search / detection rule.
