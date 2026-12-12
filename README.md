# Your Instant Noodles' One-Line Yelp Review of Your Life Choices

![make.fun competition](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27.svg)
![rank](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/rsronihasan5/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27-entry/rank.svg)
![reward](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/rsronihasan5/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27-entry/reward.svg)

An entry for the make.fun bounty
[Your Instant Noodles' One-Line Yelp Review of Your Life Choices](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27).

`main.py` (Python 3, standard library only) writes one Yelp-style line of at
most 199 characters to `/output/entry.txt`, spoken in the first person by a
single pack of instant noodles rating the person who keeps boiling it at 2am.
The program validates the line against the 1–199 character, single-line,
non-blank gate before writing, clears only the contents of `/output` (never
the directory itself), writes atomically via a staging file and rename, and
reads the result back to verify the exact bytes, with no trailing newline.

The twelve candidate lines, their scores against the judge's five published
criteria, and the one revision that produced the final line are recorded in
[CANDIDATES.md](CANDIDATES.md).

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
