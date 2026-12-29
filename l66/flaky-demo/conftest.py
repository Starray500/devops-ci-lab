import datetime

import pytest


def pytest_configure(config):
    config.addinivalue_line(
        "markers", "quarantine(owner, until, issue): known flaky"
    )


def pytest_collection_modifyitems(config, items):
    today = datetime.date.today()
    expired = []
    for item in items:
        mark = item.get_closest_marker("quarantine")
        if mark is None:
            continue
        until = datetime.date.fromisoformat(mark.kwargs["until"])
        if today > until:
            expired.append(
                f"{item.nodeid}: owner {mark.kwargs['owner']},"
                f" expired {until}, see {mark.kwargs['issue']}"
            )
    if expired:
        raise pytest.UsageError(
            "quarantine expired:\n  " + "\n  ".join(expired)
        )
