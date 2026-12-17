# support_report.py

import sys


CATEGORY_KEYWORDS = {
    "billing": ["refund", "charged", "invoice", "payment"],
    "technical": ["error", "crash", "bug", "not loading"],
    "account": ["password", "login", "username", "locked"]
}

URGENT_KEYWORDS = ["urgent", "asap", "immediately"]


def preprocess(text):
    text = text.strip()
    text = text.lower()

    for char in ",.!?":
        text = text.replace(char, "")

    return text


def classify(text):
    for category, keywords in CATEGORY_KEYWORDS.items():
        for keyword in keywords:
            if keyword in text:
                return category

    return "other"


def is_urgent(text):
    for keyword in URGENT_KEYWORDS:
        if keyword in text:
            return True

    return False


def read_messages(path):
    with open(path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    return lines


def generate_report(categories, urgent):
    total = 0

    for messages in categories.values():
        total += len(messages)

    if total == 0:
        print("No messages found")
        return

    print("=" * 40)
    print("SUPPORT MESSAGE REPORT")
    print("=" * 40)
    print(f"Total messages: {total}")
    print(f"Urgent messages: {urgent}")
    print()

    biggest = "billing"
    biggest_count = 0

    for category, messages in categories.items():
        count = len(messages)
        percentage = count * 100 / total

        print(f"{category.capitalize()}: {count} ({percentage:.1f}%)")

        for message in messages:
            print(f"  - {message}")

        print()

        if count > biggest_count:
            biggest = category
            biggest_count = count

    print(f"Most common category: {biggest} ({biggest_count})")
    print("=" * 40)


def analyse(path):
    categories = {
        "billing": [],
        "technical": [],
        "account": [],
        "other": []
    }

    urgent = 0
    lines = read_messages(path)

    for line in lines:
        text = preprocess(line)

        if text == "":
            continue

        category = classify(text)

        categories[category].append(line.strip())

        if is_urgent(text):
            urgent += 1

    generate_report(categories, urgent)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 support_report.py <messages_file>")
    else:
        try:
            analyse(sys.argv[1])
        except OSError as e:
            print(f"Error reading file: {e}")