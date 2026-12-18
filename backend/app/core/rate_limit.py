import time


class FailedLoginLimiter:
    """Counts failed logins per key in memory (single process, reset on restart)."""

    def __init__(self, max_attempts: int = 5, window_seconds: int = 15 * 60):
        self.max_attempts = max_attempts
        self.window_seconds = window_seconds
        self._failures: dict[str, list[float]] = {}

    def retry_after(self, key: str) -> int:
        """Seconds until the key may try again, 0 if it is not blocked."""
        self._prune()
        failures = self._failures.get(key, [])
        if len(failures) < self.max_attempts:
            return 0
        return int(failures[0] + self.window_seconds - time.monotonic()) + 1

    def record_failure(self, key: str) -> None:
        self._failures.setdefault(key, []).append(time.monotonic())

    def reset(self, key: str) -> None:
        self._failures.pop(key, None)

    def _prune(self) -> None:
        cutoff = time.monotonic() - self.window_seconds
        for key in list(self._failures):
            recent = [t for t in self._failures[key] if t > cutoff]
            if recent:
                self._failures[key] = recent
            else:
                del self._failures[key]
