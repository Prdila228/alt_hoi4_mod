# Sixtus Peace v1.10 — European Balance

## Austria-Hungary (AUS)
- Removed vanilla Götterdämmerung political and military initialization, including the default variable setup and focus-gated vanilla roster. Existing OOB, Karl, federation paths, starting borders, and custom SP37 national spirits are retained.
- Added 15 custom characters: 6 land commanders, 2 army chief choices, 2 air chief choices, 1 navy chief, 6 high-command choices (4 army, 1 air, 1 navy), 1 theorist and 3 political advisers. Every advisor is available without vanilla focus conditions; standard 150 PP cost remains. Several characters also have army command roles.
- Large portrait references reuse named vanilla Austrian sprites; small cabinet portraits use standard generic fallback graphics. The installed game's DLC sprite set is not included in this archive and could not be verified.
- The recurrent economic depression idea (AUS_recurrent_economic_depression) is removed on startup and daily if applied. Custom industry and army reform penalties remain removable via the existing custom tree. Vanilla depression events outside the archive may still display, but their identified spirit is cleared.
- Otto Bauer replaces Johann Koplenig as the communist councils leader; the existing focus character ID is retained.

## France (FRA)
- Preserved all 145 focus IDs, branches, political events, scripted peace and territorial effects. Non-opening focus costs increased by 40%, capped at 14 (98 days), without changing existing longer costs.
- Positive PP, experience, stability, war support, stockpile and manpower rewards halved; tech bonuses halved; most beneficial national spirit modifiers halved. Multiple free factories/buildings/slots reduced (minimum one remains when a building is awarded). The three extra research-slot rewards now grant a maximum of one additional slot in total, then one-use industry research bonuses.
- Fixed `army_attack_factor = 10` (+1000%) in FRA_revolutionary_army_spirit to `0.05` (+5%).
- Initial political opening timing retained to avoid disrupting the government-choice chain. All path flags and focus prerequisites are retained.

## Rhineland Republic (RHI)
- All 49 focus AI weights adjusted. Opening politics weight 150; ideological branch weight 60; economic and military focus weights are reduced by 95% until either democratic foundation or Thälmann's return is complete. Thereafter the economic and military branches return to ordinary weight. The democratic/communist choice is still 65/35.

## Diplomacy
- Removed the v1.09 blanket guarantee ban and restored all 37 active scripted guarantee grants (58 textual replacements including commented references) from v1.08 in their original scopes. Standard game-rule restrictions apply again.
- Added a hard 50% World Tension floor for ordinary diplomatic justification by fascist and communist countries, independent of temporary modifiers; vanilla allow_wargoals rule modes still apply. Focus/event-granted war goals and scripted wars are intentionally unchanged.

## Spain (SPR)
- Removed 1936 civil-war-specific setup: dynamic breakaway countries, garrisons, civil-war counters and starting civil-war spirits. The country begins united as a democratic republic, with 60% democratic support and 60% stability.
- Set `scw_over` at scenario start without setting `spanish_civil_war`, and override vanilla Spain.txt and LAR_Spain.txt historical event chains with inert entry-event stubs. The historical 1939 victory-history sections were also removed; the mod has no 1939 bookmark. This disables the historical Spanish Civil War setup, not every possible player-created civil war or coup from generic game mechanics.

## Validation and testing
- Static script brace balance, focus ID/prerequisite checks, character recruitment/localisation, guarantee restoration, and ZIP integrity checked. Live HOI4 1.20 engine, DLC-dependent portraits, on-action timing, and multiplayer are not available in this environment. A fresh 1936 game is required for the new histories and character roster.
