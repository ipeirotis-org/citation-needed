> **Offline benchmark:** Citation-needed was designed to search the live web. These results reflect what the skill could verify using a fixed offline collection and may differ from its performance online.

# Citation-needed: full benchmark results

Each column covers 60 reviews of the same papers and 296 planted errors. An error was **missed** if the reviewer did not flag it. A **wrong fix** includes flagging an error without giving a fix. Each planted error counts once per column. Time and tokens cover completed reviews and exclude grading.

[Methods and scoring](README.md) · [Claude per-paper results](claude-results.csv) · [Codex per-paper results](codex-results.csv) · [Individual decisions](graded-targets.csv)

### Claude Code benchmark

| Measure | Opus 5.5 with skill | Opus 5.5 without skill | Sonnet 5.5 with skill | Sonnet 5.5 without skill |
|---|---:|---:|---:|---:|
| **All errors correctly fixed (out of 296)** | **291 (98.3%)** | **290 (98.0%)** | **258 (87.2%)** | **260 (87.8%)** |
| All errors missed | 1 | 3 | 26 | 28 |
| All errors flagged with a wrong or missing fix | 4 | 3 | 12 | 8 |
| **Unsupported claims correctly fixed (out of 48)** | **48** | **47** | **45** | **44** |
| Unsupported claims missed | 0 | 1 | 3 | 3 |
| Unsupported claims flagged with a wrong or missing fix | 0 | 0 | 0 | 1 |
| **Partially supported claims correctly fixed (out of 48)** | **48** | **48** | **45** | **44** |
| Partially supported claims missed | 0 | 0 | 3 | 4 |
| Partially supported claims flagged with a wrong or missing fix | 0 | 0 | 0 | 0 |
| **Missing citations correctly fixed (out of 56)** | **55** | **56** | **48** | **54** |
| Missing citations missed | 1 | 0 | 8 | 2 |
| Missing citations flagged with a wrong or missing fix | 0 | 0 | 0 | 0 |
| **Novelty claims correctly fixed (out of 48)** | **48** | **48** | **41** | **43** |
| Novelty claims missed | 0 | 0 | 5 | 4 |
| Novelty claims flagged with a wrong or missing fix | 0 | 0 | 2 | 1 |
| **Bibliography errors correctly fixed (out of 48)** | **44** | **43** | **31** | **28** |
| Bibliography errors missed | 0 | 2 | 7 | 14 |
| Bibliography errors flagged with a wrong or missing fix | 4 | 3 | 10 | 6 |
| **Outdated or incomplete sources correctly fixed (out of 48)** | **48** | **48** | **48** | **47** |
| Outdated or incomplete sources missed | 0 | 0 | 0 | 1 |
| Outdated or incomplete sources flagged with a wrong or missing fix | 0 | 0 | 0 | 0 |
| Median reviewer time per paper | 246.10 s | 171.80 s | 86.50 s | 77.50 s |
| Input tokens, including cached input | 129,868,347 | 51,079,843 | 41,967,255 | 23,326,524 |
| Output tokens | 1,321,796 | 928,595 | 678,537 | 609,249 |
| **Total reviewer tokens** | **131,190,143** | **52,008,438** | **42,645,792** | **23,935,773** |

### Codex benchmark

| Measure | Terra 6.1 with skill | Terra 6.1 without skill | Luna 6 with skill | Luna 6 without skill |
|---|---:|---:|---:|---:|
| **All errors correctly fixed (out of 296)** | **282 (95.3%)** | **277 (93.6%)** | **149 (50.3%)** | **147 (49.7%)** |
| All errors missed | 14 | 17 | 122 | 118 |
| All errors flagged with a wrong or missing fix | 0 | 2 | 25 | 31 |
| **Unsupported claims correctly fixed (out of 48)** | **48** | **48** | **30** | **21** |
| Unsupported claims missed | 0 | 0 | 13 | 25 |
| Unsupported claims flagged with a wrong or missing fix | 0 | 0 | 5 | 2 |
| **Partially supported claims correctly fixed (out of 48)** | **48** | **48** | **29** | **23** |
| Partially supported claims missed | 0 | 0 | 16 | 19 |
| Partially supported claims flagged with a wrong or missing fix | 0 | 0 | 3 | 6 |
| **Missing citations correctly fixed (out of 56)** | **45** | **50** | **12** | **17** |
| Missing citations missed | 11 | 6 | 41 | 31 |
| Missing citations flagged with a wrong or missing fix | 0 | 0 | 3 | 8 |
| **Novelty claims correctly fixed (out of 48)** | **47** | **47** | **21** | **29** |
| Novelty claims missed | 1 | 1 | 23 | 15 |
| Novelty claims flagged with a wrong or missing fix | 0 | 0 | 4 | 4 |
| **Bibliography errors correctly fixed (out of 48)** | **46** | **36** | **14** | **13** |
| Bibliography errors missed | 2 | 10 | 27 | 26 |
| Bibliography errors flagged with a wrong or missing fix | 0 | 2 | 7 | 9 |
| **Outdated or incomplete sources correctly fixed (out of 48)** | **48** | **48** | **43** | **44** |
| Outdated or incomplete sources missed | 0 | 0 | 2 | 2 |
| Outdated or incomplete sources flagged with a wrong or missing fix | 0 | 0 | 3 | 2 |
| Median reviewer time per paper | 145.40 s | 95.73 s | 109.28 s | 83.90 s |
| Input tokens, including cached input | 49,295,698 | 21,922,831 | 43,241,529 | 13,082,054 |
| Output tokens | 395,894 | 254,973 | 387,710 | 240,414 |
| **Total reviewer tokens** | **49,691,592** | **22,177,804** | **43,629,239** | **13,322,468** |
