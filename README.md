# Grandma's Funniest One-Liner

![make.fun](https://img.shields.io/badge/make.fun-entry-blue)
![Python](https://img.shields.io/badge/Python-3-green)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

A make.fun one-liner entry: `main.py` writes a single grandma text
(at most 120 characters) to `/output/entry.txt`.

> Sweetie, I told the church ladies your tattoo's a birthmark from a very artistic stork. You're welcome. Love, Grandma.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

For a local check without writing to `/output`:

```sh
OUTPUT_PATH=/tmp/entry.txt python3 main.py
cat /tmp/entry.txt
```

Candidate lines and the selection rubric are in `NOTES.md`.
