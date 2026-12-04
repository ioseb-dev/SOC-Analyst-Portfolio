import re
import json
#open the sample email
file = open("sample-emails/suspicious-email.eml", "r")
email_text = file.read()
file.close()

#search for email addresses, links and IP addresses
email_addresses = re.findall(
    r'[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}',
    email_text
)
urls = re.findall(
    r'https?://[^\s<>"]+',
    email_text
)
ip_addresses = re.findall(
    r'\b(?:\d{1,3}\.){3}\d{1,3}\b',
    email_text
)
#remove duplicates and sort the results
email_addresses = sorted(set(email_addresses))
urls = sorted(set(urls))
ip_addresses = sorted(set(ip_addresses))

#put everything into one dictionary
ioc_data = {
    "email_addresses": email_addresses,
    "urls": urls,
    "ip_addresses": ip_addresses
}
#save the results in a JSON file
with open("analysis/ioc-results.json", "w") as output_file:
    json.dump(ioc_data, output_file, indent=4)

#print the results
print("IOC extraction")
print("--------------------")

print("\nEmail addresses:")
for address in email_addresses:
    print(address)

print("\nURLs:")
for url in urls:
    print(url)

print("\nIP addresses:")
for ip in ip_addresses:
    print(ip)
print("\nResults saved to analysis/ioc-results.json")


