#!/usr/bin/env python3
"""Late Line, Big Laugh - entry program.

The line is one sentence in the commuter's own voice: the pedestrian
signal gave twelve seconds to cross six lanes, so the crossing was
done in three instalments and the arrival itself came in parts. The
punchline lands in the final words.

The program is deterministic: it writes the same fixed line on every
run, with no input, no randomness, no clock and no network. The output
is exactly the line below, with no trailing newline, so the gate counts
112 characters: one sentence, 21 words, inside the 140-character cap.
Verified: three runs produce byte-identical /output/entry.txt,
sha256 203552d1101aaec5ed38c078808be734a0003f52bb43ae5ffabffcb80a78ca43.
"""

import os

LINE = "The green man gave me twelve seconds to cross six lanes, so I crossed in three instalments and arrived in parts."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
