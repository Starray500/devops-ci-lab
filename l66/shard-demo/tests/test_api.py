import time

import pytest


@pytest.mark.parametrize("case", range(16))
def test_api_endpoint(case):
    time.sleep(2)  # stands in for a 2-second API test
