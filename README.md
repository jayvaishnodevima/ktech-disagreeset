# DisagreeSet

Choose a compact regression set from reviewed AI output disagreements. An open source K Tech Corporation project.

## Quick start

Python 3.10+ is required. No API key, model download, or external service is needed.

```bash
git clone https://github.com/jayvaishnodevima/ktech-disagreeset.git
cd ktech-disagreeset
python -m pip install -e .
python -m disagreeset examples/reviews.jsonl --budget 2
```

Each JSONL row has `id`, `prompt`, candidate outputs `a` and `b`, human `choice` (`a`, `b`, `neither`, or `tie`), and optional `category`. Exact repeated pairs and identical outputs are skipped.

## Scope

Categories and human choices are supplied by reviewers. Selection balances categories and prompt word diversity; it is not an unbiased estimate of model quality.

Inputs stay on your machine. The commands print JSON that can be used by scripts or CI.

## Tests

```bash
python -m unittest discover -s tests -v
```

## License

MIT. See [LICENSE](LICENSE).
