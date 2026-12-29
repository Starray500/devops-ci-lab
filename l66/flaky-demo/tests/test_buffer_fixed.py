from buffer import Buffer


def test_flushes_in_background():
    buf = Buffer(interval=0.01)
    buf.add("hello")
    assert buf.done.wait(timeout=5), "never flushed"
    assert buf.flushed == ["hello"]
