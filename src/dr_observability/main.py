from __future__ import annotations

from dr_observability.checks.mock_dr_check import MockDRCheck


def main() -> None:
    result = MockDRCheck().run()

    print(f"check_name={result.name}")
    print(f"ok={result.ok}")
    print(f"message={result.message}")

    for key, value in result.metrics.items():
        print(f"metric.{key}={value}")


if __name__ == "__main__":
    main()
