"""Entry writer for the make.fun bounty "The 2024 TODO Alibi".

Writes the one-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output) and verifies it by reading it back.
"""

import os

ENTRY = (
    "I reclassified the 2024 TODO as a dependency after "
    "19 downstream comments started referencing it; "
    "it has consumers now."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")

    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)

    with open(entry_path, "r", encoding="utf-8") as handle:
        written = handle.read()

    assert written == ENTRY, "entry.txt does not match ENTRY exactly"
    assert 1 <= len(written) <= 200, "entry must be 1-200 characters"
    assert "\n" not in written and "\r" not in written, "entry must be one line"
    assert "2024 TODO" in written, "entry must mention the 2024 TODO"
    assert "as a dependency" in written, "entry must name the reclassification"
    assert written.count(".") == 1 and written.endswith("."), "one sentence only"
    assert "19 downstream comments" in written, "entry must cite the comment count"
    assert written.endswith("consumers now."), "entry must end on the punchline"

    print(f"entry.txt written: {len(written)} characters")


if __name__ == "__main__":
    main()
