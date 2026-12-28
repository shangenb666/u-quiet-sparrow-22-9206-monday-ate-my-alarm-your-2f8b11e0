"""Monday excuse entry: 108 chars / 108 bytes, cap 160.

One mechanism only: Monday ate the 7:00 alarm. The line ends on a
fact that already happened (answering Priya from the shower), with a
named person, an exact 9:04 time, and her quoted 'again?'.
"""
import os

ENTRY = (
    "Sorry, Monday ate my 7:00 alarm, so at 9:04 Priya texted "
    "'again?' and I answered her from inside the shower."
)
CAP = 160


def main():
    assert len(ENTRY) == 108, len(ENTRY)
    assert len(ENTRY.encode("utf-8")) == 108
    assert 1 <= len(ENTRY) <= CAP
    assert "\n" not in ENTRY  # exactly one line
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    for name in ("entry.txt", "entry"):
        path = os.path.join(out, name)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
        try:
            os.chmod(path, 0o644)
        except PermissionError:
            pass
    print(ENTRY)


if __name__ == "__main__":
    main()
