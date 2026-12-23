"""Ask the bot every question in tests/questions.md and print its replies.

Run from the project folder, with the venv active:
    python tests/run_questions.py

This calls brain.answer() directly, so it skips Twilio and WhatsApp.
Use it to re-test quickly after a change, then confirm on your phone.
"""

import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)  # brain.py opens data/school.md relative to the project folder
sys.path.insert(0, ROOT)

from brain import answer  # noqa: E402

ROW = re.compile(r"^\|\s*(\d+)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|")


def load_questions():
    with open("tests/questions.md", encoding="utf-8") as f:
        for line in f:
            match = ROW.match(line)
            if match:
                number, question, expected = match.groups()
                yield int(number), question, expected


def main():
    # Optional: pass question numbers to run only those, e.g.
    #   python tests/run_questions.py 1 2 7
    # Each question uses one request from the free-tier daily quota.
    only = {int(arg) for arg in sys.argv[1:]}
    for number, question, expected in load_questions():
        if only and number not in only:
            continue
        kind = "ANSWER" if number <= 15 else "SHOULD SAY NOT SURE"
        print(f"#{number} [{kind}] {question}")
        try:
            reply = answer(question)
        except Exception as error:  # keep going if one question fails
            reply = f"ERROR: {error}"
        print(f"  Bot:      {reply.strip()}")
        print(f"  Expected: {expected}")
        print()


if __name__ == "__main__":
    main()
