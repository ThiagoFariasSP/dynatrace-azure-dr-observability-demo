from __future__ import annotations

from typing import List

from dr_observability.checks.base import CheckResult


def format_metrics_v2_lines(result: CheckResult) -> List[str]:
    """
    Convert a CheckResult into Dynatrace Metrics v2 line protocol strings.

    Example output line:
      custom.dr.rpo_minutes,check=mock_dr_readiness gauge,15.0
    """
    lines: List[str] = []
    check_name = result.name

    for key, value in result.metrics.items():
        metric_key = f"custom.{key}"
        # dimension: check=<check_name>
        lines.append(f"{metric_key},check={check_name} gauge,{float(value)}")

    return lines
