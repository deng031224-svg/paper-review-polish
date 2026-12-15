#!/usr/bin/env python3
"""Flag common defensive phrasing in Chinese/English Markdown or plain text."""
import argparse
import re
import sys
from pathlib import Path

PATTERN = re.compile(
    r"(?:但[，,\s]*)?(?:尚不能判定|尚不足以证明|"
    r"(?:尚)?不能排除|(?:尚)?无法排除|(?:尚)?不能得出(?:任何)?结论|仅能说明|"
    r"(?:(?:仍|尚)?需(?:要)?|应当?)[谨慎]+(?:解读|解释|看待)|"
    r"仍需进一步研究(?:证实|验证)?|有待进一步研究)"
    r"|\b(?:can(?:not|['’]t) rule out|could not rule out|"
    r"(?:does|do|did) not (?:in itself )?prove|"
    r"(?:should|must) be interpreted with caution|"
    r"(?:further|more) (?:research|studies) (?:is|are) (?:needed|required))\b",
    re.IGNORECASE,
)
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
REFERENCE_HEADING = re.compile(
    r"^\s{0,3}#{1,6}\s+(?:参考文献|References|Bibliography)\s*#*\s*$", re.IGNORECASE
)


def scan(text):
    """Yield (1-based line, 1-based starting column, matching span)."""
    fence = None
    references = False
    for n, line in enumerate(text.splitlines(), 1):
        opening = FENCE.match(line)
        if opening:
            mark = opening[1]
            if fence is None:
                fence = mark
            elif mark[0] == fence[0] and len(mark) >= len(fence) and not line[opening.end():].strip():
                fence = None
            continue
        if fence:
            continue
        if REFERENCE_HEADING.match(line):
            references = True
            continue
        if references and re.match(r"^\s{0,3}#{1,6}\s", line):
            references = False
        if not references:
            for match in PATTERN.finditer(line):
                yield n, match.start() + 1, match.group()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("manuscript", help="UTF-8 text/Markdown pathname, or - for stdin")
    args = ap.parse_args(argv)
    try:
        content = sys.stdin.read() if args.manuscript == "-" else Path(args.manuscript).read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as err:
        ap.exit(2, f"Cannot read manuscript: {err}\n")
    hits = list(scan(content))
    for line, col, phrase in hits:
        print(f"{line}:{col}: {phrase}")
    if not hits:
        print("No listed defensive phrases detected; review evidence and wording manually.")
    return 1 if hits else 0


if __name__ == "__main__":
    raise SystemExit(main())
