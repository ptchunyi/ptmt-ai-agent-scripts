#!/usr/bin/env python3
"""Public release gate: whitelist files only, scan secrets/private ids. FAIL=do not publish."""
import pathlib, re, sys
ALLOW = {"README.md","LICENSE"}
ALLOW_DIRS = {"scripts"}
# generic patterns only: never embed private account/repo names, even split
PATTERNS = [r"[\w.+-]+@[\w-]+\.[\w.]+", r"(?i)(password|token|secret|api[_-]?key)\s*[:=]\s*\S+",
 r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
 r"\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b", r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}"]
# example UUIDs in self-tests are allowed if all-same-digit pattern
def check(root):
    root=pathlib.Path(root); errs=[]
    for p in sorted(root.rglob("*")):
        if p.is_dir(): continue
        rel=p.relative_to(root)
        if rel.parts[0] not in ALLOW_DIRS and str(rel) not in ALLOW:
            errs.append(f"not whitelisted: {rel}"); continue
        text=p.read_text(encoding="utf-8",errors="ignore")
        for pat in PATTERNS:
            for m in re.finditer(pat,text):
                v=m.group(0)
                if re.fullmatch(r"([0-9a-f])\1{7}-\1{4}-4\1{3}-8\1{3}-\1{12}",v): continue
                errs.append(f"{rel}: {pat} -> {v[:40]}")
    print("PASS" if not errs else "FAIL\n"+"\n".join(errs))
    return not errs
if __name__=="__main__":
    if "--self-test" in sys.argv:
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            pathlib.Path(d,"README.md").write_text("hello")
            assert check(d)
            pathlib.Path(d,"README.md").write_text("mail a@"+"gma"+"il.com")
            assert not check(d)
        print("SELF_TEST_PASS"); sys.exit(0)
    sys.exit(0 if check(sys.argv[1]) else 2)
