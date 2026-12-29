import time

import pytest


@pytest.mark.parametrize("flow", ["checkout", "refund", "signup", "search"])
def test_user_flow(flow):
    time.sleep(15)  # stands in for a 15-second browser test
