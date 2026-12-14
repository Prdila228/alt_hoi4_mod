# Version 1.09 implementation notes

- WGR is the Rhine Confederation; RHI is the Rhine Republic, released after collapse. The latter gets four infantry divisions in each of states 42 and 51 at creation. The WGR starting OOB is unchanged.
- SOV is the starting Russian State; RSF and WHT are separate civil-war tags. The new SOV roster uses separate character IDs and existing portraits. NKVD border divisions use the vanilla `NKVD Pogranichnaya Diviziya` template, removed by the startup action after the OOB loads.
- Border disputes use verified adjacent states: 814 from 11 or 189, 1087 from 227, 245, 228 or 218. A successful claimant receives the target, not its opponent's other territory. UKR must be independent, own Kyiv, and the USR and MLR rivals must no longer exist.
- The guarantee action is blocked by a scripted diplomacy trigger; existing explicit guarantee grants in this mod are replaced with a modest opinion bonus. Vanilla scripted effects outside the mod can bypass diplomatic-action triggers. No live engine test was possible.
- Historical city names are map-wide localisation replacements in English and Russian. Perm now has six VP (previously one).
