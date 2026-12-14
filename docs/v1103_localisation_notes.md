# v1.10.3 localisation merge

Base: v1.10.2 French Industry Fix. No gameplay scripts or graphics changed.

- French source: FRA_l_english.yml and FRA_l_russian_fixed2.yml from the supplied France archive. Removed code fences and repeated language headers; collapsed duplicate keys.
- Selected the first, expanded and numbered six-part lore sequence; for other duplicate keys used the final occurrence. Mapped source event keys to current sp94_fra_* script keys without changing scripts.
- Preserved the existing nonempty FRA_ECO_END_CENTRALISM_desc instead of importing a single period.
- French party names from the source take precedence over older replacement names; kept their definitions in localisation/replace.
- RHI_GDR_flags archive contains no standalone localisation files. Existing RHI translations are retained, not replaced with script files.
- Both languages saved as UTF-8 with BOM, one header each.

Checks:
```json
[
  {
    "language": "english",
    "source_unique": 589,
    "source_duplicate_entries": 80,
    "new_source_keys": 22,
    "active_key_aliases": 22,
    "imported_or_mapped": 610,
    "rhi_focuses": 49,
    "missing_rhi_focus_loc": [],
    "missing_rhi_event_loc": []
  },
  {
    "language": "russian",
    "source_unique": 589,
    "source_duplicate_entries": 80,
    "new_source_keys": 22,
    "active_key_aliases": 22,
    "imported_or_mapped": 610,
    "rhi_focuses": 49,
    "missing_rhi_focus_loc": [],
    "missing_rhi_event_loc": []
  }
]
```
