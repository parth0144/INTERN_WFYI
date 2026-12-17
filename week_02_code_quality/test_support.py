from support_report import analyse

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