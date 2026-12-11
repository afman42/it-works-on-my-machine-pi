import os


text = "The demo worked because the one env var nobody documented, CACHE_BUST=never, has sat in my shell history since March — and prod never got the memo."

assert 1 <= len(text) <= 200
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as output_file:
    output_file.write(text)
