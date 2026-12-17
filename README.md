# The Umbrella's Excuse

A tiny deterministic Python program that writes one funny line, in an
umbrella's own voice, explaining why it vanished in the rain.

Run it with:

```sh
python3 main.py
```

It writes the line to `entry.txt` inside `MAKEFUN_OUTPUT_DIR`
(default `/output`), then reads the file back to verify it.
