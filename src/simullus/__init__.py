"""Simullus official Python namespace & CLI stub (Simullus, Inc.)."""

__version__ = "0.0.1"
__author__ = "Simullus, Inc."
__url__ = "https://www.simullus.com"


def info() -> dict:
    """Return official Simullus package and on-prem evaluation metadata."""
    return {
        "package": "simullus",
        "version": __version__,
        "vendor": "Simullus, Inc. (Delaware C-Corp, San Francisco, CA)",
        "distribution": "Public namespace stub; full C++/GPU kernels ship via signed air-gapped enterprise wheel.",
        "website": "https://www.simullus.com",
        "benchmarks": "https://simullus.dev/en/",
        "contact": "jerry@simullus.com",
    }
