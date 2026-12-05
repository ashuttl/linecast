"""Pool: a few daemon threads on one queue (linecast._fanout)."""

import subprocess
import sys
import textwrap
import threading
import time
from concurrent.futures import CancelledError

import pytest

from linecast._fanout import Pool
from conftest import SRC


class TestPool:
    def test_map_keeps_the_order_of_its_items(self):
        with Pool(4) as pool:
            assert pool.map(lambda n: time.sleep(0.01 * (5 - n)) or n * n,
                            range(5)) == [0, 1, 4, 9, 16]

    def test_work_runs_side_by_side_on_no_more_than_its_threads(self):
        lock = threading.Lock()
        running, peak = 0, 0

        def work(_):
            nonlocal running, peak
            with lock:
                running += 1
                peak = max(peak, running)
            time.sleep(0.05)
            with lock:
                running -= 1

        with Pool(3) as pool:
            pool.map(work, range(9))
        assert peak == 3

    def test_threads_are_daemons_named_after_the_pool(self):
        with Pool(2, "tiles") as pool:
            thread = pool.submit(threading.current_thread).result()
        assert thread.daemon
        assert thread.name == "tiles_0"

    def test_what_the_work_raises_is_raised_by_its_result(self):
        with Pool(1) as pool:
            with pytest.raises(ZeroDivisionError):
                pool.map(lambda n: 1 // n, [1, 0])

    def test_closing_lets_queued_work_finish_and_the_threads_go(self):
        pool = Pool(2, "leaving")
        futures = [pool.submit(lambda: time.sleep(0.05) or "done") for _ in range(4)]
        pool.close()
        assert [f.result(timeout=2) for f in futures] == ["done"] * 4
        deadline = time.monotonic() + 2
        while (any(t.name.startswith("leaving_") for t in threading.enumerate())
               and time.monotonic() < deadline):
            time.sleep(0.01)
        assert not any(t.name.startswith("leaving_") for t in threading.enumerate())

    def test_closing_with_cancel_drops_what_has_not_started(self):
        started = threading.Event()
        release = threading.Event()
        pool = Pool(1)
        first = pool.submit(lambda: (started.set(), release.wait(2))[1])
        queued = pool.submit(lambda: "never")
        assert started.wait(2)
        pool.close(cancel=True)
        release.set()
        assert first.result(timeout=2) is True
        with pytest.raises(CancelledError):
            queued.result(timeout=2)

    def test_a_closed_pool_takes_no_more_work(self):
        pool = Pool(1, "shut")
        pool.close()
        pool.close()  # twice is fine
        with pytest.raises(RuntimeError, match="shut"):
            pool.submit(print)

    def test_the_interpreter_leaves_without_waiting_for_it(self):
        child = textwrap.dedent("""
            import time
            from linecast._fanout import Pool
            pool = Pool(2)
            for _ in range(6):
                pool.submit(time.sleep, 8)
            time.sleep(0.2)
        """)
        t0 = time.monotonic()
        proc = subprocess.run([sys.executable, "-c", child], timeout=20,
                              env={"PYTHONPATH": SRC}, capture_output=True, text=True)
        assert proc.returncode == 0 and proc.stderr == ""
        assert time.monotonic() - t0 < 4.0
