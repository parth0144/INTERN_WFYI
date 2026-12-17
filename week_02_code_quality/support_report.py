# support_report.py
# Reads customer support messages from a text file (one message per line),
# sorts each one into a category, counts urgent messages and prints a report.
#
# Usage: python3 support_report.py messages.txt
#
# NOTE: This code is deliberately messy (one big function, repeated logic)
# and contains a few bugs. It is a starting point for a refactoring and
# debugging exercise.

import sys


def analyse(path):
    f = open(path, "r")
    lines = f.readlines()
    f.close()

    billing = 0
    technical = 0
    account = 0
    other = 0
    urgent = 0
    billing_msgs = []
    technical_msgs = []
    account_msgs = []
    other_msgs = []

    for i in range(0, len(lines)):
        line = lines[i]

        # billing check
        text = line.strip()
        text = text.lower()
        text = text.replace(",", "").replace(".", "").replace("!", "").replace("?", "")
        if text == "":
            continue
        if "refund" in text or "charged" in text or "invoice" in text or "payment" in text:
            billing = billing + 1
            billing_msgs.append(line.strip())
            if "urgent" in text or "asap" in text or "immediately" in text:
                urgent = urgent + 1
            continue

        # technical check
        text = line.strip()
        text = text.lower()
        text = text.replace(",", "").replace(".", "").replace("!", "").replace("?", "")
        if "error" in text or "crash" in text or "bug" in text or "not loading" in text:
            technical = technical + 1
            technical_msgs.append(line.strip())
            if "urgent" in text or "asap" in text or "immediately" in text:
                urgent = urgent + 1
            continue

        # account check
        text = line.strip()
        text=text.lower()
        text = text.replace(",", "").replace(".", "").replace("!", "").replace("?", "")
        if "password" in text or "login" in text or "username" in text or "locked" in text:
            account = account + 1
            account_msgs.append(line.strip())
            if "urgent" in text or "asap" in text or "immediately" in text:
                urgent = urgent + 1
            continue

        # everything else
        text = line.strip()
        text = text.lower()
        other = other + 1
        other_msgs.append(line.strip())
        if "urgent" in text or "asap" in text or "immediately" in text:
            urgent = urgent + 1

    total = billing + technical + account + other

    if(total==0):
        print("No messages found")
        return

    print("=" * 40)
    print("SUPPORT MESSAGE REPORT")
    print("=" * 40)
    print("Total messages: " + str(total))
    print("Urgent messages: " + str(urgent))
    print("")

    print("Billing: " + str(billing) + " (" + str(round(billing * 100 / total, 1)) + "%)")
    for m in billing_msgs:
        print("  - " + m)
    print("")

    print("Technical: " + str(technical) + " (" + str(round(technical * 100 / total, 1)) + "%)")
    for m in technical_msgs:
        print("  - " + m)
    print("")

    print("Account: " + str(account) + " (" + str(round(account * 100 / total, 1)) + "%)")
    for m in account_msgs:
        print("  - " + m)
    print("")

    print("Other: " + str(other) + " (" + str(round(other * 100 / total, 1)) + "%)")
    for m in other_msgs:
        print("  - " + m)
    print("")

    # find the most common category
    biggest = "billing"
    biggest_count = billing
    if technical > biggest_count:
        biggest = "technical"
        biggest_count = technical
    if account > biggest_count:
        biggest = "account"
        biggest_count = account
    if other > biggest_count:
        biggest = "other"
        biggest_count = other
    print("Most common category: " + biggest + " (" + str(biggest_count) + ")")
    print("=" * 40)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 support_report.py <messages_file>")
    else:
        analyse(sys.argv[1])