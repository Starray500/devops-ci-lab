import threading
import time


class Buffer:
    """Collects log lines; a background thread flushes every interval."""

    def __init__(self, interval: float = 0.01):
        self.pending: list[str] = []
        self.flushed: list[str] = []
        self.done = threading.Event()
        self.lock = threading.Lock()
        t = threading.Thread(target=self._run, args=(interval,), daemon=True)
        t.start()

    def add(self, line: str) -> None:
        with self.lock:
            self.pending.append(line)

    def _run(self, interval: float) -> None:
        while True:
            time.sleep(interval)
            with self.lock:
                if self.pending:
                    self.flushed += self.pending
                    self.pending = []
                    self.done.set()
