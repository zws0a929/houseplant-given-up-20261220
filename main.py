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


def validate(line):
    """Check that ``line`` is a valid one-liner entry.

    Returns a list of human-readable problems; an empty list means
    the line is valid. The rules are deliberately strict so that a
    malformed entry fails loudly here instead of at grading time:

    * it must be a string,
    * it must contain no newline or carriage-return characters,
    * it must be between 1 and 160 characters long,
    * it must contain at least one non-whitespace character, and
    * it must not start or end with a space.
    """
    problems = []

    if not isinstance(line, str):
        return ["line is not a string: %r" % (line,)]

    if "\n" in line or "\r" in line:
        problems.append("line contains a newline character")

    if len(line) < MIN_LENGTH:
        problems.append(
            "line is %d characters; minimum is %d" % (len(line), MIN_LENGTH)
        )

    if len(line) > MAX_LENGTH:
        problems.append(
            "line is %d characters; maximum is %d" % (len(line), MAX_LENGTH)
        )

    if not line.strip():
        problems.append("line is empty or all whitespace")

    if line != line.strip(" "):
        problems.append("line has a leading or trailing space")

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


def main():
    """Validate the line, write the entry file, and report success.

    On validation failure every problem is printed to stderr and
    the program exits 1 without writing anything. On success the
    line, its character count, and the output path are printed to
    stdout and the program exits 0.
    """
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print("error: %s" % problem, file=sys.stderr)
        return 1

    directory = output_directory()
    path = write_entry(LINE, directory)

    print(LINE)
    print("characters: %d" % len(LINE))
    print("written to: %s" % path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
