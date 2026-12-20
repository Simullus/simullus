"""CLI entrypoint for the public `simullus` PyPI reservation package."""

import argparse
import json
from . import __version__, info


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="simullus",
        description="Simullus On-Premises Thermal Calibration & OOD Reliability Runtime",
    )
    parser.add_argument("--version", action="version", version=f"simullus {__version__}")
    parser.add_argument("--json", action="store_true", help="Print package metadata as JSON")
    args = parser.parse_args()

    meta = info()
    if args.json:
        print(json.dumps(meta, indent=2))
        return

    print(f"Simullus Thermal Calibration & OOD Reliability Runtime (v{__version__} · Official PyPI Namespace)")
    print("Vendor     : Simullus, Inc. (Delaware C-Corp · San Francisco, CA)")
    print("Website    : https://www.simullus.com  |  Benchmarks: https://simullus.dev/en/")
    print("On-Prem SDK: Full C++/GPU calibration kernels ship as signed air-gapped wheels.")
    print("Pilot Req. : jerry@simullus.com")


if __name__ == "__main__":
    main()
