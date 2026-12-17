"""Hosting guard: an access code and run limits, so a public link cannot drain the API credits."""
import hmac
import threading
from datetime import date


def code_ok(entered: str, expected: str) -> bool:
    """Constant-time comparison. An empty expected code never matches."""
    return bool(expected) and hmac.compare_digest(entered.encode(), expected.encode())


class DailyBudget:
    """At most `limit` runs per calendar day, counted across all visitors of one server process."""

    def __init__(self, limit: int):
        self.limit, self.day, self.used = limit, None, 0
        self._lock = threading.Lock()

    def take(self, today: date | None = None) -> bool:
        today = today or date.today()
        with self._lock:
            if self.day != today:
                self.day, self.used = today, 0
            if self.used >= self.limit:
                return False
            self.used += 1
            return True
