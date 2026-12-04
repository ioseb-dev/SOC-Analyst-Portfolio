# Phishing Email Investigation
## About this project
This is my first cybersecurity project for my SOC Analyst portfolio.

I wanted to practice how a Tier 1 SOC Analyst might investigate a suspicious email. I created a fictional phishing email and used Python to analyze it and extract possible Indicators of Compromise (IOCs).

I'm still learning Python and cybersecurity, so I built this project to improve my practical skills.

## What I did
- Created a fictional suspicious email.
- Checked the sender and Reply-To addresses.
- Looked for suspicious words and phrases.
- Checked whether the email contained an HTTP link.
- Used Python to extract email addresses, URLs, and IP addresses.
- Saved the extracted indicators in a JSON file.
- Wrote a short investigation report.
## Tools I used
- Python 3
- Visual Studio Code
- macOS Terminal
- Regular Expressions
- JSON
## Project structure
```text
01-Phishing-Investigation/
├── sample-emails/
├── scripts/
│   ├── ioc_extractor.py
│   └── email_analyzer.py
├── analysis/
│   ├── ioc-analysis.md
│   └── ioc-results.json
├── incident-reports/
├── screenshots/
└── README.md
```
## How to run
Open the project folder in Terminal and run:

```bash
python3 scripts/ioc_extractor.py
python3 scripts/email_analyzer.py
```

The first script extracts indicators and saves them to `analysis/ioc-results.json`.

The second script checks the email for suspicious characteristics and prints the results in the terminal.
## What I found
The email analyzer detected 5 suspicious characteristics:
1. Urgent language.
2. An account suspension threat.
3. A request to verify identity.
4. An unencrypted HTTP link.
5. Different sender and Reply-To email domains.
The IOC extractor found email addresses, a URL, and an IP address in the sample email.
## What I learned
While working on this project, I practiced:
- Reading and analyzing email content.
- Understanding what IOCs are.
- Using Python Regex to find indicators.
- Working with JSON files.
- Recognizing common phishing techniques.
- Writing a basic SOC investigation report.
## Important note
This is a fictional training project, not an investigation of a real phishing attack. The domains and IP address used in the sample are reserved for examples and documentation. The extracted indicators have not been confirmed malicious.