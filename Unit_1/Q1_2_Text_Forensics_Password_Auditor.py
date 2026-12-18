# Name: Sourav Kumar | Roll No: RU-25-11453 | Unit: 1 | Question: 1.2
# Text Forensics & Password Policy Auditor

import re
from collections import Counter

def audit_text(paragraph):
    words = re.findall(r"\b[\w']+\b", paragraph)
    sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]
    counts = {
        "Uppercase": sum(c.isupper() for c in paragraph),
        "Lowercase": sum(c.islower() for c in paragraph),
        "Digits": sum(c.isdigit() for c in paragraph),
        "Special symbols": sum(not c.isalnum() and not c.isspace() for c in paragraph),
        "Spaces": sum(c.isspace() for c in paragraph)
    }
    palindrome_words = [w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]]
    print("\\n--- TEXT FORENSICS REPORT ---")
    print("Word count:", len(words))
    print("Sentence count:", len(sentences))
    for label, count in counts.items():
        print(f"{label}: {count}")
    print("Palindrome words:", palindrome_words or "None")
    print("Reversed words:", [w[::-1] for w in words])
    print("Masked preview:", paragraph[:3] + "*" * max(0, len(paragraph) - 6) + paragraph[-3:] if len(paragraph) > 6 else "*" * len(paragraph))

def audit_password(password):
    checks = [
        len(password) >= 10,
        any(c.islower() for c in password) and any(c.isupper() for c in password),
        any(c.isdigit() for c in password),
        any(not c.isalnum() and not c.isspace() for c in password),
        not any(c.isspace() for c in password)
    ]
    print("\\n--- PASSWORD POLICY REPORT ---")
    labels = ["At least 10 characters", "Mixed uppercase/lowercase", "Contains a digit", "Contains a symbol", "No spaces"]
    for label, passed in zip(labels, checks):
        print(f"{label}: {'PASS' if passed else 'FAIL'}")
    score = sum(checks)
    print(f"Strength score: {score}/5")
    print("Strength:", "Strong" if score == 5 else "Moderate" if score >= 3 else "Weak")

def main():
    paragraph = input("Enter a multi-word paragraph: ")
    password = input("Enter candidate password: ")
    audit_text(paragraph)
    audit_password(password)

if __name__ == "__main__":
    main()
