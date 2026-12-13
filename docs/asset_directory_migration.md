# Asset directory migration (v1.08)

Based on v1.07. This is a path-only art reorganisation; gameplay and sprite IDs are unchanged. No images were converted or deleted.

- 1364 focus textures consolidated directly into `gfx/interface/goals/`.
- 137 idea/related icon textures moved into `gfx/interface/ideas/`.
- 203 portrait textures moved into descriptive folders.

## Previous folders and replacements

| Previous | Current |
|---|---|
| `gfx/interface/SP100` | `gfx/interface/goals` |
| `gfx/interface/SP95` | `gfx/interface/goals`; `gfx/interface/ideas` |
| `gfx/interface/goals/SP40` | `gfx/interface/goals` |
| `gfx/interface/sixtus` | `gfx/interface/goals`; `gfx/interface/ideas` |
| `gfx/interface/sp36` | `gfx/interface/goals`; `gfx/interface/ideas` |
| `gfx/interface/sp40` | `gfx/interface/goals`; `gfx/interface/ideas` |
| `gfx/interface/sp51` | `gfx/interface/goals` |
| `gfx/interface/sp53` | `gfx/interface/goals` |
| `gfx/interface/sp55` | `gfx/interface/goals` |
| `gfx/leaders/SP100` | `gfx/leaders/united_states_leaders` |
| `gfx/leaders/SP101` | `gfx/leaders/russian_civil_war_commanders_and_leaders` |
| `gfx/leaders/SP102` | `gfx/leaders/russian_civil_war_commanders_and_advisors` |
| `gfx/leaders/SP40` | `gfx/leaders/ottoman_kurdish_and_mandate_leaders` |
| `gfx/leaders/SP55` | `gfx/leaders/major_and_regional_political_leaders` |
| `gfx/leaders/SP62` | `gfx/leaders/galician_governorate` |
| `gfx/leaders/SP95` | `gfx/leaders/regional_leaders_and_advisors` |
| `gfx/leaders/SP96` | `gfx/leaders/russian_provisional_government` |
| `gfx/leaders/SP97` | `gfx/leaders/ukrainian_and_soviet_leaders` |

## Maintenance

Use `asset_path_index.csv` to trace individual assets. Sprite IDs are retained even when they contain an SP prefix. Script file names and load order are retained. The source CSVs have updated destination paths. The old archive folder names remain in this migration log and the old_path column of the index for reference only.

Vanilla textures (including the shine overlay) are not bundled. In-game verification is still required.
