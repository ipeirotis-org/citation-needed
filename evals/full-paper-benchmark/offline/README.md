# Offline source collection

This is the 10 December 2026 snapshot used in both conditions: 195 PLOS full texts and 529 Crossref records. Each article includes publisher XML, text, attribution and license information. Registry entries establish identity, not substantive support.

From this directory in a checkout of the benchmark, run:

```sh
cat corpus.part1 corpus.part2 corpus.part3 corpus.part4 corpus.part5 > paper-repository.bundle
shasum -a 256 -c SHA256SUMS.txt
git clone paper-repository.bundle paper-repository
git -C paper-repository rev-parse HEAD
python3 paper-repository/search.py open access
```

Expected commit: `5d9aa9259272b57d5cf47f78abc4f2487cadafe7`. The cloned catalog.tsv lists the sources and their origins.

Mount only the cloned collection at `/evidence/papers` read-only. Give both conditions [EVIDENCE.md](EVIDENCE.md) and [spur_sources.py](spur_sources.py). The [snapshot instruction](snapshot-rule.md) was added only to the benchmark copy of the skill.
