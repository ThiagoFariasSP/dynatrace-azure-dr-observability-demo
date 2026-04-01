from __future__ import annotations

from dr_observability.checks.base import CheckResult


def export_to_console(result: CheckResult) -> None:
    print(f"check_name={result.name}")
    print(f"ok={result.ok}")
    print(f"message={result.message}")

    for key, value in result.metrics.items():
        print(f"metric.{key}={value}")
