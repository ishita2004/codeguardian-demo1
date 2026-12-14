import sqlite3

from app.security_examples import find_user, parse_profile, run_greeting


def test_find_user_uses_demo_database_safely():
    connection = sqlite3.connect(":memory:")
    connection.execute("CREATE TABLE users (id INTEGER, username TEXT)")
    connection.execute("INSERT INTO users VALUES (1, 'ada')")

    assert find_user(connection, "ada") == (1, "ada")


def test_run_greeting_builds_shell_command_from_input(monkeypatch):
    calls = {}
    expected_result = object()

    def fake_run(command, **kwargs):
        calls["command"] = command
        calls["kwargs"] = kwargs
        return expected_result

    monkeypatch.setattr("app.security_examples.subprocess.run", fake_run)
    result = run_greeting("Ada")

    assert result is expected_result
    assert calls["command"] == "echo Ada"
    assert calls["kwargs"]["shell"] is True


def test_parse_profile_uses_json():
    assert parse_profile('{"name": "Ada"}') == {"name": "Ada"}