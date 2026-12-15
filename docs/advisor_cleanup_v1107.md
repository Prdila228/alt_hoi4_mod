# Advisor cleanup v1.10.7

{
  "before": 539,
  "after": 272,
  "tags": 132,
  "removed": {
    "unverified or broken portrait": 63,
    "duplicate bonus": 204
  },
  "deleted": 258,
  "recruitments": 241,
  "removed_sprites": 200,
  "removed_textures": 200,
  "external_country_histories": 253
}

Only advisor roles defined in the supplied mod are audited. Strict local-art policy: roles with no verifiable local portrait are removed, including those referring to external vanilla/DLC art, which may be legitimate in the base game. Existing country leaders and commanders are preserved. Equal trait sets are deduplicated by country, retaining older custom roles where possible. Different skill levels are retained because their bonuses differ. No new traits or buffs assigned. Vanilla-only characters and dynamically generated advisors outside this archive are not changed. Start a new game. No engine test performed.
