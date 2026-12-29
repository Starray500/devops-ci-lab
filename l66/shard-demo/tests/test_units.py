import time

import pytest


@pytest.mark.parametrize("case", range(40))
def test_unit(case):
    time.sleep(0.1)
