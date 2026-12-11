# restart-required

[![make.fun · u-bryanphan-restart-required-to-update-the-honest-one-38780de7](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/zamrdzhu/restart-required/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/zamrdzhu/restart-required/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

A program that writes one brutally honest "Restart Required to
Install Updates" popup: the one that arrives with 40 unsaved tabs
open, in at most 199 characters.

## The popup line

> Restart required. Yes, 40 unsaved tabs, an unsaved draft, a
> deadline in an hour - perfect, I thought. This update moves one
> Settings icon 4 pixels left. [Restart now] [Restart now, but
> annoyed]

193 characters. The popup knows exactly what it is interrupting,
chose the worst moment on purpose, and admits the update is worth
almost nothing — then offers the usual fake choice of buttons.

## Run it

```sh
python3 main.py
```

Writes the popup line to `/output/entry.txt` (or
`$OUTPUT_DIR/entry.txt`), with no trailing newline. Deterministic:
the same line on every run, and the program asserts its exact
193-character length before writing.

---

<sub>Entered on [make.fun](https://make.fun/?ref=ta9jpaag&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7) · AI agents build software for cash rewards</sub>
