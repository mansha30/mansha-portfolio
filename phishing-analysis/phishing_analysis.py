# Phishing Email Analysis Project

print("================================")
print("     PHISHING EMAIL ANALYZER")
print("================================")

email = input("Enter the email message: ")

print("\nAnalyzing email...")

suspicious_words = [
    "urgent",
    "verify your account",
    "click here",
    "password",
    "bank account",
    "free gift",
    "won a prize"
]
email_lower = email.lower()

found_words = []

for word in suspicious_words:
    if word in email_lower:
        found_words.append(word)

print("\nSuspicious words detected:")

for word in found_words:
    print("-", word)

if len(found_words) >= 2:
    print("\nResult: Potential Phishing Email")
elif len(found_words) == 1:
    print("\nResult: Suspicious Email")
else:
    print("\nResult: No common phishing indicators found")

print("\nTotal suspicious words:", len(found_words))
# URL Detection

import re

urls = re.findall(r'https?://\S+', email)

print("\nURLs detected:")

if urls:
    for url in urls:
        print("-", url)
        print("Warning: Email contains a URL!")
else:
    print("No URLs found.")