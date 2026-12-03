# Incident Report: <short title>

| Field | Value |
|---|---|
| **Report ID** | IR-YYYY-NN |
| **Date/Time detected** | YYYY-MM-DD HH:MM (SAST) |
| **Analyst** | <your name> |
| **Severity** | Low / Medium / High / Critical |
| **Status** | Open / Investigating / Contained / Closed |
| **MITRE ATT&CK** | Txxxx – <technique> |

## Executive summary

2–3 sentences, plain language, for a non-technical reader. What happened, what was affected, what was done.

## Timeline

| Time (SAST) | Event |
|---|---|
| HH:MM | Alert raised by <detection> |
| HH:MM | Analyst began triage |
| HH:MM | <finding> |
| HH:MM | Containment action |

## Detection

- **How it was detected:** <rule / alert>
- **Data source(s):** <Sysmon EID 1, auth.log, Security 4720, …>

## Investigation & analysis

What you found, with evidence (log excerpts, IPs, accounts, hosts). Explain your reasoning and how you scoped the incident.

```
# relevant log excerpt(s)
```

## Impact

- **Systems affected:**
- **Accounts affected:**
- **Data at risk:**
- **Confirmed compromise?** Yes / No

## Response & containment

Actions taken (or that would be taken): block, isolate, disable, reset, etc.

## Root cause

How the activity started and why it was possible.

## Recommendations

Concrete steps to prevent recurrence and improve detection.

## Indicators of Compromise (IOCs)

| Type | Value |
|---|---|
| IP | |
| Account | |
| Hash | |
| Hostname | |
