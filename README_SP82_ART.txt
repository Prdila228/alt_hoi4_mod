Using the actual Soviet game artwork (no new images)
===================================================
The mod cannot embed graphics from your installed Hearts of Iron IV game because the game files were not provided. Its bundled graphics references use existing vanilla assets and the previously supplied icon library.

The local importer is needed to apply the complete Soviet-specific research/equipment set. Without it, the included Soviet truck and Comintern artillery references apply, and other icons fall back to the game's defaults.

macOS:
  Open the sixtus_v084 folder in Finder, then double-click IMPORT_VANILLA_SOVIET_ART.command.
  Alternatively, open Terminal and run:
    cd "$HOME/Documents/Paradox Interactive/Hearts of Iron IV/mod/sixtus_v084"
    python3 IMPORT_VANILLA_SOVIET_ART.py

If Steam is installed in a nonstandard folder, provide the full game path:
    python3 IMPORT_VANILLA_SOVIET_ART.py "/path/to/Hearts of Iron IV"

The script uses Python 3's standard library. It looks for the Steam game in common macOS, Linux and Windows locations, including libraryfolders.vdf. It reads local vanilla and integrated game assets, and enabled DLC when the launcher configuration is found. It only writes:
    interface/sp82_vanilla_equipment.gfx
    interface/sp82_advisor_art.gfx
No game files, history files, focus trees or scripts are edited by the importer. Missing asset paths are skipped. The script can be run again after an update.

Advisor portraits are matched by name; if no exact vanilla portrait is present, the existing role icon remains. No unrelated person's portrait is assigned by the importer. Existing large leader portraits are retained.

If the model SOV_infantry_entity is unavailable in your specific game version, report the corresponding entry in error.log. The explicit infantry model is a standard documented Soviet model name, but your local version has not been tested.
