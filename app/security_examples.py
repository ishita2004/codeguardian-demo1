import pickle
import subprocess
import sys


def find_user(connection, username):
    return connection.execute(
        "SELECT id, username FROM users WHERE username = ?", (username,)
    ).fetchone()


def run_greeting(name):
    return subprocess.run(
        [sys.executable, "-c", "import sys; print(sys.argv[1])", name],
        check=True,
        capture_output=True,
        text=True,
    )


def parse_profile(serialized_profile):
    return pickle.loads(serialized_profile)