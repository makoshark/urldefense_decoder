#!/usr/bin/env python3

import sys

def main():
    # pass bytes that aren't valid UTF-8 through unchanged
    sys.stdin.reconfigure(errors='surrogateescape')
    sys.stdout.reconfigure(errors='surrogateescape')
    supress = False

    for line in sys.stdin:
        if line.startswith("!-------------------------------------------------------------------|"):
            supress = True
            continue
        elif line.startswith("|-------------------------------------------------------------------!"):
            line = "[WARNING: removed/supressed ProofPoint tag]\n"
            supress = False
        elif supress:
            continue

        # write out the line (changed or not)
        sys.stdout.write(line)

if __name__ == '__main__':
    main()
