# v1.11.4 — Party popularity fix

Based on v1.11.3. Iran and Denmark used references to popularity variables removed in the vanilla isolation pass. Restore their numeric values from v1.11.2. China formerly had a DLC-specific 91/2/7 split and a non-DLC 100% neutrality fallback; use the 91/2/7 split for both branches. Communist China retains 100% communism with explicit zeroes for other parties. No changes to ruling parties, elections, focus trees or other gameplay.

| Tag | Democratic | Fascist | Communist | Non-aligned |
|---|---:|---:|---:|---:|
| CHI | 0 | 2 | 7 | 91 |
| PER | 20 | 15 | 5 | 60 |
| DEN | 94 | 1 | 2 | 3 |
| PRC | 0 | 0 | 100 | 0 |

Static validation only. Start a new game; saved games retain their existing political state.
