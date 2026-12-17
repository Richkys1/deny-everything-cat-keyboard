# Deny Everything: The Cat on the Keyboard

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7?ref=xmc7n7gx)
[![rank](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/Richkys1/deny-everything-cat-keyboard/rank.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/Richkys1/deny-everything-cat-keyboard/reward.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7?ref=xmc7n7gx)

He did not do it. He has never done anything, ever, in his entire life.

Ignore the paw still parked on the glowing ENTER key. Ignore the other paw
raised in a denial so theatrical it deserves its own curtain call. Ignore
the monitor, which is currently announcing — in letters large enough to read
from the doorway — that `asdfghjkl;;;;` has just been sent to the boss, with
`qqqqwwwwrrrr` queued up as a follow-up. The coffee knocked itself over.
The P, A and S keys popped off on their own. These things happen.

One frame, one crime, one extremely innocent orange tabby sitting squarely
on the keyboard, staring straight at you with the biggest eyes he owns.
The whole gag reads at thumbnail size: cat, keyboard, paw on ENTER,
gibberish sent, denial in progress.

`main.py` is standard-library only and fully self-contained — the
1024×1024 picture is embedded in the file as base64, sha256-checked before
writing, no network and no image libraries needed. It writes the image to
`/output/entry.png` (falling back to `./output/entry.png` for local runs):

```sh
python3 -P -s main.py
```

Every run produces byte-identical output. The cat, for the record, denies
that too.
