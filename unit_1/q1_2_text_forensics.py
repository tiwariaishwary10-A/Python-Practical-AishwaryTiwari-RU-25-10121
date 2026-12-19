# Name        : Aishwary Tiwari
# Roll Number : Your Roll No
# Unit        : 1 - Python Fundamentals, Strings & Tuples
# Question No : 1.2 - Text Forensics & Password Policy Auditor
#
# Concepts    : strings, slicing, built-in string methods, conditional logic
"""Analyse a paragraph (counts, palindromes, reversed words, masking) and
audit a candidate password against 5 security rules."""

import string


# --------------------------------------------------------------------------
# Helpers
# --------------------------------------------------------------------------
def count_sentences(text):
    """Count sentences ending in . ! ? (a '.' inside an e-mail/URL is ignored)."""
    count = 0
    has_content = False
    for i, ch in enumerate(text):
        if ch in ".!?":
            end_of_sentence = (i + 1 == len(text)) or text[i + 1].isspace()
            if end_of_sentence and has_content:
                count += 1
                has_content = False
            elif not end_of_sentence:
                has_content = True
        elif not ch.isspace():
            has_content = True
    if has_content:                          # trailing text without terminator
        count += 1
    return count


def character_breakdown(text):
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
    return upper, lower, digits, spaces, special


def clean_words(text):
    """Split into words and strip surrounding punctuation."""
    result = []
    for token in text.split():
        word = token.strip(string.punctuation)
        if word:
            result.append(word)
    return result


def find_palindromes(words):
    found = []
    for w in words:
        lw = w.lower()
        if len(lw) > 1 and lw == lw[::-1] and lw not in found:   # slicing [::-1]
            found.append(lw)
    return found


# --------------------------------------------------------------------------
# Masking (slicing + string methods)
# --------------------------------------------------------------------------
def mask_email(email):
    at = email.find("@")
    if at <= 0:
        return email
    local, domain = email[:at], email[at:]
    if len(local) <= 2:
        masked_local = local[0] + "*" * (len(local) - 1)
    else:
        masked_local = local[0] + "*" * (len(local) - 2) + local[-1]
    return masked_local + domain


def mask_phone(phone):
    """Hide every digit except the last four."""
    total_digits = sum(1 for c in phone if c.isdigit())
    seen = 0
    out = ""
    for c in phone:
        if c.isdigit():
            seen += 1
            out += c if seen > total_digits - 4 else "*"
        else:
            out += c
    return out


def mask_text(text):
    """Mask any e-mail address or 10+ digit phone number found in the text."""
    tokens = []
    for token in text.split(" "):
        core = token.rstrip(".,;:!?")
        tail = token[len(core):]
        at = core.find("@")
        digit_count = sum(1 for c in core if c.isdigit())
        if at > 0 and "." in core[at:]:
            tokens.append(mask_email(core) + tail)
        elif digit_count >= 10 and core.replace("+", "").replace("-", "").isdigit():
            tokens.append(mask_phone(core) + tail)
        else:
            tokens.append(token)
    return " ".join(tokens)


# --------------------------------------------------------------------------
# Password audit
# --------------------------------------------------------------------------
def audit_password(pw):
    rules = [
        ("Length >= 10 characters", len(pw) >= 10),
        ("Has upper AND lower case letters",
         any(c.isupper() for c in pw) and any(c.islower() for c in pw)),
        ("Contains at least one digit", any(c.isdigit() for c in pw)),
        ("Contains at least one symbol", any(c in string.punctuation for c in pw)),
        ("Contains no spaces", " " not in pw),
    ]
    score = sum(1 for _, ok in rules if ok)

    if score == 5:
        label = "VERY STRONG"
    elif score == 4:
        label = "STRONG"
    elif score == 3:
        label = "MEDIUM"
    elif score == 2:
        label = "WEAK"
    else:
        label = "VERY WEAK"
    return rules, score, label


def read_non_empty(prompt):
    while True:
        value = input(prompt)
        if value.strip():
            return value
        print("  [!] Input cannot be empty.")


# --------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------
def main():
    print("=" * 62)
    print("   TEXT FORENSICS & PASSWORD POLICY AUDITOR")
    print("=" * 62)
    paragraph = read_non_empty("Enter a multi-word paragraph:\n> ").strip()
    password = read_non_empty("Enter a candidate password: ")
    email = input("Enter an e-mail to mask (optional): ").strip()
    phone = input("Enter a phone number to mask (optional): ").strip()

    words = clean_words(paragraph)
    upper, lower, digits, spaces, special = character_breakdown(paragraph)

    print("\n" + "-" * 62)
    print(" TEXT REPORT")
    print("-" * 62)
    print(f" Word count        : {len(words)}")
    print(f" Sentence count    : {count_sentences(paragraph)}")
    print(f" Total characters  : {len(paragraph)}")
    print(f"   Uppercase       : {upper}")
    print(f"   Lowercase       : {lower}")
    print(f"   Digits          : {digits}")
    print(f"   Special symbols : {special}")
    print(f"   Spaces          : {spaces}")

    palindromes = find_palindromes(words)
    print(f" Palindrome words  : {', '.join(palindromes) if palindromes else 'None found'}")

    print(f" Each word reversed: {' '.join(w[::-1] for w in words)}")
    print(f" Word order flipped: {' '.join(words[::-1])}")
    print(f" Title Case        : {paragraph.title()}")
    print(f" First 30 chars    : {paragraph[:30]}...")
    print(f" Last 20 chars     : ...{paragraph[-20:]}")

    print("\n" + "-" * 62)
    print(" MASKED PREVIEW")
    print("-" * 62)
    print(f" Paragraph (masked): {mask_text(paragraph)}")
    if email:
        print(f" E-mail            : {mask_email(email)}")
    if phone:
        print(f" Phone             : {mask_phone(phone)}")

    print("\n" + "-" * 62)
    print(" PASSWORD AUDIT")
    print("-" * 62)
    print(f" Password          : {'*' * len(password)}  ({len(password)} chars)")
    rules, score, label = audit_password(password)
    for description, passed in rules:
        status = "PASS" if passed else "FAIL"
        print(f"   [{status}] {description}")
    print(f" Strength score    : {score} / 5  ->  {label}")
    print("=" * 62)


if __name__ == "__main__":
    main()
