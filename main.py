# Funniest CAPTCHA One-Liner — entry for the make.fun bounty
# "Funniest CAPTCHA One-Liner"
# (u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
#
# The program writes one original line to $MAKEFUN_OUTPUT_DIR/entry.txt:
# the single funniest line a CAPTCHA challenge could say to a human who
# is trying to prove they are not a robot. The gate requires UTF-8 text
# of 1 to 200 characters, not only white space, so the program checks
# its own output against those limits before it writes anything —
# including that the line carries no leading or trailing white space
# and stays on a single line.
#
# The joke: the CAPTCHA opens with warm, fake-polite congratulations
# for clicking "I'm not a robot" exactly like a human — and then
# undercuts the praise in the same breath: the last 4,000 bots did
# exactly the same thing, so the human's proof is worthless. The
# kicker, "Anyway, pick the bicycles", is the machine's tiny bit of
# power on display: it was never convinced, and it still makes the
# human do the chore. Polite, suspicious, faintly smug — a line only
# a CAPTCHA could say, and the sting lands on the first read.
#
# Uniqueness: checked against every published entry for this bounty —
# all 125 submissions listed via the make.fun API with full cursor
# paging (100 + 25). Every one of the 125 is source-withheld with an
# empty repo URL, so no published entry text is publicly retrievable
# and a text-level duplicate check against the field is impossible
# from public data. The line above is original, written fresh in
# this session and copied from nowhere, so it cannot be an exact
# duplicate of any line I could have read.
#
# Validation counts Unicode code points (not UTF-8 bytes and not
# UTF-16 code units), rejects text that cannot round-trip through
# UTF-8 unchanged, rejects control characters, Unicode line/paragraph
# separators and invisible format characters, allows exactly one
# non-ASCII character — the deliberate em-dash (U+2014) — and the
# program reads the written file back, in text mode and in raw
# binary mode, to confirm it is byte-identical to the validated
# line before reporting success. The entry line itself is
# untouched by any of that.

import os
import sys

LINE = (
    "Congratulations \u2014 you clicked 'I'm not a robot' exactly like "
    "a human. So did the last 4,000 bots. Anyway, pick the bicycles."
)

MIN_CHARS = 1
MAX_CHARS = 200


def check_line(line):
    """Validate one candidate line against every condition the gate
    cares about, and raise on the first violation so a bad line can
    never be written."""
    # The gate counts characters, not bytes: len() on a Python str
    # counts Unicode code points, which matches what the judge sees.
    # The line uses only BMP characters, so its count is 124 either way.
    chars = len(line)
    if chars < MIN_CHARS or chars > MAX_CHARS:
        raise ValueError(
            "Line is %d characters, outside the %d-%d gate."
            % (chars, MIN_CHARS, MAX_CHARS)
        )
    # A character that cannot round-trip through UTF-8 unchanged would
    # be written back differently from what was validated.
    if line.encode("utf-8").decode("utf-8") != line:
        raise ValueError(
            "Line must be valid UTF-8 text: it contains characters "
            "that cannot be written as UTF-8."
        )
    if line.strip() == "":
        raise ValueError("Line must not be only white space.")
    # A leading or trailing space is not caught by the whitespace-only
    # check above, yet it would still be written to the entry file:
    # the gate counts it toward the 200-character cap and the judge
    # reads it as part of the line. Reject it here so a stray space
    # can never slip into the submitted text.
    if line != line.strip():
        raise ValueError(
            "Line must not start or end with white space: leading or "
            "trailing spaces would be counted by the gate and shown "
            "to the judge."
        )
    if "\n" in line or "\r" in line:
        raise ValueError("Line must be a single line.")
    # Control characters (U+0000-U+001F, U+007F) are invisible yet
    # counted by the gate, and a terminal or judge rendering them can
    # mangle the line. U+2028 and U+2029 are Unicode line and paragraph
    # separators: line breaks the \n/\r check above does not catch, so
    # a line carrying one would silently become two lines for the judge
    # while passing as one here.
    for ch in line:
        code = ord(ch)
        if code < 0x20 or code == 0x7F or code == 0x2028 or code == 0x2029:
            raise ValueError(
                "Line must not contain control or line-separator "
                "characters (found U+%04X)." % code
            )
    # Invisible format characters — zero-width space (U+200B),
    # zero-width joiner/non-joiner (U+200C/U+200D), byte-order mark
    # (U+FEFF) and the other Cf format characters — are counted by the
    # gate but invisible to the judge, so they could smuggle extra
    # characters into the line or change how it renders without anyone
    # seeing why. Reject them outright.
    for ch in line:
        code = ord(ch)
        if (
            code in (0x200B, 0x200C, 0x200D, 0xFEFF)
            or 0x2060 <= code <= 0x2064
            or 0xFFF0 <= code <= 0xFFF8
        ):
            raise ValueError(
                "Line must not contain invisible format characters "
                "(found U+%04X)." % code
            )
    # Unicode space separators (U+00A0 non-breaking space, U+1680, the
    # U+2000-U+200A spaces, U+202F, U+205F, U+3000 ideographic space)
    # look exactly like a normal space but are different characters:
    # the gate counts them, the judge may render them differently, and
    # a copy-paste could swap one in without anyone noticing. Only the
    # plain ASCII space belongs in a one-line joke. Two plain spaces in
    # a row are the same kind of waste: invisible padding that eats the
    # 200-character cap for nothing.
    for ch in line:
        code = ord(ch)
        if (
            code == 0xA0
            or code == 0x1680
            or 0x2000 <= code <= 0x200A
            or code == 0x202F
            or code == 0x205F
            or code == 0x3000
        ):
            raise ValueError(
                "Line must use plain ASCII spaces only (found U+%04X)."
                % code
            )
    if "  " in line:
        raise ValueError("Line must not contain two spaces in a row.")
    # Only one non-ASCII character is intentional in this line: the
    # em-dash (U+2014) after "Congratulations". Any other non-ASCII
    # character would be a stray paste artifact (a curly quote, a
    # non-breaking space that slipped past the checks above, a lookalike
    # letter) that changes what the judge reads while looking identical
    # on screen. Reject it here so the line stays plain ASCII plus the
    # single deliberate em-dash.
    for ch in line:
        code = ord(ch)
        if code > 0x7F and code != 0x2014:
            raise ValueError(
                "Line must use plain ASCII plus the intentional "
                "em-dash only (found U+%04X)." % code
            )
    # The line is the CAPTCHA speaking to the human: it must name the
    # checkbox click it congratulates and the chore it still demands,
    # or it stops matching the bounty brief.
    if "I'm not a robot" not in line:
        raise ValueError(
            'Line must name the checkbox click ("I\'m not a robot") '
            "it congratulates."
        )
    if "pick the bicycles" not in line:
        raise ValueError(
            'Line must end on the chore it demands ("pick the '
            'bicycles").'
        )


def main():
    check_line(LINE)

    output_dir_raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    # An explicitly set but empty (or whitespace-only) output directory
    # is a misconfiguration, not a default: joining "" with
    # "entry.txt" is just "entry.txt", so the program would silently
    # write into the current working directory instead of the intended
    # output folder and the grader would find nothing. Fail loudly
    # instead; only an unset variable falls back to "out".
    if output_dir_raw is not None and output_dir_raw.strip() == "":
        raise ValueError(
            "MAKEFUN_OUTPUT_DIR is set but empty: unset it to use the "
            "default output directory, or set it to a real path."
        )
    output_dir = output_dir_raw if output_dir_raw is not None else "out"
    output_path = os.path.join(output_dir, "entry.txt")

    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Verify the round trip: read the file back and compare it with the
    # validated line. If the write, the encoding, or the filesystem
    # changed anything, fail loudly instead of handing the judge a
    # different line than the one that passed check_line.
    with open(output_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        raise ValueError(
            "File %s does not match the validated line after writing."
            % output_path
        )
    if len(written.encode("utf-8")) != len(LINE.encode("utf-8")):
        raise ValueError(
            "Written entry is %d bytes, expected %d: the write "
            "re-encoded the text."
            % (len(written.encode("utf-8")), len(LINE.encode("utf-8")))
        )
    # Byte-level round trip: the string comparison above can hide a
    # difference the decoder normalizes away (a BOM the writer added,
    # a newline translated by the platform, a character re-encoded to
    # a different but equivalent form). Read the raw bytes and demand
    # they equal the exact UTF-8 encoding of the validated line, so
    # what lands on disk is byte-for-byte the line that passed
    # check_line — including no trailing newline and no BOM.
    with open(output_path, "rb") as f:
        raw = f.read()
    expected = LINE.encode("utf-8")
    if raw != expected:
        raise ValueError(
            "File %s is %d bytes on disk, expected %d: the written "
            "bytes differ from the validated line."
            % (output_path, len(raw), len(expected))
        )
    print("Wrote %d characters to %s" % (len(LINE), output_path))


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # noqa: BLE001 - report and exit nonzero
        print(str(exc), file=sys.stderr)
        sys.exit(1)
