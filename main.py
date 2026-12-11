import os


ENTRY_TEXT = "The demo worked because the one env var nobody documented, CACHE_BUST=never, has sat in my shell history since March — and prod never got the memo."


def write_entry():
    assert 1 <= len(ENTRY_TEXT) <= 200
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as output_file:
        output_file.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
