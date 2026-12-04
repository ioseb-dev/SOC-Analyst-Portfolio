#read the sample email
with open("sample-emails/suspicious-email.eml", "r") as file:
    email_text = file.read()
email_text = email_text.lower()
findings = []
#check the email for suspicious words and phrases
if "urgent" in email_text:
    findings.append("The email uses urgent language.")
if "suspended" in email_text:
    findings.append("The email threatens to suspend the account.")

if "verify your identity" in email_text:
    findings.append("The email asks the user to verify their identity.")
if "http://" in email_text:
    findings.append("The email contains an unencrypted HTTP link.")
#get the sender and Reply-To addresses
sender = ""
reply_to = ""
for line in email_text.splitlines():
    if line.startswith("from:"):
        sender = line
    elif line.startswith("reply-to:"):
        reply_to = line
#compare the email domains
if sender and reply_to:
    if "@" in sender and "@" in reply_to:
        sender_domain = sender.split("@")[-1].split(">")[0].strip()
        reply_domain = reply_to.split("@")[-1].split(">")[0].strip()

        if sender_domain != reply_domain:
            findings.append("The sender and Reply-To domains are different.")
#show the results
print("Email analysis")
print("--------------------")
if findings:
    for finding in findings:
        print("-", finding)
    print("\nFurther investigation is recommended.")
else:
    print("No suspicious characteristics were found.")
print("\nTotal findings:", len(findings))
