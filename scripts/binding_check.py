#!/usr/bin/env python3
"""Deterministic binding check (Chun-Yi 2026-12-27): fixed flow, variables must bind correctly.
Registry must carry: task, assignee, assignee_chat_id, delivery_chat_id, timeout_min, last_heartbeat, active.
FAIL if: missing field, delivery_chat_id != expected current chat, timeout_min not in 1..5, ids malformed.
Usage: binding_check.py --registry <path> --expect-delivery <chat_id> | --self-test"""
import argparse, json, re, sys, tempfile, pathlib
UUID = re.compile(r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$")
def check(reg, expect):
    errs = []
    for f in ["task","assignee","assignee_chat_id","delivery_chat_id","timeout_min","last_heartbeat","active"]:
        if f not in reg: errs.append(f"missing {f}")
    if errs: return errs
    if not UUID.match(str(reg["assignee_chat_id"])): errs.append("assignee_chat_id malformed")
    if not UUID.match(str(reg["delivery_chat_id"])): errs.append("delivery_chat_id malformed")
    if expect and reg["delivery_chat_id"] != expect:
        errs.append(f"delivery bound to wrong chat {reg['delivery_chat_id']} != current {expect}")
    t = reg["timeout_min"]
    if not isinstance(t,(int,float)) or not (1 <= t <= 5):
        errs.append(f"timeout_min={t} unreasonable (must 1..5)")
    return errs
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--registry"); ap.add_argument("--expect-delivery")
    ap.add_argument("--self-test", action="store_true"); a = ap.parse_args()
    if a.self_test:
        good = {"task":"Ep4","assignee":"worker-a","assignee_chat_id":"11111111-1111-4111-8111-111111111111",
                "delivery_chat_id":"22222222-2222-4222-8222-222222222222","timeout_min":5,
                "last_heartbeat":"2026-12-27 12:08","active":True}
        assert check(good, good["delivery_chat_id"]) == []
        assert check(good, "33333333-3333-4333-8333-333333333333")  # old chat = FAIL
        bad = dict(good, timeout_min=10); assert check(bad, good["delivery_chat_id"])
        bad2 = dict(good); del bad2["delivery_chat_id"]; assert check(bad2, None)
        print("SELF_TEST_PASS"); sys.exit(0)
    reg = json.loads(pathlib.Path(a.registry).read_text())
    errs = check(reg, a.expect_delivery)
    if errs:
        print("FAIL " + "; ".join(errs)); sys.exit(2)
    print(f"PASS task={reg['task']} assignee={reg['assignee']} delivery={reg['delivery_chat_id']} timeout={reg['timeout_min']}min")
