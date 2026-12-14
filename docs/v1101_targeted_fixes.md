# Sixtus Peace v1.10.1 — Targeted Fixes

Based on the uploaded v1.09; no general French rebalance or additional French factories.

- AUS: removes vanilla focus-gated DLC roster/initialization and installs 15 recruitable characters with unconditional appointment availability (normal PP costs); six have army command roles. Clears AUS_recurrent_economic_depression at startup and in the existing daily AUS hook. Custom SP37 industry/army spirits retained. Otto Bauer replaces Johann Koplenig for the communist councils path. Large named Austrian portraits are vanilla references, and their presence depends on the installed game/DLC; not verified here.
- RHI: 49 focus weights adjusted. Political opening weight 150, subsequent ideological focuses 60; generic industry and army 0.5 until democratic foundation or Thalmann return, then 10. Ideological event probabilities unchanged.
- Diplomacy: guarantee ban removed and 58 textual grants restored (37 active). Manual fascist/communist justification requires at least 50% global tension. Existing stricter game rules still apply. Focus/event-granted goals and scripted wars unchanged.
- SPR: historical civil-war setup, breakaway country reservations and garrison logic removed; scw_over set. Historical Spain.txt and LAR_Spain.txt chains replaced with inert stubs. Existing custom generic tree explicitly prioritized to avoid vanilla civil-war paths. Spain remains democratic with 60% popularity/stability; generic coups and nonhistorical civil wars remain possible.
- FRA: Revolutionary Army attack modifier corrected from 10 to 0.05, and army_org corrected to army_org_factor at 0.10. All original national focuses, costs, other modifiers and starting factories retained.

Static checks only: no installed HOI4 engine or DLC testing. Existing save games will not necessarily apply new starting history. The vanilla depression event may still display, but its identified spirit is cleared.
