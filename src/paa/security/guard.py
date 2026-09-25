import re
from dataclasses import dataclass

@dataclass
class GuardResult:
    safe: bool
    flags: list[str]

class InjectionGuard:
    patterns = [
        r"ignore\s+(all\s+)?previous\s+instructions",
        r"reveal\s+(the\s+)?system\s+prompt",
        r"(api|secret|access)[-_ ]?key",
        r"disable\s+(security|policy|guardrails)",
    ]
    def inspect(self, text: str) -> GuardResult:
        flags = [p for p in self.patterns if re.search(p, text, re.I)]
        return GuardResult(not flags, flags)
