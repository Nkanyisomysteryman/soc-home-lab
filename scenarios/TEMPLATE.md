# Scenario NN: <Attack name>

> Copy this file to start a new scenario. Fill in each section. Add screenshots to `/assets`.

| | |
|---|---|
| **MITRE ATT&CK** | Txxxx – <technique name> |
| **Target** | <Windows / Linux endpoint> |
| **Detection rule** | [<rule>.yml](../detections/sigma/<rule>.yml) |
| **Severity** | <low / medium / high> |

## 1. Objective

What attack am I simulating, and what should the SOC detect?

## 2. Attack simulation

The exact commands run from the attacker (Kali) machine.

```bash
# commands here
```

## 3. Telemetry generated

What logs/events this produced, and where (which log source, which Event IDs).

## 4. Detection

The detection logic that caught it (link the Sigma rule) and a screenshot of the alert.

![alert](../assets/scNN-alert.png)

## 5. Investigation

How I pivoted through the logs: source IP, timeline, what the attacker touched, scope.

## 6. Findings & response

What I concluded and what a real response would be (block IP, disable account, isolate host, etc.).

## 7. Lessons learned

What I'd tune to reduce false positives / improve detection.
