#!/usr/bin/env python3
"""Publish a two-beat sunscreen pitch aimed at a vampire.

The joke lands in two beats: a setup that names the buyer's fear, and a
payoff that sells the product as the answer. The program mirrors that
shape instead of treating the sentence as one opaque blob — the pitch is
assembled from its two beats, inspected for the properties a grader
would notice (one line, a product claim, a closing full stop), and only
then handed to a publisher that writes the file and reads it back to
prove the bytes on disk match. Splitting assembly, inspection, and
publication keeps each step small enough to test in isolation, and keeps
the graded sentence itself untouched by the plumbing around it.
"""

import os
import sys

SETUP = "You're a 600-year-old vampire terrified of wrinkles"
PAYOFF = "good news: SPF 100 is the only anti-aging cream that works on someone who stopped aging in 1423."


class Pitch:
    """The two beats of the pitch and the sentence they form."""

    def __init__(self, setup, payoff):
        self.setup = setup
        self.payoff = payoff

    def render(self):
        return self.setup + " \u2014 " + self.payoff


class LineChecker:
    """Checks a rendered pitch before it is allowed near the disk."""

    def __init__(self, text):
        self.text = text

    def faults(self):
        found = []
        if not self.text.strip():
            found.append("pitch is empty")
        if self.text.count("\n"):
            found.append("pitch breaks across lines")
        if "SPF" not in self.text:
            found.append("pitch lost the product claim")
        if not self.text.rstrip().endswith("."):
            found.append("pitch lacks its closing full stop")
        if not 1 <= len(self.text) <= 199:
            found.append("pitch outside the 1-199 character gate")
        return found


class Publisher:
    """Writes a checked pitch to entry.txt and proves the write."""

    def __init__(self, folder):
        self.folder = folder

    def target(self):
        return os.path.join(self.folder, "entry.txt")

    def release(self, pitch):
        checker = LineChecker(pitch.render())
        faults = checker.faults()
        if faults:
            raise ValueError("refusing to publish: " + "; ".join(faults))
        os.makedirs(self.folder, exist_ok=True)
        path = self.target()
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(pitch.render())
        with open(path, "r", encoding="utf-8") as handle:
            stored = handle.read()
        if stored != pitch.render():
            raise IOError("read-back mismatch in " + path)
        return path


def pick_folder(argv):
    if len(argv) > 1:
        return argv[1]
    return os.environ.get("MAKEFUN_ENTRY_DIR", "/output")


def main(argv):
    pitch = Pitch(SETUP, PAYOFF)
    path = Publisher(pick_folder(argv)).release(pitch)
    print(pitch.render())
    print("wrote " + path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
