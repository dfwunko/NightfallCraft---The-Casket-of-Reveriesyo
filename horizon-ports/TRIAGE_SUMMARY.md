# Pack triage summary

Inventory: 195 jars, 784,824,981 bytes. This list records the technical/ethical disposition of every jar; the complete per-jar table is [`triage.csv`](triage.csv).

## Converted shortlist

| Source jar | ID / version | Observed data | Outcome |
|---|---|---:|---|
| `Oh-The-Biomes-Weve-Gone-Forge-1.7.5.jar` | `biomeswevegone` / `1.7.5` | 777 recipes, 955 loot tables | 3 registry block IDs only, using vanilla 26.3 templates; no original assets, recipes, worldgen or code |
| `Quark-4.0-462.jar` | `quark` / `4.0-462 filename; jar metadata version unresolved (${file.jarVersion})` | 1,669 recipes, 841 loot tables | 3 registry block IDs only, using vanilla 26.3 templates; no original assets, recipes, worldgen or code |
| `aether-1.20.1-1.5.2-neoforge.jar` | `aether` / `1.5.2 filename; jar metadata version unresolved (${file.jarVersion})` | 372 recipes, 203 loot tables | 3 registry block IDs only, using vanilla 26.3 templates; no original assets, recipes, worldgen or code |
| `L_Enders_Cataclysm-3.27-curios-fix.jar` | `cataclysm` / `3.27` | 195 recipes, 173 loot tables | 3 registry block IDs only, using vanilla 26.3 templates; no original assets, recipes, worldgen or code |
| `irons_spellbooks-1.20.1-3.15.4.jar` | `irons_spellbooks` / `1.20.1-3.15.4` | 265 recipes, 134 loot tables | 3 registry block IDs only, using vanilla 26.3 templates; no original assets, recipes, worldgen or code |

## Pack-wide disposition

- The other 190 jars are inventoried in `triage.csv`; none is claimed converted.
- Code-bearing content mods are blocked on the lack of original Java behavior ports and the large Minecraft 1.20.1-to-26.3 schema/API gap.
- Resource/data-only candidates remain unconverted until their formats and redistribution rights are checked. `triage.csv` separates those from code-bearing mods.
- Compatibility libraries, optimizers, client UI mods and Forge/NeoForge runtime utilities have no direct content-only equivalent and are not translated.
- Data and asset counts in `triage.csv` are literal `data/` and `assets/` file entries in each jar; class counts are `.class` entries. These counts indicate volume, not portability. Jar manifests and resource namespaces can use different IDs.
