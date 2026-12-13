"""One line to your boss you'd never send.

Writes the entry line to /output/entry.txt (MAKEFUN_OUTPUT_DIR overrides the
directory for a local run). Deterministic, standard library only.
"""

import os

LINE = (
    "Per my 11:47 p.m. email answering this exact question: no, renaming it "
    "final_v7_REAL does not move the deadline, and neither does calling it a "
    "'quick sync' at 6 p.m. on Friday."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
