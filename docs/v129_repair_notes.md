# v1.12.9 — Dependency Repair

Base: v1.12.8; source: 1error.log. Previous log: 66,224 lines; new log: 17,345 lines (73.81% reduction). Physical lines include warnings and repeat entries; no post-v1.12.9 log exists.

- 1635 retired vanilla focus identifiers registered in a non-default, zero-score hidden tree. Every focus is unavailable and has no reward. This is a compatibility layer for surviving vanilla scripts, not restoration of vanilla political trees.
- 639 retired vanilla idea identifiers defined as hidden, modifier-free entries. Existing idea and advisor tokens excluded; no new idea is assigned by the mod. External scripts can still technically grant a neutral marker.
- 48 unavailable retired decision/mission IDs and 2 hidden categories. Three additional incompatible national decision files are overridden. Generic and custom decisions remain.
- Preserved effective French public investment construction modifier (+8%), lowered seven invalid level-10 Alsace forts to level 2, removed the trailing newline from map/buildings.txt (all 66,858 records retained), removed two invalid German naming-group links in both OOB variants, converted 613 flags to 32-bit and resized 10 small flags to 10x7.

## Limitations
Compatibility identifiers address validation and repeated missing-reference checks without deleting vanilla characters, MIOs, technologies or scripted effects. They do not reconstruct the removed mechanics. Negative conditions against retired focuses may still be true, and external scripts may still try to load obsolete trees or invoke neutral markers. The two missing legacy tree IDs (italian_focus/soviet_focus) are deliberately not aliased to prevent accidental tree switching.
The full game files are absent: ENG.txt invalid slots, unattributed idea_desc messages, external China production MIO assignments, ship name files, external audio/entity/missing textures, DLC checksum and other mod descriptors cannot be reliably repaired here. Localisation collisions require text.log. No in-game testing, no guaranteed post-patch error count.

All generated script braces and unique new focus IDs verified. See v129_retired_ids.csv and v129_dependency_audit.json for exact coverage.
