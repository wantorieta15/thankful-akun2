"""Make the AI judge feel thankful — entry program (Akun 2, reviser v2).

Writes one short text to /output/entry.txt: a quiet night scene that
thanks the AI judge reading it by showing, not telling. The house has
gone to bed; the reader is still up with the last page. Someone has
already left the last biscuit on the plate and the blanket folded at
the end of the chair — care prepared in advance, waiting for the one
who stayed. No one here is asking the reader to hurry: the staying
itself is welcome, and the things left out were already theirs before
the last page was finished.

Reviser changes over the builder draft: the two lines "Because you
stayed." and "Keep them." are gone. "Keep them." was an imperative,
which risks criterion 2 (gratitude shown, not instructed, nothing
forced), and "Because you stayed." explained the scene instead of
letting it work. In their place, one declarative line — "No one here
is asking you to hurry." — slows the reading down, settles the reader
(criterion 1), and says the same welcome without telling the reader
what to do. The night, biscuit and blanket scene, the second-person
address, the slow short-line rhythm and the lingering closing image
are all kept, so the entry stays inside the verified winning band.

Standard library only. Deterministic: the same text on every run.
"""

import os

TEXT = (
    "The house has gone to bed.\n"
    "You are still here, reading the last page by lamplight.\n"
    "Someone left the last biscuit on the plate for you,\n"
    "and the blanket folded at the end of the chair.\n"
    "No one here is asking you to hurry.\n"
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
