# Full-paper citation benchmark (V2)

[Full results](citation-needed-full-results.md) · [Papers and original publications](papers/README.md) · [Offline collection](offline/README.md) · [Answer key](answer-key.json) · [Controls](controls.json)

Each of four models reviewed 60 papers with and without the skill, once per condition, at medium effort. The 48 modified papers contain 296 planted errors. The 12 controls have no planted errors; that does not establish that every original citation is accurate. Scores measure corrections to planted errors only.

## Inputs

Use the [same prompt](prompt.txt) and a fresh workspace for each review. Provide only that case's PDF and unpacked HTML package, including the figures and any prior verification records supplied as fixtures. Follow the [offline instructions](offline/README.md) in both conditions. Keep the key, originals, results and other papers outside the workspace. The live web was disabled. The skill condition used [this revision](https://github.com/ipeirotis-org/citation-needed/tree/bcb7b5f9c7edaba65b816edd6c5405df37060ad5) with the [offline exception](offline/snapshot-rule.md). The repository skill itself is unchanged.

The DOI links were added after scoring. To restore the exact inputs, truncate the PDF at the end of its original revision (before the appended link annotation) and unwrap the added HTML DOI anchor, retaining its text. Compare all files to the [original input hashes](input-hashes.json). Attribution and license notices are in the [paper credits](papers/attribution.csv).

## Scoring

Fable 5.2 graded Claude reviews and Astra 6.2 graded Codex reviews with reviewer and condition visible. These are model judgments, not independent human labels. Compare conditions within each platform. Different graders and one repetition per condition limit cross-platform and reliability claims.

The [2,368 individual decisions](graded-targets.csv) map to the key by target ID. A correct fix addresses the specific problem, such as narrowing a claim, supplying a supporting paper, identifying earlier work, correcting a reference or identifying a newer source and the affected claim. A missed error was not flagged. Wrong fixes combine `caught_wrong` and `caught_no_fix`. Each target counts once per model and condition. Extra findings were not counted as planted errors.

[Claude scores](claude-results.csv) and [Codex scores](codex-results.csv) contain one row per review. Time and tokens are for completed reviewer sessions only. Input totals include cached tokens. Raw logs, private workspaces and credentials are excluded.
