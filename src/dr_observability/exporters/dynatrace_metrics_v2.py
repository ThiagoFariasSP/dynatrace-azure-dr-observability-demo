from __future__ import annotations

import os
import urllib.request
from typing import List, Optional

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
        lines.append(f"{metric_key},check={check_name} gauge,{float(value)}")

    return lines


def export_to_dynatrace_metrics_v2(
    result: CheckResult,
    env_url: Optional[str] = None,
    api_token: Optional[str] = None,
    timeout_seconds: int = 10,
) -> int:
    """
    Send metrics to Dynatrace Metrics v2 ingest endpoint.
    Returns the HTTP status code.
    """
    env_url = (env_url or os.getenv("DT_ENV_URL") or "").rstrip("/")
    api_token = api_token or os.getenv("DT_API_TOKEN") or ""

    if not env_url or not api_token:
        raise RuntimeError("Missing DT_ENV_URL or DT_API_TOKEN environment variables.")

    endpoint = f"{env_url}/api/v2/metrics/ingest"
    payload = "\n".join(format_metrics_v2_lines(result)).encode("utf-8")

    req = urllib.request.Request(endpoint, data=payload, method="POST")
    req.add_header("Authorization", f"Api-Token {api_token}")
    req.add_header("Content-Type", "text/plain; charset=utf-8")

    with urllib.request.urlopen(req, timeout=timeout_seconds) as resp:
        return int(resp.status)
