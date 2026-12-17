from support_report import analyse,preprocess,classify,is_urgent

def test_uppercase_account_message(tmp_path, capsys):
    f = tmp_path / "msgs.txt"
    f.write_text("header line\nMy account is LOCKED\n")
    analyse(str(f))
    output = capsys.readouterr().out
    assert "Account: 1" in output

def test_first_message_is_counted(tmp_path, capsys):
    f = tmp_path / "msgs.txt"
    f.write_text("The app shows an error\n")
    analyse(str(f))
    output = capsys.readouterr().out
    assert "Total messages: 1" in output

def test_empty_file_does_not_crash(tmp_path, capsys):
    f = tmp_path / "empty.txt"
    f.write_text("")
    analyse(str(f))
    output = capsys.readouterr().out
    assert "No messages found" in output


def test_preprocess_removes_punctuation_and_case():
    assert preprocess("  REFUND, please! ") == "refund please"

def test_classify_billing():
    assert classify("i was charged twice") == "billing"

def test_classify_other():
    assert classify("do you have a dark mode") == "other"

def test_classify_first_category_wins():
    assert classify("refund my password") == "billing"

def test_is_urgent_true():
    assert is_urgent("fix this asap") is True

def test_is_urgent_false():
    assert is_urgent("thanks for the help") is False    