from pathlib import Path
import subprocess, sys

sys.path.insert(0, str(Path(__file__).parent))
import main

t = main.TEXT
print(f"chars={len(t)} bytes={len(t.encode())}")
assert 1 <= len(t) <= 160, "gate 1..160 chars"
assert len(t) == 103, "pinned length: buckets + named artifact, no padding (revise)"
assert t.strip(), "not only whitespace"
lower = t.lower()
assert lower.startswith("deployed the new sign-in page,"), "shipped bucket first, named object"
assert "fixing auth," in lower, "bucket working"
assert "blocked where rollback deletes" in lower, "bucket blocked explicit"
assert t.count(".") == 1 and t.count(",") == 2, "one sentence, two napas"
assert "#" not in t and "\n" not in t, "single line, no markdown, no PR token"
# pivot constraints: informative named artifact last, no tail, not primed by setup
assert t.rstrip().endswith("condition."), "last token is the named artifact pivot"
assert t.rstrip().split()[-1] == "condition." and t.rstrip().split()[-2] == "verified-only", "pivot tail check"
assert lower.count("condition") == 1, "pivot primed or repeated"
assert lower.count("verified-only") == 1, "named artifact must appear once"
assert lower.count("rollback") == 1 and lower.count("deletes") == 1, "second handle must appear once"
for banned in ["shipped the refresh", "working on auth", "token", "column", "opens.", "still works", "127.0.0.1", "5512", "post-it", "drawer", "sealed", "blank page", "guest", "localhost"]:
    assert banned not in lower, f"banned cluster/template: {banned}"
# runnable entrypoint writes /output/entry.txt verbatim
subprocess.run([sys.executable, str(Path(__file__).parent / "main.py")], check=True)
got = Path("/output/entry.txt").read_text(encoding="utf-8")
assert got == t, f"output mismatch: {got!r} != {t!r}"
print("PASS")
