"""Print check output and also save it under evals/results/."""
import os
from datetime import datetime
from pathlib import Path


class Report:
    def __init__(self, name: str):
        stamp = datetime.now()
        self.path = Path(__file__).parent / "results" / f"{name}-{stamp:%Y-%m-%d-%H%M}.md"
        self.lines = [f"# {name}", "", f"Run: {stamp:%Y-%m-%d %H:%M}, model: "
                      f"{os.environ.get('FAST_MODEL', 'claude-haiku-5-5')}", ""]

    def add(self, line: str = "") -> None:
        print(line, flush=True)
        self.lines.append(line)

    def save(self) -> None:
        self.path.parent.mkdir(exist_ok=True)
        self.path.write_text("\n".join(self.lines) + "\n")
        print(f"\nsaved: {self.path}")
