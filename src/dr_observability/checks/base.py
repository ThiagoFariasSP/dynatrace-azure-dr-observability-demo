from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Protocol


@dataclass(frozen=True)
class CheckResult:
    name: str
    metrics: Dict[str, float]
    ok: bool
    message: str = ""


class Check(Protocol):
    name: str

    def run(self) -> CheckResult:
        ...
