import sqlite3

from app.security_examples import (
    find_user,
    parse_profile,
    run_greeting,
    summarize_orders,
)


def test_find_user_uses_demo_database_safely():
    connection = sqlite3.connect(":memory:")
    connection.execute("CREATE TABLE users (id INTEGER, username TEXT)")
    connection.execute("INSERT INTO users VALUES (1, 'ada')")

    assert find_user(connection, "ada") == (1, "ada")


def test_run_greeting_passes_input_as_an_argument():
    result = run_greeting("Ada")

    assert result.stdout.strip() == "Ada"


def test_parse_profile_uses_json():
    assert parse_profile('{"name": "Ada"}') == {"name": "Ada"}


def test_summarize_orders_returns_summary():
    result = summarize_orders(
        [
            {"amount": 12, "status": "paid"},
            {"amount": 8, "status": "pending"},
        ]
    )

    assert result["total"] == 20
    assert result["count"] == 2
    assert result["paid"] == 1