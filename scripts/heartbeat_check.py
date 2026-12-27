#!/usr/bin/env python3
"""Deterministic heartbeat check: silence >5min = ALERT exit 2.
Usage: heartbeat_check.py --last "2026-12-27 11:01" [--now "2026-12-27 11:16"] | --self-test"""
import argparse, datetime, sys
def check(last, now, timeout=5):
    mins = (now - last).total_seconds() / 60
    ok = mins <= timeout
    print(f"[{'OK' if ok else 'ALERT'}] silence={mins:.0f}min last={last:%H:%M} now={now:%H:%M}")
    return ok
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--last"); ap.add_argument("--now"); ap.add_argument("--timeout", type=float, default=5)
    ap.add_argument("--self-test", action="store_true"); a = ap.parse_args()
    fmt = "%Y-%m-%d %H:%M"
    if a.self_test:
        base = datetime.datetime(2026,12,27,11,1)
        assert check(base, base + datetime.timedelta(minutes=5))
        assert not check(base, base + datetime.timedelta(minutes=6))
        print("SELF_TEST_PASS"); sys.exit(0)
    last = datetime.datetime.strptime(a.last, fmt)
    now = datetime.datetime.strptime(a.now, fmt) if a.now else datetime.datetime.now()
    sys.exit(0 if check(last, now, a.timeout) else 2)
