"""Keep Windows from idle-sleeping while a long benchmark run is alive (no power setting is changed).

Calls ``SetThreadExecutionState(ES_CONTINUOUS | ES_SYSTEM_REQUIRED)`` and holds it until the watched process exits,
then clears it. It does not prevent sleep on lid close or a manual sleep. The final campaign of 2026-11-17 paused for
~15 h when the laptop slept (the run resumed by itself on wake).

Usage: python scripts/benchmark/keep_awake.py <pid>
"""
from __future__ import annotations

import ctypes
import sys
import time

import psutil

ES_CONTINUOUS = 0x80000000
ES_SYSTEM_REQUIRED = 0x00000001


def main() -> int:
    pid = int(sys.argv[1])
    kernel32 = ctypes.windll.kernel32
    kernel32.SetThreadExecutionState(ES_CONTINUOUS | ES_SYSTEM_REQUIRED)
    try:
        while psutil.pid_exists(pid):
            time.sleep(30)
    finally:
        kernel32.SetThreadExecutionState(ES_CONTINUOUS)
    return 0


if __name__ == "__main__":
    sys.exit(main())
