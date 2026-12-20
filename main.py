#!/usr/bin/env python3
"""One Line From a Houseplant That Has Given Up.

A make.fun one-liner entry. The whole deliverable is a single line
spoken by a houseplant that has quietly given up on its owner, on
the watering schedule, and on pretending the windowsill is fine.

This program validates the chosen line and writes it, followed by
a trailing newline, to ``entry.txt`` inside the output directory
named by the ``OUTPUT_DIR`` environment variable (falling back to
``/output`` when the variable is unset or empty).

Only the Python 3 standard library is used, so the entry runs in
a bare grading image with no third-party packages installed.
"""

import os
import sys

# ---------------------------------------------------------------------------
# Candidate lines considered while drafting this entry.
#
# The brief asks for short, specific, and instantly recognizable, and
# explicitly warns against generic "water me" jokes. Each candidate
# below was judged on three things: does it sound like a plant, does
# it sound resigned rather than merely thirsty, and does it land in
# a single read without any setup?
# ---------------------------------------------------------------------------

CANDIDATES = [
    # Dust is a nice specific detail, but the joke is mostly about
    # neglect in general; any neglected object could say it.
    "I've made peace with the dust; it's the only thing here that shows up daily.",
    # The radiator line is dry and visual, but it reads more like a
    # plant losing a fight than a plant that has stopped caring.
    "The radiator and I have an understanding now. It wins.",
    # Rotating a plant for even growth is a real owner ritual, and
    # the sarcasm is good, though it needs that ritual explained.
    "No, keep rotating me. I love pretending this is a new view.",
    # Sunday apologies capture the watering schedule well, but the
    # line leans on the owner showing up at all, which is hopeful.
    "Please stop apologizing to me on Sundays. We both know.",
    # Matching-energy is a fun modern phrase, yet it could come from
    # a roommate, a coworker, or anyone else in a one-liner contest.
    "I'm not dying, I'm just finally matching your energy.",
    # Leaning toward the light is the most plant-specific behaviour
    # on the list, and giving that up is a quiet, total surrender.
    "I've stopped leaning toward the light; it knows where I live.",
    # A dropped leaf is something every houseplant owner has seen,
    # and reframing it as a deliberate resignation is specific,
    # deadpan, and devastating. This is the winner: the plant is
    # not begging, not wilting theatrically, just handing in notice
    # the only way a plant can, one leaf at a time.
    "I dropped that leaf on purpose — consider it my two weeks' notice.",
]

# The chosen line: the last candidate, for the reasons noted above.
LINE = CANDIDATES[-1]

# Validation bounds for a one-liner entry.
MIN_LENGTH = 1
MAX_LENGTH = 160

# The fixed output filename expected by the grader.
OUTPUT_FILENAME = "entry.txt"

# Default output directory when OUTPUT_DIR is not provided.
DEFAULT_OUTPUT_DIR = "/output"


def _control_and_spacing_problems(line):
    """Return problems for control characters and double spaces.

    A one-liner must be plain printable text: any C0/C1 control
    character (including tab) would corrupt the single-line file
    the grader reads, and a run of two spaces is almost always a
    drafting typo that changes how the line renders. Each offending
    character is named by code point and position so the failure
    points at the exact spot instead of just saying "invalid".
    """
    problems = []

    for index, char in enumerate(line):
        code = ord(char)
        # Newline / carriage-return get their own named problem in
        # validate(); do not report them twice here.
        if char in ("\n", "\r"):
            continue
        if code < 0x20 or 0x7F <= code <= 0x9F:
            problems.append(
                "control character U+%04X at position %d" % (code, index)
            )

    start = line.find("  ")
    while start != -1:
        problems.append(
            "consecutive double spaces starting at position %d" % start
        )
        start = line.find("  ", start + 2)

    return problems


def validate(line):
    """Check that ``line`` is a valid one-liner entry.

    Returns a list of human-readable problems; an empty list means
    the line is valid. The rules are deliberately strict so that a
    malformed entry fails loudly here instead of at grading time:

    * it must be a string,
    * it must contain no newline or carriage-return characters,
    * it must be between 1 and 160 characters long,
    * it must contain at least one non-whitespace character,
    * it must not start or end with a space,
    * it must contain no control characters, and
    * it must contain no consecutive double spaces.
    """
    problems = []

    if not isinstance(line, str):
        return ["line is not a string: %r" % (line,)]

    for index, char in enumerate(line):
        if char in ("\n", "\r"):
            problems.append(
                "%s character at position %d; a one-liner must be "
                "a single line" % ("newline" if char == "\n" else "carriage-return", index)
            )

    if len(line) < MIN_LENGTH:
        problems.append(
            "line is %d characters; minimum is %d (short by %d)"
            % (len(line), MIN_LENGTH, MIN_LENGTH - len(line))
        )

    if len(line) > MAX_LENGTH:
        problems.append(
            "line is %d characters; maximum is %d (over by %d)"
            % (len(line), MAX_LENGTH, len(line) - MAX_LENGTH)
        )

    if not line.strip():
        problems.append(
            "line is empty or all whitespace (%d characters, none printable)"
            % len(line)
        )

    if line.startswith(" "):
        problems.append("line starts with a space at position 0")

    if line.endswith(" ") and len(line) > 1:
        problems.append(
            "line ends with a space at position %d" % (len(line) - 1)
        )

    problems.extend(_control_and_spacing_problems(line))

    return problems


def output_directory():
    """Return the directory the entry file should be written to.

    The ``OUTPUT_DIR`` environment variable wins when it is set to
    a non-empty value; otherwise the conventional ``/output`` path
    used by the grading harness is returned.
    """
    configured = os.environ.get("OUTPUT_DIR", "")
    if configured.strip():
        return configured
    return DEFAULT_OUTPUT_DIR


def write_entry(line, directory):
    """Write ``line`` plus a trailing newline into ``directory``.

    The directory is created if it does not already exist and is
    never cleared, so other files placed there by the harness are
    left untouched. The file is written with a plain ``open()`` to
    the fixed filename and then chmodded to 0644 so it is readable
    regardless of the process umask. Returns the full file path.
    """
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
        handle.write("\n")
    os.chmod(path, 0o644)
    return path


def main(argv=None):
    """Validate the line, write the entry file, and report success.

    On validation failure every problem is printed to stderr and
    the program exits 1 without writing anything. On success the
    line, its character count, and the output path are printed to
    stdout and the program exits 0.

    ``--self-test`` validates the line and prints OK without
    writing anything, so the entry can be checked without touching
    the output directory. Any other argument is an error (exit 2).
    """
    args = list(sys.argv[1:] if argv is None else argv)
    if args not in ([], ["--self-test"]):
        print(
            "error: unknown argument(s): %s (only --self-test is supported)"
            % " ".join(args),
            file=sys.stderr,
        )
        return 2

    problems = validate(LINE)
    if problems:
        for problem in problems:
            print("error: %s" % problem, file=sys.stderr)
        return 1

    if args == ["--self-test"]:
        print(
            "OK: %d/%d characters, line is valid" % (len(LINE), MAX_LENGTH)
        )
        return 0

    directory = output_directory()
    if os.path.exists(directory) and not os.path.isdir(directory):
        print(
            "error: OUTPUT_DIR %r exists and is not a directory" % directory,
            file=sys.stderr,
        )
        return 1
    try:
        path = write_entry(LINE, directory)
    except OSError as exc:
        print(
            "error: could not write entry to %r: %s" % (directory, exc),
            file=sys.stderr,
        )
        return 1

    print(LINE)
    print(
        "characters: %d/%d characters (%d remaining)"
        % (len(LINE), MAX_LENGTH, MAX_LENGTH - len(LINE))
    )
    print("written to: %s" % path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
