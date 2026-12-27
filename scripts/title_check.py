#!/usr/bin/env python3
"""ptmt YouTube title format/red-line checker. Screens truncation + red lines.
Does NOT predict views/CTR. Exit 0 = all pass, 2 = warnings, 3 = red-line fail."""
import re, sys

RED = ["根治", "保證", "一招終結", "不用吃藥", "不用打針", "一定有效", "立刻見效",
       "馬上好", "治好", "根除", "永不復發", "免手術", "第一名", "全台第一", "震驚", "必看"]
SERIES_HEAD = re.compile(r"^(Ep\d+|PTMT|第\d+集)", re.I)

def check(t: str):
    issues, warns = [], []
    main = t.split("｜")[0].split("|")[0].strip()
    if any(w in t for w in RED):
        issues.append("red-line word (absolute claim / clickbait)")
    if SERIES_HEAD.match(t):
        warns.append("series/brand at head; move to tail suffix")
    if len(t) > 40:
        warns.append(f"total {len(t)} chars > 40, mobile truncation risk")
    if len(main) > 24:
        warns.append(f"main hook {len(main)} chars > 24, front 15 must carry topic")
    if len(main) < 6:
        warns.append("main hook too short, topic may be hidden")
    if t.count("!") + t.count("！") > 1:
        warns.append("exclamation stacking")
    if t.count("#") > 1:
        warns.append("hashtag stacking; move to description")
    if re.search(r"[A-Z]{6,}", t):
        warns.append("ALL-CAPS run")
    hooks = []
    if re.search(r"\d", main): hooks.append("number")
    if "？" in main or "?" in main: hooks.append("question")
    if any(w in main for w in ["後悔", "太晚", "不是", "差在哪", "為什麼", "先學", "不用"]): hooks.append("curiosity/contrast")
    if any(w in main for w in ["物理治療", "治療師", "長輩", "新手", "零基礎"]): hooks.append("identity")
    return issues, warns, hooks

def main():
    titles = sys.argv[1:]
    if not titles or titles == ["--self-test"]:
        titles = ["後悔太晚懂 GitHub，少走 3 個坑｜PTMT AI 入門 Ep1",
                  "Ep3 PTMT 標題教學震驚必看！！！#AI #教學 #Shorts",
                  "這個動作保證有效｜PTMT 衛教短片",
                  "42 張工單沒分類，AI 團隊先亂了｜PTMT AI 入門 Ep3"]
    worst = 0
    for t in titles:
        issues, warns, hooks = check(t)
        status = "FAIL" if issues else ("WARN" if warns else "PASS")
        worst = max(worst, 3 if issues else (2 if warns else 0))
        print(f"[{status}] {t}")
        print(f"  len={len(t)} hooks={','.join(hooks) or 'none'} front15={t[:15]}")
        for i in issues: print(f"  FAIL: {i}")
        for w in warns: print(f"  warn: {w}")
    if sys.argv[1:] == ["--self-test"]:
        assert worst == 3, "self-test expects red-line fixture to FAIL"
        print("SELF_TEST_PASS")
        return 0
    return worst

if __name__ == "__main__":
    sys.exit(main())
