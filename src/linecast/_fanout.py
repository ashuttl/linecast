"""Fetches run side by side, on threads that never hold up the exit.

A view that asks several providers at once -- weather's forecast, air,
alerts and climate; a tide station's curve, extremes, axis and waves --
submits each fetch to a Fanout, which starts it on a daemon thread of
its own and hands back a Future, then settles each future in turn.
A concurrent.futures pool would do the same, but its workers are joined
when the pool shuts down and again at interpreter exit, so a provider
stuck in a thirty-second timeout keeps Ctrl-C waiting for it. A daemon
thread is left behind.

A Pool is the same bargain for work that wants a fixed number of
threads over one queue -- the tiles of a frame, the frames of a radar
window: daemon threads again, so quitting never waits on a tile still
in flight, and a worker that reaches for the pool while the interpreter
is leaving is not refused by it.

Settling is the second of the two tiers of failure (docs/architecture.md,
"Diagnostics"): a provider absorbs its own transport failures, and what
it raises beyond them is caught here, logged with its traceback, and
answered with the fallback, so it costs the view that one entry.
"""

import queue
import threading
import time
from concurrent.futures import Future, TimeoutError
from typing import Any, Callable, Iterable

from linecast._log import log_failure


class Fanout:
    """Fetches started side by side, sharing one deadline.

    `deadline` is how long, in seconds from now, the whole fan-out may
    take: a fetch submitted after it is not started, and settling stops
    waiting at it; results already in are kept. None waits for every
    fetch for as long as it takes.
    """

    def __init__(self, deadline: float | None = None) -> None:
        self._deadline = None if deadline is None else time.monotonic() + deadline

    def submit(self, fetch: Callable[..., Any], *args: Any, **kwargs: Any) -> Future:
        """fetch(*args, **kwargs), started on a daemon thread."""
        future: Future = Future()
        if self._deadline is not None and time.monotonic() >= self._deadline:
            future.set_exception(TimeoutError("fetch deadline reached"))
            return future

        def run():
            try:
                future.set_result(fetch(*args, **kwargs))
            except BaseException as exc:
                future.set_exception(exc)

        threading.Thread(target=run, daemon=True).start()
        return future

    def settle(self, future: Future, what: str, fallback: Any = None,
               patience: float | None = None, tag: str = "worker",
               note: str = "omitted") -> Any:
        """The future's result, or `fallback` with one debug line.

        `patience` waits less than the deadline for a fetch the caller
        can do without for now. A fetch that raised is logged under
        `tag` with its traceback, and `note` saying what the view does
        without it: a worker that failed is the one thing a --debug
        transcript exists to explain.
        """
        wait = None if self._deadline is None else max(0, self._deadline - time.monotonic())
        why = "omitted after fetch deadline"
        if patience is not None and (wait is None or patience < wait):
            wait, why = patience, "left for the live view to fill in"
        try:
            return future.result(timeout=wait)
        except TimeoutError as exc:
            log_failure(tag, what, exc, fallback=why)
            return fallback
        except Exception as exc:
            log_failure(tag, what, exc, fallback=note, trace=True)
            return fallback


class Pool:
    """Up to `workers` daemon threads, named after the pool, on one queue.

    The part of concurrent.futures' executor this project uses: submit,
    map, and `with` for a pool that lasts one job.  Threads start as
    work arrives and stay until the pool is closed.
    """

    def __init__(self, workers: int, name: str = "pool") -> None:
        self._workers = workers
        self._name = name
        self._jobs: queue.SimpleQueue = queue.SimpleQueue()
        self._lock = threading.Lock()
        self._threads = 0
        self._closed = False

    def submit(self, work: Callable[..., Any], *args: Any, **kwargs: Any) -> Future:
        """work(*args, **kwargs), queued for the next free thread."""
        future: Future = Future()
        with self._lock:
            if self._closed:
                raise RuntimeError(f"the {self._name} pool is closed")
            self._jobs.put((future, work, args, kwargs))
            if self._threads < self._workers:
                threading.Thread(target=self._run, daemon=True,
                                 name=f"{self._name}_{self._threads}").start()
                self._threads += 1
        return future

    def map(self, work: Callable[[Any], Any], items: Iterable[Any]) -> list[Any]:
        """work(item) for each item, side by side; the results in order.
        The first item to raise raises here, once those before it are in."""
        futures = [self.submit(work, item) for item in items]
        return [future.result() for future in futures]

    def close(self, cancel: bool = False) -> None:
        """Take no more work, and let the threads go once the queue is
        empty.  `cancel` empties it first: work not yet started is
        cancelled, and only what is already running finishes."""
        with self._lock:
            if self._closed:
                return
            self._closed = True
            if cancel:
                while True:
                    try:
                        self._jobs.get_nowait()[0].cancel()
                    except queue.Empty:
                        break
            for _ in range(self._threads):
                self._jobs.put(None)

    def _run(self) -> None:
        while True:
            job = self._jobs.get()
            if job is None:
                return
            future, work, args, kwargs = job
            if not future.set_running_or_notify_cancel():
                continue
            try:
                future.set_result(work(*args, **kwargs))
            except BaseException as exc:
                future.set_exception(exc)

    def __enter__(self) -> "Pool":
        return self

    def __exit__(self, *exc: Any) -> None:
        self.close()
