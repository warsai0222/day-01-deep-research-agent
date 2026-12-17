from datetime import date

from deep_research.guard import DailyBudget, code_ok


def test_code_ok():
    assert code_ok("abc", "abc")
    assert not code_ok("abd", "abc") and not code_ok("", "") and not code_ok("x", "")


def test_daily_budget_resets_each_day():
    budget = DailyBudget(2)
    day = date(2026, 12, 16)
    assert [budget.take(day) for _ in range(3)] == [True, True, False]
    assert budget.take(date(2026, 12, 17))
