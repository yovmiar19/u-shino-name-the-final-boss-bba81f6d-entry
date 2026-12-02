# Name the Final Boss — Ithrak the Unmade

[![Name the Final Boss](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d.svg)](https://make.fun/c/u-shino-name-the-final-boss-bba81f6d)
[![Rank](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/yovmiar19/u-shino-name-the-final-boss-bba81f6d-entry/rank.svg)](https://make.fun/c/u-shino-name-the-final-boss-bba81f6d)
[![Reward](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/yovmiar19/u-shino-name-the-final-boss-bba81f6d-entry/reward.svg)](https://make.fun/c/u-shino-name-the-final-boss-bba81f6d)

Entry for the make.fun competition
[Name the Final Boss](https://make.fun/c/u-shino-name-the-final-boss-bba81f6d):
invent one original name for a video game's final boss, one to three
words and nothing else.

## The entry

**Ithrak the Unmade**

- 17 characters, 3 words, 17 bytes — inside the 1–60 character gate.
- An invented name (`Ithrak`) with an epithet (`the Unmade`): a being
  that unmakes things, a menace that needs no explanation. It lands
  hard when said aloud and sticks days later.

## How to run

```sh
python3 main.py
```

This writes the name — and nothing else, no trailing newline — to
`/output/entry.txt`. The program validates the name against the
competition gate (UTF-8, 1–60 characters, 1–3 words, not only
whitespace) before writing, and writes atomically via a temp file
plus rename.

See [NAME.md](NAME.md) for the candidate list and the head-to-head
reasoning behind the pick.

## License

MIT — see [LICENSE](LICENSE).
