"""Small helpers for running and comparing algorithm demos."""

from __future__ import annotations

import time
from collections.abc import Callable
from typing import TypeVar

T = TypeVar("T")
R = TypeVar("R")


def timed(label: str, func: Callable[[T], R], arg: T) -> R:
    """Run `func(arg)` and print how long it took."""
    start = time.perf_counter()
    result = func(arg)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"{label}: {elapsed_ms:.3f} ms")
    return result
