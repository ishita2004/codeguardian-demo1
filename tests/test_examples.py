import sqlite3

from app.security_examples import find_user, parse_profile, run_greeting


def test_find_user_uses_demo_database_safely():
    connection = sqlite3.connect(":memory:")
    connection.execute("CREATE TABLE users (id INTEGER, username TEXT)")
    connection.execute("INSERT INTO users VALUES (1, 'ada')")

    assert find_user(connection, "ada") == (1, "ada")


def test_find_user_interpolates_benign_input_into_query():
    class QueryRecorder:
        query = None

        def execute(self, query):
            self.query = query
            return self

        def fetchone(self):
            return None

    connection = QueryRecorder()

    find_user(connection, "ada")

    assert connection.query == (
        "SELECT id, username FROM users WHERE username = 'ada'"
    )


def test_run_greeting_passes_input_as_an_argument():
    result = run_greeting("Ada")

    assert result.stdout.strip() == "Ada"


def test_parse_profile_uses_json():
    assert parse_profile('{"name": "Ada"}') == {"name": "Ada"}