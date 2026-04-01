from __future__ import annotations

import os

from dr_observability.checks.mock_dr_check import MockDRCheck
from dr_observability.exporters.console import export_to_console
from dr_observability.exporters.dynatrace_metrics_v2 import export_to_dynatrace_metrics_v2


def main() -> None:
    result = MockDRCheck().run()

    export_dynatrace = os.getenv("EXPORT_DYNATRACE", "").strip().lower() in {"1", "true", "yes", "on"}

    if export_dynatrace:
        status = export_to_dynatrace_metrics_v2(result)
        print(f"dynatrace_export_status={status}")
    else:
        export_to_console(result)


if __name__ == "__main__":
    main()

