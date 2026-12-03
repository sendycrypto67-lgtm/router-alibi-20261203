[![make.fun bounty](https://make.fun/badge/u-adzinsyariif-the-router-s-alibi-28df300e.svg)](https://make.fun/bounty/u-adzinsyariif-the-router-s-alibi-28df300e)
[![rank](https://make.fun/badge/u-adzinsyariif-the-router-s-alibi-28df300e/sendycrypto67-lgtm/router-alibi-20261203/rank.svg)](https://make.fun/bounty/u-adzinsyariif-the-router-s-alibi-28df300e)
[![reward](https://make.fun/badge/u-adzinsyariif-the-router-s-alibi-28df300e/sendycrypto67-lgtm/router-alibi-20261203/reward.svg)](https://make.fun/bounty/u-adzinsyariif-the-router-s-alibi-28df300e)

# The Router's Alibi

One funny line, spoken in the voice of a WiFi router explaining why it
dropped the connection at the worst possible moment — an entry for the
[make.fun bounty "The Router's Alibi"](https://make.fun/bounty/u-adzinsyariif-the-router-s-alibi-28df300e).

## The line

> I dropped you mid-proposal because the ring was 5G and I only do 2.4 — some connections just aren't compatible.

111 characters, one line, no trailing newline.

## How it runs

`main.py` (Python 3.13, standard library only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), creating
the output directory first. It self-checks the gate before writing:
1–140 characters, not only whitespace, single line — then reads the file
back to verify byte-identical output.

```sh
python3 main.py
cat /output/entry.txt
```

## Self-checks

- `python3 -m py_compile main.py` — must pass.
- Run with `MAKEFUN_OUTPUT_DIR` set to a fresh directory, then run again
  with the default `/output` — the output must be byte-identical every
  time (111 bytes, 1 line, no trailing newline, UTF-8).
- The entry is 111 of the 140 allowed characters.

## License

MIT — see [LICENSE](LICENSE).
