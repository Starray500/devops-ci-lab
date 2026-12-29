import time

import pytest
from buffer import Buffer


@pytest.mark.quarantine(owner="@ana", until="2027-01-15", issue="#412")
def test_flushes_in_background():
    buf = Buffer(interval=0.01)
    buf.add("hello")
    time.sleep(0.02)  # "should be plenty"
    assert buf.flushed == ["hello"]
