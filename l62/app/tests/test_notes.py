import os
import sys

from notes import Note


def test_slug():
    assert Note(title="Hello CI World").slug() == "hello-ci-world"


def test_python_version():
    # A deliberate failure, switched on by the workflow input.
    if os.environ.get("BREAK_ON") == f"{sys.version_info[0]}.{sys.version_info[1]}":
        raise AssertionError(f"broken on {sys.version.split()[0]}")
