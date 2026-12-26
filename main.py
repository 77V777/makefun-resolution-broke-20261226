import os
TEXT = "I resolved to quit snacking after midnight, so now I just call 12:40 a.m. 'pre-breakfast' and keep a fork by the fridge."
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
dest = os.path.join(out_dir, "entry.txt")
with open(dest, "w", encoding="utf-8") as fh:
    fh.write(TEXT)
os.chmod(dest, 0o644)
