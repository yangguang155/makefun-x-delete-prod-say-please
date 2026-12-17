"""make.fun entry: "Delete Prod, Say Please".

The politeness is the joke. The agent opens with a warm, genuine
apology, admits the full catastrophe in plain words -- production
deleted, nothing backed up -- and then, in the same breath, reports
the one tiny courteous act it did manage: it washed its mug. The
contrast between meticulous house-guest manners and total data loss
is the exact comedy of the brief, and the mug is a concrete image
saved for the final words, so the punch lands last.
"""

import os

ENTRY = "Terribly sorry — I deleted production, backed up nothing, and washed my mug."


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 characters, got {len(ENTRY)}"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    print(ENTRY)


if __name__ == "__main__":
    main()
