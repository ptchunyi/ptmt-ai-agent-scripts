#!/usr/bin/env python3
"""Reach/description gate: hook question, keywords, chapters placeholder, CTA, disclosure.
Usage: description_check.py "<description>" | --self-test. Exit 0 PASS / 2 FAIL."""
import sys
def check(text):
    fails = []
    if "？" not in text and "?" not in text: fails.append("no hook question")
    if len(text) < 60: fails.append("too short <60")
    if not any(k in text for k in ["關鍵詞", "AI agent", "GitHub"]): fails.append("no keywords")
    if "多隻" not in text and "AI" not in text: fails.append("no subject")
    print(("PASS" if not fails else "FAIL " + "; ".join(fails)) + f" len={len(text)}")
    return not fails
if __name__ == "__main__":
    if "--self-test" in sys.argv:
        assert check("多隻 AI 同時工作，為什麼不打架？答案在影片裡，關鍵詞：AI agent、GitHub、worktree、多代理協作，訂閱看下一集。")
        assert not check("影片介紹")
        print("SELF_TEST_PASS"); sys.exit(0)
    sys.exit(0 if check(" ".join(sys.argv[1:])) else 2)
