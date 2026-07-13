import re
from keywords import ENGLISH_KEYWORDS, KOREAN_KEYWORDS

class EmailScanner:
    def __init__(self):
        self.score = 0

    def scan(self, text):
        self.score = 0
        findings = []
        text_lower = text.lower()

        for keyword in ENGLISH_KEYWORDS:
            if keyword.lower() in text:
                self.score += 10
                findings.append(f"Found Suspicious English keyword: '{keyword}'")

        for keyword in KOREAN_KEYWORDS:
            if keyword in text:
                self.score += 10
                findings.append(f"의심 키워드: '{keyword}'")

        urls = re.findall(r'(https?://\S+)', text)
        if urls:
            findings.append(f"Found {len(urls)} URL(s): {', '.join(urls)}")
            self.score += 5 * len(urls)

        return findings

    def get_risk_level(self):
        if self.score >= 40:
            return "High Risk"
        elif self.score >= 20:
            return "Medium Risk"

        return "Low Risk"

files = [
    "sample_email/phishing_ko.txt",
    "sample_email/phishing_eng.txt"
]

for filename in files:

    with open(filename, "r", encoding="utf-8") as file:
        email_text = file.read()

    scanner = EmailScanner()
    findings = scanner.scan(email_text)

    print(f"\n===== SECURITY REPORT ({filename}) =====\n")

    for i, item in enumerate(findings, start =1):
        print(f"{i}. {item}")

    print("\n----------------------------------------")
    print(f"Risk Score: {scanner.score}")
    print(f"Risk Level: {scanner.get_risk_level()}")
            
