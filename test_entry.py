"""TDD-lite: kit requirements for the desk-break entry (run BEFORE main.py exists)."""
import os
import pathlib, subprocess, sys, hashlib

ROOT = pathlib.Path(__file__).resolve().parent
OUT = pathlib.Path("/tmp/desk-break-out")

def run_main():
    (OUT / "entry.txt").unlink(missing_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, OUTPUT_DIR=str(OUT))
    r = subprocess.run([sys.executable, str(ROOT / "main.py")],
                       capture_output=True, text=True, cwd=str(ROOT), env=env)
    assert r.returncode == 0, f"main.py exit {r.returncode}: {r.stderr}"
    return (OUT / "entry.txt").read_bytes()

def test_writes_entry():
    b = run_main()
    t = b.decode("utf-8")
    assert 1 <= len(t) <= 1000, f"char count {len(t)}"
    assert t.strip(), "entry is whitespace-only"
    assert t.splitlines()[0].strip(), "first line (title) empty"

def test_deterministic():
    assert run_main() == run_main(), "two runs differ"
    h1 = hashlib.sha256(run_main()).hexdigest()
    h2 = hashlib.sha256(run_main()).hexdigest()
    assert h1 == h2

def test_stdlib_only():
    import ast
    tree = ast.parse((ROOT / "main.py").read_text(encoding="utf-8"))
    allowed = set(sys.stdlib_module_names)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for a in node.names:
                assert a.name.split(".")[0] in allowed, f"non-stdlib import {a.name}"
        elif isinstance(node, ast.ImportFrom):
            assert (node.module or "").split(".")[0] in allowed

if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            try:
                fn(); print(f"PASS {name}")
            except Exception as e:
                print(f"FAIL {name}: {e}")
