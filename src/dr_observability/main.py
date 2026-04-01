from __future__ import annotations

from dr_observability.checks.mock_dr_check import MockDRCheck
from dr_observability.exporters.console import export_to_console


def main() -> None:
    result = MockDRCheck().run()
    export_to_console(result)


if __name__ == "__main__":
    main()