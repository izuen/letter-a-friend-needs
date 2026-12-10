#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake.

A single short, warm letter to a friend after their first crypto mistake:
it names how the mistake feels, passes on one honest lesson, and leaves
the friend steadier and more willing to keep going. Output is capped at
700 characters by the competition gate.
"""

import os

LETTER = """Dear friend,

I know that sick feeling in your stomach right now — the money is gone, and you keep replaying the click, wishing you could take it back. I've felt it too, and it doesn't make you foolish. It makes you new to this, not careless.

Here is the one lesson I wish someone had told me sooner: never put in more than you can afford to lose, and never let excitement decide faster than you can think. Slow down, check twice, and let the fear of missing out pass.

You haven't lost your judgement, only some money and a little pride. Learn this, keep going, and next time you will be steadier. I'm proud of you for trying, and I'm here.

— Your friend"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)

if __name__ == "__main__":
    main()
