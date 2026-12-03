# Scenario 03: New Local Admin Account (Persistence)

| | |
|---|---|
| **MITRE ATT&CK** | T1136.001 – Create Account: Local Account |
| **Target** | Windows endpoint (10.10.10.10) |
| **Detection rule** | [new-local-admin.yml](../detections/sigma/new-local-admin.yml) |
| **Severity** | High |

## 1. Objective

Simulate an attacker establishing persistence after gaining access by creating a new local account and adding it to the Administrators group, then detect it.

## 2. Attack simulation

On the Windows endpoint:

```cmd
net user backdoor P@ssw0rd123! /add
net localgroup Administrators backdoor /add
```

## 3. Telemetry generated

Windows **Security** log:
- **Event ID 4720** — a user account was created.
- **Event ID 4732** — a member was added to a security-enabled local group (Administrators).

## 4. Detection

The [new-local-admin](../detections/sigma/new-local-admin.yml) rule fires on 4720 and on 4732 where the target group is Administrators.

![New local admin alert](../assets/sc03-alert.png)

> _Replace with a screenshot of your SIEM alert._

## 5. Investigation

- **New account:** `backdoor`, created at <time>.
- **Group change:** added to Administrators seconds later → clear persistence pattern.
- **Who did it:** the Security event records the acting account — was it a legitimate admin or a compromised user?
- **Correlation:** check what happened *before* (initial access) and *after* (logons using the new account).

## 6. Findings & response

A new local administrator account was created outside any change process — a strong persistence indicator. Response:
- Disable/remove the `backdoor` account.
- Investigate the account that created it (likely compromised).
- Review all logons by the rogue account.
- Determine root cause and remediate initial access.

## 7. Lessons learned

- Account creation + immediate privileged group addition is a high-fidelity signal; few false positives outside IT onboarding.
- Enrich the alert with the acting user and source host to speed triage.
