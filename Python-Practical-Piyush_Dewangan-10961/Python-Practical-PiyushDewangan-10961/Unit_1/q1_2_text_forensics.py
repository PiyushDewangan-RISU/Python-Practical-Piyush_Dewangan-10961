# Name     : Piyush Dewangan
# Roll No  : 10961
# Unit     : 1
# Question : 1.2 - Text Forensics & Password Policy Auditor
import re


def mask_email(email):
    user, domain = email.split("@", 1)
    return user[0] + "*" * (len(user) - 1) + "@" + domain


def mask_phone(phone):
    return "*" * (len(phone) - 4) + phone[-4:]


def masked_preview(text):
    text = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", lambda m: mask_email(m.group()), text)
    return re.sub(r"\b\d{10}\b", lambda m: mask_phone(m.group()), text)


def text_report(text):
    words = [w.strip(".,!?;:\"'()") for w in text.split()]
    words = [w for w in words if w]
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    print("\n----- TEXT REPORT -----")
    print("Word count      :", len(words))
    print("Sentence count  :", len(sentences))

    upper = lower = digits = spaces = special = 0
    for ch in text:
        if ch.isupper():
            upper += 1
        elif ch.islower():
            lower += 1
        elif ch.isdigit():
            digits += 1
        elif ch.isspace():
            spaces += 1
        else:
            special += 1
    print(f"Characters      : Upper={upper}, Lower={lower}, Digits={digits}, "
          f"Special={special}, Spaces={spaces}")

    pals = sorted({w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]})
    print("Palindrome words:", pals if pals else "None")
    print("Reversed words  :", " ".join(w[::-1] for w in words))
    print("Reversed text   :", text[::-1])
    print("Masked preview  :", masked_preview(text))


def password_audit(pwd):
    rules = [
        ("Length >= 10", len(pwd) >= 10),
        ("Has uppercase AND lowercase", any(c.isupper() for c in pwd) and any(c.islower() for c in pwd)),
        ("Has a digit", any(c.isdigit() for c in pwd)),
        ("Has a symbol", any(not c.isalnum() and not c.isspace() for c in pwd)),
        ("No spaces", " " not in pwd),
    ]
    score = 0
    print("\n----- PASSWORD AUDIT -----")
    for name, ok in rules:
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}")
        score += ok
    label = "Weak" if score <= 2 else "Moderate" if score <= 4 else "Strong"
    print(f"Strength score: {score}/5 ({label})")


def main():
    paragraph = input("Enter a paragraph: ").strip()
    if not paragraph:
        print("Empty paragraph!")
        return
    password = input("Enter candidate password: ")
    text_report(paragraph)
    password_audit(password)


if __name__ == "__main__":
    main()
