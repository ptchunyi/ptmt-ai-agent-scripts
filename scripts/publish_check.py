#!/usr/bin/env python3
"""Deterministic publish flow gate. Variables in JSON, steps fixed.
Usage: publish_check.py manifest.json | --self-test
Manifest: video_id, titles[3], description, keywords[], ai_disclosure, approved_by, thumbnail_text"""
import json, pathlib, sys, tempfile
REQUIRED = ["video_id","titles","description","keywords","ai_disclosure","approved_by","thumbnail_text"]
def check(m):
    fails = [f"missing {k}" for k in REQUIRED if not m.get(k)]
    if len(m.get("titles", [])) != 3: fails.append("titles must be 3")
    if m.get("ai_disclosure") is not True: fails.append("ai_disclosure must be true")
    desc = m.get("description","")
    for kw in m.get("keywords", []):
        if kw not in desc: fails.append(f"keyword not in description: {kw}")
    if "？" not in desc: fails.append("no hook question")
    print(("PASS" if not fails else "FAIL " + "; ".join(fails)))
    return not fails
STEPS = ["1 驗 manifest（本腳本）","2 Studio 開影片編輯頁","3 填介紹（變數）","4 AI 揭露=是","5 改公開","6 開標題 A/B 三版（變數）","7 儲存","8 公開頁讀回驗收（標題輪播/介紹/揭露）","9 回寫發布紀錄與 skill"]
if __name__ == "__main__":
    if "--self-test" in sys.argv:
        good = {"video_id":"PdCnliJifLw","titles":["a","b","c"],"description":"多隻 AI 為什麼不打架？關鍵詞 worktree Orca","keywords":["worktree","Orca"],"ai_disclosure":True,"approved_by":"Chun-Yi","thumbnail_text":"分床睡"}
        assert check(good); assert not check({"video_id":"x"})
        print("SELF_TEST_PASS"); print("\n".join(STEPS)); sys.exit(0)
    m = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    ok = check(m)
    if ok: print("\n".join(STEPS))
    sys.exit(0 if ok else 2)
