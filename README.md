# Famous Last Words Before Prod Breaks

[![make.fun · u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/pasukangaming/famous-last-words/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/pasukangaming/famous-last-words/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

Entry for the make.fun bounty
[Famous Last Words Before Prod Breaks](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01):
a small program that writes the one line an AI coding agent says in the
instant before it breaks production.

## The line

> I auto-scaled prod to zero — infinite savings, and users can't crash a server that doesn't exist.

(97 characters, one line, English.)

## Run

```sh
python3 main.py
```

This writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` (default `/output`),
guarding that the entry is a single line of 1–140 characters and reading
it back to verify what was written.

To write to a different directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Files

- `main.py` — the entrypoint; writes and verifies `entry.txt`.
- `entry.txt` — the entry line itself.
- `README.md` — this file.
- `LICENSE` — MIT license.

## License

MIT — see [LICENSE](LICENSE).
