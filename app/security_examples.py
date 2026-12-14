import json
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
    return json.loads(serialized_profile)


def summarize_orders(orders):
    total = 0
    count = 0
    largest = 0
    smallest = None
    paid_count = 0
    pending_count = 0
    cancelled_count = 0
    for order in orders:
        amount = order["amount"]
        status = order["status"]
        if status == "paid":
            paid_count += 1
        elif status == "pending":
            pending_count += 1
        elif status == "cancelled":
            cancelled_count += 1
        if status != "cancelled":
            total += amount
            count += 1
        if amount > largest:
            largest = amount
        if smallest is None or amount < smallest:
            smallest = amount
    if count == 0:
        average = 0
    else:
        average = total / count
    if largest > 1000:
        size_label = "large"
    elif largest > 100:
        size_label = "medium"
    else:
        size_label = "small"
    if smallest is None:
        smallest = 0
    return {
        "total": total,
        "count": count,
        "average": average,
        "largest": largest,
        "smallest": smallest,
        "paid": paid_count,
        "pending": pending_count,
        "cancelled": cancelled_count,
        "size_label": size_label,
    }