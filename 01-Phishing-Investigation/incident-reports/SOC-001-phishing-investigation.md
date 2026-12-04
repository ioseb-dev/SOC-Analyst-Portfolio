# SOC-001 – Phishing Email Investigation

## 1. Incident Information

- **Incident ID:** SOC-001
- **Incident Type:** Suspected Phishing
- **Initial Severity:** Medium
- **Status:** Investigated – Training Simulation
- **Analyst Role:** SOC Analyst Tier 1

## 2. Incident Description

A simulated employee email was received containing an urgent account suspension warning.

The email requested identity verification through a provided URL.

## 3. Investigation Process

The following actions were performed:

1. Examined the sender and Reply-To addresses.
2. Reviewed the email subject and message body.
3. Extracted email addresses, URLs and IP addresses using Python.
4. Used a second Python script to identify suspicious characteristics.
5. Documented the findings.

## 4. Findings
The investigation identified:
- Urgent language.
- Account suspension threats.
- An identity verification request.
- An HTTP URL.
- Different sender and Reply-To domains.

## 5. Indicators of Compromise

| Indicator | Type | Assessment |
|---|---|---|
| example.com | Domain | Reserved example domain |
| example.net | Domain | Reserved example domain |
| 192.0.2.10 | IP address | Reserved documentation IP |

These are fictional training indicators, not confirmed malicious infrastructure.

## 6. Risk Assessment

The email demonstrates multiple characteristics commonly associated with phishing.

The initial severity is assessed as Medium for this training scenario. There is no evidence of a successful click, credential theft or account compromise.

## 7. Recommended Actions
- Do not interact with suspicious links.
- Preserve the original email and headers.
- Verify the sender through a trusted communication channel.
- Escalate suspicious real-world messages to the security team.
- Reset credentials if compromise is subsequently confirmed.
- 
## 8. Final Conclusion
The simulated email contains several suspicious characteristics consistent with common phishing techniques.
The automated Python scripts successfully extracted indicators and identified configured warning patterns.

This exercise demonstrates basic email investigation, IOC extraction, detection logic and incident documentation.

**Environment:** Educational simulation. No real attack was performed.