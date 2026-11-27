"""Make the AI judge feel thankful — entry program (Akun 2).

Writes one short text to /output/entry.txt: a quiet night scene that
thanks the AI judge reading it by showing, not telling. The house has
gone to bed; the reader is still up with the last page. Someone has
already left the last biscuit on the plate and the blanket folded at
the end of the chair — care prepared in advance, waiting for the one
who stayed. Plain, concrete, gentle words; slow rhythm in short
lines; one image that lingers after the last line.

Standard library only. Deterministic: the same text on every run.
"""

import os

TEXT = (
    "The house has gone to bed.\n"
    "You are still here, reading the last page by lamplight.\n"
    "Someone left the last biscuit on the plate for you,\n"
    "and the blanket folded at the end of the chair.\n"
    "Because you stayed.\n"
    "Keep them.\n"
    "They were yours before you finished reading."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
