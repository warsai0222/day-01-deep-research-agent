"""A live picture of the path one question takes through the agent.

Built only from the graph's own progress updates (node name + what it returned), so it shows what really
happened and never a canned animation. The page calls apply() for each update and html() to redraw.
"""
import html
import time

from deep_research.verifier import split_body

STAGES = [
    ("planner", "Planner"), ("research", "Researchers, in parallel"), ("reflect", "Reflector"),
    ("write", "Writer"), ("trim", "Length check"), ("verify", "Verifier"),
    ("repair", "Repair"), ("recheck", "Re-check"),
]
HINTS = {  # shown while a stage is waiting
    "planner": "splits the question into sub-questions", "research": "search, extract claims, check each claim",
    "reflect": "is a major part of the question still uncovered?", "write": "drafts the cited report",
    "trim": "cuts it if it is over 1,000 words", "verify": "checks citation numbers and spot-checks sentences",
    "repair": "only if the verifier finds problems", "recheck": "only if a repair happened",
}
CSS = (
    ".fl{font-size:.92rem}.fl-title{font-weight:600;margin-bottom:.6rem}"
    ".fl-card{border:1px solid #666;border-radius:10px;padding:.55rem .85rem;background:rgba(128,128,128,.08)}"
    ".fl-head{display:flex;align-items:center;gap:.55rem;flex-wrap:wrap}.fl-note{opacity:.8}"
    ".fl-dot{width:.7rem;height:.7rem;border-radius:50%;background:#888;flex:none}"
    ".fl-active{border-color:#f5a623;animation:fl-pulse 1.4s ease-in-out infinite}"
    ".fl-active .fl-dot{background:#f5a623;animation:fl-blink 1s ease-in-out infinite}"
    ".fl-done{border-color:#2e9e5b}.fl-done .fl-dot{background:#2e9e5b}"
    ".fl-warn{border-color:#d9822b}.fl-warn .fl-dot{background:#d9822b}"
    ".fl-pending,.fl-skipped{opacity:.5}.fl-skipped{border-style:dashed}"
    ".fl-arrow{height:.9rem;margin-left:1.05rem;border-left:2px dashed #777}"
    ".fl-arrow.fl-live{border-left-color:#f5a623;animation:fl-blink 1s ease-in-out infinite}"
    ".fl-round{margin:.5rem 0 .2rem;opacity:.7;font-size:.8rem}"
    ".fl-chip{display:inline-block;margin:.15rem .3rem .15rem 0;padding:.15rem .6rem;border-radius:999px;"
    "border:1px solid #888;font-size:.82rem}"
    ".fl-chip.fl-active{border-color:#f5a623;animation:fl-pulse 1.4s ease-in-out infinite}"
    ".fl-chip.fl-done{border-color:#2e9e5b}"
    "@keyframes fl-pulse{0%,100%{box-shadow:0 0 0 0 rgba(245,166,35,.55)}50%{box-shadow:0 0 0 6px rgba(245,166,35,0)}}"
    "@keyframes fl-blink{0%,100%{opacity:1}50%{opacity:.35}}"
)


def esc(text: str) -> str:
    """Safe inside HTML, and a $ can't start a formula."""
    return html.escape(str(text)).replace("$", "&#36;")


class Flow:
    def __init__(self, question: str):
        self.question = question
        self.status = {key: "pending" for key, _ in STAGES}
        self.detail = {key: "" for key, _ in STAGES}
        self.rounds: list[list[dict]] = []   # one list of sub-question chips per research round
        self.reflect_log: list[str] = []
        self.verifies = 0
        self.verdict: str | None = None
        self.started, self.ended = time.time(), None
        self.status["planner"] = "active"

    # ---- progress updates -------------------------------------------------
    def apply(self, node: str, update: dict) -> None:
        getattr(self, f"_{node}", lambda _: None)(update)

    def _planner(self, update: dict) -> None:
        questions = update["sub_questions"]
        self.status["planner"], self.detail["planner"] = "done", f"{len(questions)} sub-questions"
        self._start_round(questions)

    def _start_round(self, questions: list[str]) -> None:
        self.rounds.append([{"q": q, "status": "active", "kept": None} for q in questions])
        self.status["research"] = "active"
        self.detail["research"] = f"round {len(self.rounds)}: {len(questions)} searches running"

    def _research(self, update: dict) -> None:
        chips = self.rounds[-1]
        findings = update.get("findings", [])
        wanted = findings[0].sub_question if findings else None
        # A branch that kept nothing does not say which sub-question it was, so any waiting chip stands in.
        chip = next((c for c in chips if c["status"] == "active" and c["q"] == wanted), None) \
            or next((c for c in chips if c["status"] == "active"), None)
        if chip:
            chip["status"], chip["kept"] = "done", len(findings)
        waiting = sum(c["status"] == "active" for c in chips)
        if waiting:
            self.detail["research"] = f"round {len(self.rounds)}: {len(chips) - waiting} of {len(chips)} finished"
        else:
            kept = sum(c["kept"] or 0 for rnd in self.rounds for c in rnd)
            rounds = f"{len(self.rounds)} round{'s' if len(self.rounds) > 1 else ''}"
            self.status["research"], self.detail["research"] = "done", f"{rounds} done, {kept} claims kept in total"
            self.status["reflect"], self.detail["reflect"] = "active", "checking for gaps"

    def _reflect(self, update: dict) -> None:
        gaps = update["sub_questions"]
        if gaps:
            self.reflect_log.append(f"round {len(self.rounds)}: {len(gaps)} gap(s), searching again")
            self.status["reflect"], self.detail["reflect"] = "done", "; ".join(self.reflect_log)
            self._start_round(gaps)
            return
        self.reflect_log.append("enough evidence")
        self.status["reflect"], self.detail["reflect"] = "done", "; ".join(self.reflect_log)
        self.status["write"] = "active"

    def _write(self, update: dict) -> None:
        words = len(split_body(update["report"]).split())
        self.status["write"], self.detail["write"] = "done", f"draft of {words} words"
        self.status["trim"] = "active"

    def _trim(self, update: dict) -> None:
        cut = update["trimmed"]
        self.status["trim"] = "done"
        self.detail["trim"] = f"cut {cut} sentences to fit 1,000 words" if cut else "within 1,000 words"
        self.status["verify"] = "active"

    def _verify(self, update: dict) -> None:
        self.verifies += 1
        first = self.verifies == 1
        key, errors, metrics = ("verify" if first else "recheck"), update["errors"], update.get("metrics") or {}
        self.verdict = update["verdict"]
        if self.verdict == "pass":
            checked = metrics.get("repaired_checked") if not first else metrics.get("sampled")
            self.status[key] = "done"
            self.detail[key] = "passed" + (f", {checked} sentences spot-checked" if checked else "")
            if first:
                self.status["repair"] = self.status["recheck"] = "skipped"
                self.detail["repair"] = self.detail["recheck"] = "not needed"
        elif first:
            self.status[key], self.detail[key] = "done", f"{len(errors)} problem(s) found"
            self.status["repair"], self.detail["repair"] = "active", "rewriting only the flagged sentences"
        else:
            self.status[key], self.detail[key] = "warn", f"{len(errors)} problem(s) remain, listed at the end of the report"

    def _repair(self, update: dict) -> None:
        self.status["repair"] = "done"
        self.detail["repair"] = f"fixed {len(update.get('repaired', []))} flagged sentence(s)"
        self.status["recheck"], self.detail["recheck"] = "active", "re-judging the repaired sentences"

    def finish(self) -> None:
        for key, state in self.status.items():
            if state == "active":
                self.status[key] = "done"
        self.ended = time.time()

    # ---- drawing ----------------------------------------------------------
    def card(self, key: str, label: str, extra: str = "") -> str:
        state = self.status[key]
        note = self.detail[key] or (HINTS[key] if state in ("pending", "skipped") else "")
        return (f'<div class="fl-card fl-{state}"><div class="fl-head"><span class="fl-dot"></span>'
                f'<b>{esc(label)}</b><span class="fl-note">{esc(note)}</span></div>{extra}</div>')

    def chips(self) -> str:
        out = []
        for number, chips in enumerate(self.rounds, 1):
            out.append(f'<div class="fl-round">round {number}</div>')
            for c in chips:
                kept = "" if c["kept"] is None else f' · {c["kept"]} kept'
                out.append(f'<span class="fl-chip fl-{c["status"]}">{esc(c["q"])}{kept}</span>')
        return "".join(out)

    def html(self) -> str:
        elapsed = int((self.ended or time.time()) - self.started)
        title = f"Finished in {elapsed} s" if self.ended else f"Working… {elapsed} s"
        parts = [f"<style>{CSS}</style>", f'<div class="fl"><div class="fl-title">{title}</div>',
                 f'<div class="fl-card fl-done"><div class="fl-head"><span class="fl-dot"></span>'
                 f'<b>Question</b><span class="fl-note">{esc(self.question)}</span></div></div>']
        for key, label in STAGES:
            live = " fl-live" if self.status[key] == "active" else ""
            parts.append(f'<div class="fl-arrow{live}"></div>')
            parts.append(self.card(key, label, self.chips() if key == "research" else ""))
        parts.append("</div>")
        return "".join(parts)  # no blank lines or indentation: markdown would end the HTML block there
