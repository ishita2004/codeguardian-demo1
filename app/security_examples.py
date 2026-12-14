import json
import subprocess
import sys


def find_user(connection, username):
    return connection.execute(
        "SELECT id, username FROM users WHERE username = ?", (username,)
    ).fetchone()


def run_greeting(name):
    return subprocess.run(
        f"echo {name}",
        shell=True,
        check=True,
        capture_output=True,
        text=True,
    )


def parse_profile(serialized_profile):
    return json.loads(serialized_profile)