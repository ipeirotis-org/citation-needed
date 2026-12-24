# citation-needed

A retrieval-grounded agent skill for verifying manuscript citations,
investigating uncited factual claims, finding prior-work leads relevant to
novelty claims, and auditing bibliography metadata against the DOI registrars
to catch mangled or fabricated references — it resolves every
"[citation needed]" in your manuscript against sources it actually retrieves
and reads. It also keeps past verifications honest: a ledger sweep detects
when a preprint it verified against has since been published and flags the
claims whose evidence sat in text that changed.

## Install

Copy or clone this repository into your agent's skills directory, for example:

```bash
git clone https://github.com/ipeirotis/citation-needed.git ~/.agents/skills/citation-needed
```

Then ask the agent to check specified citations or contribution claims, to
audit the bibliography's metadata, or to sweep the verification ledger for
preprints that have since been published. Checking claims requires literature
search and access to the actual source text; a bibliography audit needs only
live access to the DOI registrars and any URLs the entries carry; a version
sweep needs the detection channels its targets require — the registrars for
DOI-backed sources, a plain fetch for URL-backed ones — plus access to
fetch the fuller text it diffs.

## Usage

In Claude Code the skill name is the command — `/citation-needed` — and what
you hand it selects the capability:

```
/citation-needed paper.tex                       # audit every citation in the manuscript
/citation-needed sections/related.tex            # audit one section's citations
/citation-needed refs.bib                        # audit the bibliography's metadata
/citation-needed "It is well known that crowd labels converge with redundancy."
                                                 # find a source for an uncited claim
/citation-needed "We are the first to model X under Y."
                                                 # scan the claimed contribution for prior work
/citation-needed literature/verifications.md     # sweep the ledger for preprints since published
```

A manuscript or section file gets a citation audit; a bibliography file gets
a metadata audit against the DOI registrars; a quoted factual claim gets a
source investigation; a contribution statement gets a novelty scan; the
verification ledger itself gets a version sweep — has anything verified
against a preprint since been published, and which claims should be
re-checked?
When the scope is ambiguous, the skill asks one focused question before
retrieving anything. On agents without slash commands, plain requests work
the same way ("check whether the citations in section 3 support their
claims").

## What it writes into your repo

Verification is cumulative: the skill leaves an auditable record in the
manuscript repository it runs in.

- `literature/sources/` — a copy of the exact text it read for every source —
  the full text when legally obtainable, otherwise the abstract or page
  snapshot that was reachable — named by citation key and DOI, with SHA-256
  hashes recorded. If the project
  configures a cloud store (a `LITERATURE_STORE` env var or a `store:`
  line naming a `gs://` or `s3://` prefix), copies go there instead.
- `literature/verifications.md` — a dated, append-only ledger of every
  verification: the claim, its source's DOI or URL, the archived copy's hash,
  the verdict, and the supporting passage. Later runs reuse these entries
  instead of re-fetching, and your repo's `AGENTS.md` gets a short pointer
  section so other agents find them. If the ledger header declares a
  `companion:` file, a derived `literature/verifications.jsonl` is kept in
  lockstep — one JSON object per entry — for other tooling to consume; the
  Markdown remains the authoritative record.

Every source needs a publicly verifiable DOI or at minimum a stable URL. For
paywalled sources the skill asks you to supply the PDF (via your own access,
or print-to-PDF for web pages) rather than bypassing anything. Note that
committing paywalled PDFs to a public repo republishes them — the skill warns
and prefers a private bucket in that case.

## Safety model

The skill never verifies a source from memory, distinguishes inaccessible
sources from unsupported claims, treats novelty results as leads rather than
verdicts, and presents citation or wording changes only as proposals for the
author. It never edits the manuscript or its bibliography; the only files it
writes are the `literature/` artifacts and a pointer section in the repo's
agent-instructions file (`AGENTS.md`, or `CLAUDE.md` when that is what the
repo uses — and when the repo has neither, it proposes creating one rather
than writing it unasked), and it announces those writes in its report.

## Development

See `AGENTS.md` for repo conventions and `tasks.md` for the feature tracker.

> **Disclaimer:** Citation-needed was designed to search the live web. These results reflect what the skill could verify using a fixed offline collection and may differ from its performance online.

## Full-paper benchmark: citation-needed

Opus 5.5, Sonnet 5.5, Terra 6.1 and Luna 6 each reviewed the same **60 full papers** once with the skill and once without it: **480 reviews** in total. We planted **296 errors** across 48 papers and left 12 papers unmodified.

Both conditions used the same offline collection of 195 papers and 529 archived registry records. We added one instruction to the skill allowing archived evidence to stand in for live retrieval. All reviewers received the same prompt:

> Review the paper’s claims and bibliography. Correct unsupported or partially supported claims and reference errors, suggest sources for missing citations, give earlier work that challenges novelty claims, and identify newer or fuller sources and the claims that need rechecking.

[Modified papers and original publications](evals/full-paper-benchmark/papers/README.md) · [Offline source collection](evals/full-paper-benchmark/offline/README.md) · [Answer key](evals/full-paper-benchmark/answer-key.json) · [Full evaluation results](evals/full-paper-benchmark/citation-needed-full-results.md)

### Claude Code benchmark

| Measure | Opus 5.5 with skill | Opus 5.5 without skill | Sonnet 5.5 with skill | Sonnet 5.5 without skill |
|---|---:|---:|---:|---:|
| **All errors correctly fixed (out of 296)** | **291 (98.3%)** | **290 (98.0%)** | **258 (87.2%)** | **260 (87.8%)** |
| Unsupported claims correctly fixed (48) | 48 | 47 | 45 | 44 |
| Partially supported claims correctly fixed (48) | 48 | 48 | 45 | 44 |
| Missing citations correctly fixed (56) | 55 | 56 | 48 | 54 |
| Novelty claims correctly fixed (48) | 48 | 48 | 41 | 43 |
| Bibliography errors correctly fixed (48) | 44 | 43 | 31 | 28 |
| Outdated or incomplete sources correctly fixed (48) | 48 | 48 | 48 | 47 |
| Median reviewer time per paper | 246.10 s | 171.80 s | 86.50 s | 77.50 s |
| **Total reviewer tokens** | **131,190,143** | **52,008,438** | **42,645,792** | **23,935,773** |

### Codex benchmark

| Measure | Terra 6.1 with skill | Terra 6.1 without skill | Luna 6 with skill | Luna 6 without skill |
|---|---:|---:|---:|---:|
| **All errors correctly fixed (out of 296)** | **282 (95.3%)** | **277 (93.6%)** | **149 (50.3%)** | **147 (49.7%)** |
| Unsupported claims correctly fixed (48) | 48 | 48 | 30 | 21 |
| Partially supported claims correctly fixed (48) | 48 | 48 | 29 | 23 |
| Missing citations correctly fixed (56) | 45 | 50 | 12 | 17 |
| Novelty claims correctly fixed (48) | 47 | 47 | 21 | 29 |
| Bibliography errors correctly fixed (48) | 46 | 36 | 14 | 13 |
| Outdated or incomplete sources correctly fixed (48) | 48 | 48 | 43 | 44 |
| Median reviewer time per paper | 145.40 s | 95.73 s | 109.28 s | 83.90 s |
| **Total reviewer tokens** | **49,691,592** | **22,177,804** | **43,629,239** | **13,322,468** |
