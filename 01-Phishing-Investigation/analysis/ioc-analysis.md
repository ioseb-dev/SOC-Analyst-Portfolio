# IOC Analysis – Suspicious Email
## What I checked
For this project,I analyzed a fictional email that looks like a phishing attempt.
I checked the sender,Reply-To address, message text and the link inside the email. I also used my Python script to extract possible IOCs.
**Ticket:** SOC-001  
**Type:** Suspicious email  
**Severity:** Medium (initial assessment)
## What I found
| Indicator | My observation |
|---|---|
| security-alert@example.com | Email sender |
| support@example.net | Reply-To address is different from the sender's domain |
| http://example.com/account-verification | Link uses HTTP, not HTTPS |
| 192.0.2.10 | IP address found in the email |
## Why the email looked suspicious
A few things caught my attention:
- The subject uses the word "URGENT" to make the recipient react quickly.
- The message threatens to suspend the user's account.
- It asks the recipient to verify their identity through a link.
- The Reply-To address has a different domain from the sender.
- The link uses HTTP, which does not provide encrypted communication.
None of these points alone proves that an email is malicious, but together they are reasons to investigate further.
## IOC check
My Python script extracted the email addresses, URL and IP address from the sample.
One important thing I noticed is that the indicators use example domains and a reserved