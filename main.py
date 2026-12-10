#!/usr/bin/env python3
"""Write the one-line expired-session notice to /output/entry.txt.

The joke is timed to land on its final words: the session died at the
worst possible moment, mid-payment, and logging back in only reveals
whether the purchase went through twice or not at all. Every word sets
up that last either/or; nothing restates the notice or explains it.
"""

import os

LINE = (
    "Your session expired while your payment was processing. "
    "Log in again to find out whether you bought two, or none."
)


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        probe = os.path.join(out_dir, ".write-probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("")
        os.remove(probe)
    except OSError:
        # Local runs outside the grader sandbox may not own /output.
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
