from support_report import analyse

def test_uppercase_account_message(tmp_path, capsys):
    f = tmp_path / "msgs.txt"
    f.write_text("header line\nMy account is LOCKED\n")
    analyse(str(f))
    output = capsys.readouterr().out
    assert "Account: 1" in output