# Debugging Notes: Week 2

## Bug 1: The first message in the file was never counted

**Symptom**
The report showed 9 total messages, but `messages.txt` contains 10. The
first message, "I was charged twice for my order, please refund ASAP!",
never appeared in any category, so the urgent count was also too low.

**Evidence**
- Wrote `test_first_message_is_counted` using a file with a single
  message, "The app shows an error".
- It failed: instead of `Total messages: 1`, the program crashed with
  `ZeroDivisionError`, because no messages were counted at all.


**Cause**
The loop was `for i in range(1, len(lines))`. Python lists start at index 0,
so starting at 1 always skipped the first line.

**Fix**
Changed the loop to `for line in lines:`, which visits every line. The test
now passes, and the full report shows 10 messages.

---

## Bug 2: Uppercase account messages were miscategorised

**Symptom**
"My account is LOCKED. Urgent!" and "Can I change my LOGIN email?" appeared
under Other instead of Account. The "Urgent!" in the first one was not
counted either.

**Evidence**
- I first noticed this when i saw that the output where the message with LOCKED appeared in other instead of accounts.
- Wrote `test_uppercase_account_message` with the input "My account is
  LOCKED". It failed: the report showed `Account: 0` instead of `Account: 1`.


**Cause**
The cleaning code was copied into four blocks, and the account block was
missing `text = text.lower()`. Lowercase keywords such as "locked" and
"urgent" could not match uppercase words.

**Fix**
Added `.lower()` to the account block. The test now passes. After the
refactor, all cleaning happens in one `preprocess()` function, so a missed
copy can't cause this again.

---

## Bug 3: The program crashed on an empty file

**Symptom**
Running the program on an empty file crashed instead of printing a report.

**Evidence**
- Ran `python3 support_report.py empty.txt` and got
  `ZeroDivisionError: division by zero`.
- Wrote `test_empty_file_does_not_crash` with an empty file, expecting
  "No messages found". It failed with the same `ZeroDivisionError`.

**Cause**
The percentage for each category is `count * 100 / total`. With no
messages, `total` is 0, and dividing by zero raises an error.

**Fix**
Added a check: if `total == 0`, print "No messages found" and return before
any division. The test now passes. 


## Before and after refactor
- Before: b81e2f2 original messy script
- After: c6076b2 refactored version