from __future__ import annotations

from dr_observability.checks.base import CheckResult


class MockDRCheck:
    name = "mock_dr_readiness"

    def run(self) -> CheckResult:
        # Deterministic mock metrics (always the same)
        metrics = {
            "dr.rpo_minutes": 15.0,
            "dr.rto_minutes": 60.0,
            "dr.backup_last_success_hours": 2.0,
        }

        ok = True
        message = "Mock DR readiness check passed."

        return CheckResult(
            name=self.name,
            metrics=metrics,
            ok=ok,
            message=message,
        )
