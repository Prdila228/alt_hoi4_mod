# v1.12.7 — Original Law Definitions

Source: user-provided `ideas 2.zip`, `ideas/_economic.txt` and `ideas/_manpower.txt`.

- Restores the source modifiers, law categories, default flags, costs and conscription levels for the 18 standard laws. Isolation laws retain their source nonselectable status and generic removal conditions.
- Generic availability and AI conditions from v1.12.6 are retained for other laws. Country-specific vanilla conditions, special laws and on-add effects are excluded.
- No economy or trade levels are fabricated: the source definitions do not have these fields.
- Removed `_economy.txt` to avoid redundant definitions; `replace_path=common/ideas` remains in both descriptors.
- Kept the startup fallback, removed the weekly law repair. No other gameplay content imported from the archive.
- In-game testing not performed.
