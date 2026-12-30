# Spam Call Checker - Minor Project - Saurav Kumar Jha
spam_numbers = {"1400000000", "1800000000"}

def check(number):
    if number in spam_numbers:
        return "SPAM - Block karo"
    if number.startswith("140"):
        return "Telemarketing ho sakta hai"
    return "Safe lagta hai"

for n in ["1401234567", "9876543210"]:
    print(n, check(n))
