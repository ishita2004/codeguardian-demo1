import sqlite3
import pickle

from app.security_examples import find_user, parse_profile, run_greeting


def test_find_user_uses_demo_database_safely():
    connection = sqlite3.connect(":memory:")
    connection.execute("CREATE TABLE users (id INTEGER, username TEXT)")
    connection.execute("INSERT INTO users VALUES (1, 'ada')")

    assert find_user(connection, "ada") == (1, "ada")


def test_run_greeting_passes_input_as_an_argument():
    result = run_greeting("Ada")

    assert result.stdout.strip() == "Ada"


def test_parse_profile_deserializes_local_demo_pickle():
    serialized_profile = pickle.dumps({"name": "Ada"})

    assert parse_profile(serialized_profile) == {"name": "Ada"}