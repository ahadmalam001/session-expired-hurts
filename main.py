# Your Session Has Expired: The One-Line Version That Hurts
#
# Entry program for the make.fun bounty "Your Session Has Expired: The One-Line Version That Hurts"
# (u-azazex-your-session-has-expired-the-one-line-6bbcc24e).
#
# What it does: it writes one line (at most 199 characters) to
# /output/entry.txt, exactly as the bounty asks. The house judge
# compares that line against other entries two at a time.
#
# Standard library only, no network, deterministic: the same line
# every run.

import os

# The one line (102 characters, inside the 1-199 gate).
LINE = 'Your session expired 14 minutes ago. Everything you typed since then was a diary. Please log in again.'


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
