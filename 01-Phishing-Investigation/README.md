# Phishing Email Investigation

**SOC Analyst Portfolio | Tier 1 Security Investigation | Python**

## Overview

This project simulates a basic phishing email investigation performed by a Tier 1 Security Operations Center (SOC) Analyst.

The goal was to practice identifying suspicious email characteristics, extracting Indicators of Compromise (IOCs), and documenting investigation findings using Python.

I created a fictional phishing email and developed Python scripts to automate basic email analysis and IOC extraction.

This project is part of my ongoing journey toward becoming a SOC Analyst.

## Investigation Objectives

The investigation focused on identifying common phishing indicators and extracting potentially relevant information from a suspicious email.

The following activities were performed:

- Created a fictional phishing email for investigation.
- Examined sender and Reply-To email addresses.
- Identified suspicious language and social engineering techniques.
- Checked for unencrypted HTTP links.
- Extracted email addresses, URLs, and IP addresses using Python.
- Stored extracted IOCs in JSON format.
- Documented findings in a SOC-style incident report.

## Tools & Technologies

| Tool | Purpose |
|---|---|
| Python 3 | Email analysis and IOC extraction |
| Regular Expressions (Regex) | Identifying indicators in email content |
| JSON | Storing extracted IOCs |
| Visual Studio Code | Python development |
| macOS Terminal | Executing scripts |

## Project Structure

```text
01-Phishing-Investigation/
│
├── sample-emails/
│
├── scripts/
│   ├── ioc_extractor.py
│   └── email_analyzer.py
│
├── analysis/
│   ├── ioc-analysis.md
│   └── ioc-results.json
│
├── incident-reports/
│
├── screenshots/
│
└── README.md
```

## Investigation Process

### 1. Email Analysis

Examined the fictional email for common phishing characteristics, including:

- Urgent or threatening language.
- Requests to verify account information.
- Suspicious sender and Reply-To address mismatches.
- Unencrypted HTTP links.

### 2. IOC Extraction

Developed a Python script (`ioc_extractor.py`) using regular expressions to identify and extract:

- Email addresses.
- URLs.
- IP addresses.

The extracted indicators are saved in a structured JSON file for further analysis.

### 3. Automated Email Analysis

Developed a second Python script (`email_analyzer.py`) to identify suspicious characteristics in the email.

The script checks for suspicious phrases, account suspension threats, identity verification requests, HTTP links, and differences between sender and Reply-To domains.

### 4. Investigation Documentation

Documented the investigation findings and extracted indicators in Markdown and JSON formats.

A SOC-style incident report was also created to summarize the suspicious characteristics identified during the investigation.

## Key Findings

The automated email analysis identified five suspicious characteristics:

1. Urgent language intended to pressure the recipient.
2. An account suspension threat.
3. A request to verify personal information.
4. An unencrypted HTTP link.
5. Different sender and Reply-To email domains.

The IOC extraction script successfully identified email addresses, a URL, and an IP address in the sample email.

**Initial Assessment:** Suspicious email requiring further investigation.

The identified characteristics indicate potential phishing activity but do not independently confirm that the email or extracted indicators are malicious.

## Skills Demonstrated

Through this project, I gained practical experience with:

- Basic phishing email investigation.
- Identifying social engineering techniques.
- Understanding Indicators of Compromise (IOCs).
- Python scripting for security analysis.
- Regular expressions for data extraction.
- JSON data handling.
- Basic SOC investigation methodology.
- Security incident documentation.

## How to Run

**Requirements:** Python 3.

Clone the repository:

```bash
git clone https://github.com/ioseb-dev/SOC-Analyst-Portfolio.git
```

Navigate to the project directory:

```bash
cd SOC-Analyst-Portfolio/01-Phishing-Investigation
```

Run the IOC extraction script:

```bash
python3 scripts/ioc_extractor.py
```

Run the email analysis script:

```bash
python3 scripts/email_analyzer.py
```

The IOC extraction script saves the identified indicators to:

```text
analysis/ioc-results.json
```

The email analyzer displays its findings in the terminal.

## Important Disclaimer

This is a fictional cybersecurity training project created for educational purposes.

The sample email, domains, and IP addresses are reserved for documentation and testing purposes.

No real phishing campaign was investigated, and the extracted indicators have not been independently verified as malicious.

## Author

**Ioseb**

Aspiring SOC Analyst | Cybersecurity Enthusiast

GitHub: https://github.com/ioseb-dev

This project is part of my SOC Analyst Portfolio, where I document practical exercises and continuously develop my skills in cybersecurity, networking, Linux, and Python.