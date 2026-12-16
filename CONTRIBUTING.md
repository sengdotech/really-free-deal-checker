# Contributing

The most valuable contributions are real-world offer texts the checker
gets wrong:

- **False positive** — flagged as conditional/not-free, but genuinely free.
- **Missed trap** — passed as truly free, but hides a condition.

Open an issue with:

1. The exact offer text (Chinese or English).
2. The verdict/score you got.
3. What the correct verdict should be, and why (link to the official terms
   if you have it).

Pattern additions go in `RULES` in `really_free_checker.py`, with a test in
`tests/test_checker.py`. Keep patterns bilingual where possible and watch
out for negations ("no card required" must stay clean).

Run tests before submitting:

```bash
python -m unittest discover -s tests -v
```
