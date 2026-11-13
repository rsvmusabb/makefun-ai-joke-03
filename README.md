# make.fun ai-joke-03 entry

A Python 3.13 program (standard library only) that deterministically writes
exactly one joke about AI coding agents to `entry.txt`.

## Run locally

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Then read the joke in `out/entry.txt`. Running it twice writes byte-identical
output: no network, no randomness, no model calls.

## Files

- `main.py` — the entry program; the joke lives in the `JOKE` constant.
- `LICENSE` — MIT.
- `.makefun/owner.json` — wallet claim file for a wallet-only account.
