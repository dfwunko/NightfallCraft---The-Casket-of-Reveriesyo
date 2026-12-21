# NightfallCraft → Horizon: verified-scope port report

## Verdict

**Five buildable Horizon content-only `.hmod` compatibility slices are present. They are intentionally not represented as full ports of the Java mods.** Each slice registers three real resource IDs observed in the corresponding jar and gives each block a named vanilla Minecraft 26.3 template. The resulting blocks inherit that template's vanilla behavior, have simple generated cube models, English display names, self-drop loot, and a dedicated creative tab.

This is the safe ceiling I could produce in this checkout: the five JARs contain 4,687 Java class files in total plus extensive 1.20.1 data, while Horizon targets 26.3. No Rust toolchain, Horizon CLI, Nightly game, or Java/NeoForge oracle is installed here. No source classes were translated or run. The 15 block declarations are usable proof slices, not faithful replicas of BYG biomes/trees, Quark features, Aether dimensions/mobs, Cataclysm bosses/equipment, or Iron's Spells systems.

| Source | Selected resource IDs | Declared vanilla 26.3 templates | Preserved behavior |
|---|---|---|---|
| Oh The Biomes We've Gone (`biomeswevegone`) | `aspen_planks`, `aspen_log`, `aspen_leaves` | `minecraft:oak_planks`, `minecraft:oak_log`, `minecraft:oak_leaves` | Corresponding vanilla wood/leaves block behavior only |
| Quark (`quark`) | `blue_corundum`, `polished_shale`, `raw_iron_bricks` | `minecraft:amethyst_block`, `minecraft:stone`, `minecraft:iron_block` | Corresponding vanilla block behavior only |
| The Aether (`aether`) | `ambrosium_block`, `angelic_stone`, `aether_grass_block` | `minecraft:amethyst_block`, `minecraft:stone_bricks`, `minecraft:grass_block` | Corresponding vanilla block behavior only |
| L_Ender's Cataclysm (`cataclysm`) | `ancient_metal_block`, `azure_seastone_bricks`, `polished_end_stone` | `minecraft:iron_block`, `minecraft:stone_bricks`, `minecraft:end_stone_bricks` | Corresponding vanilla block behavior only |
| Iron's Spells 'n Spellbooks (`irons_spellbooks`) | `arcane_debris`, `grimy_tiles`, `nether_brick_pillar` | `minecraft:ancient_debris`, `minecraft:stone_bricks`, `minecraft:nether_bricks` | Corresponding vanilla block behavior only |

The shortlist favors distinct, content-dense domains with source block IDs present in the jars; it is not a claim that these are the only candidates or the most complete conversions. The resource IDs were checked against actual blockstate paths in the local source jars. Template IDs are explicit, vanilla 26.3 IDs. No original Java class, texture, sound, model, recipe, loot table, structure NBT, or worldgen file is copied. Source-version labels and unresolved version metadata are recorded in `horizon-ports/build-manifest.json` and `horizon-ports/triage.csv`.

## Delivered files

```text
PORT_REPORT.md
horizon-ports/
├── README.md
├── TRIAGE_SUMMARY.md
├── triage.csv                 # all 195 jars, one decision row per jar
├── source_inventory.json      # persistent source census used for triage/rebuilds
├── build-manifest.json        # Nightly commit, file hashes, source IDs
├── LICENSE.txt                # MIT for the authored bridge files only
├── dist/
│   ├── biomeswevegone.hmod
│   ├── quark.hmod
│   ├── aether.hmod
│   ├── cataclysm.hmod
│   └── irons_spellbooks.hmod
└── src/<mod-id>/               # canonical, editable source project for each hmod
    ├── horizon-mod.toml
    ├── README.md
    ├── assets/<mod-id>/{blockstates,items,models/block,lang}/...
    └── data/<mod-id>/{horizon/block,horizon/creative_tab,loot_table/blocks}/...
```

Each archive contains only `horizon-mod.toml`, its `assets/` and its `data/` entries. Source project READMEs and the build helper are not packaged. Rebuild every archive from the source folders with `python3 tools/build_horizon_slices.py`; the helper checks that each selected ID exists in its source JAR, validates JSON and TOML parsing, checks the ZIP, and records SHA-256s.

## Horizon target and verification

- Target: **Horizon Nightly `nightly-2026-12-20`**, release commit `c666da0ce8ba97d5542e9d321d40f9df10455e29`.
- The checked-out upstream docs/API source was commit `7bb1dbb16cee81d9f44b45553ab378e258aa8e16` (2026-12-20). Content manifests use the exact documented `api = "0.2"`, `capabilities = ["registries"]`, `side = "both"`; content paths, block declarations, item definitions, loot tables, and creative tabs follow that checkout's `cargo-horizon-mod` template and API 0.2 docs. Content-only manifests do not expose a Nightly commit pin; this target is documented, not enforced by a native/wasm pin.
- Local verification performed: source blockstate IDs exist in each JAR; all JSON parses; all manifests parse as TOML; each ZIP is readable, has a single root manifest, and has safe relative paths. Output hashes are in `horizon-ports/build-manifest.json`.
- **Not locally verified:** official `cargo horizon-mod check`, registry-side validation, loading in the Nightly game, rendering, recipe/loot interaction, and multiplayer. There is no Rust/cargo/rustc or Horizon executable in the sandbox. Do not treat static packaging checks as a successful Horizon runtime test.

## Build, check, install, test

Install Rust 1.95+ and Horizon's official CLI on a machine that has network access:

```sh
cargo install --locked --git https://github.com/horizon-rust/horizon cargo-horizon-mod
```

Build and run the official package checks for each source project:

```sh
cd horizon-ports/src/biomeswevegone
cargo horizon-mod build
cargo horizon-mod check target/horizon-mod/biomeswevegone.hmod

cd ../quark
cargo horizon-mod build
cargo horizon-mod check target/horizon-mod/quark.hmod
# Repeat for aether, cataclysm, and irons_spellbooks.
```

The prebuilt files are also in `horizon-ports/dist/`; copy a `.hmod` into the Horizon instance's `horizon-mods/` folder and add the corresponding line to `horizon-mods.txt`:

```text
mod.biomeswevegone:true
mod.quark:true
mod.aether:true
mod.cataclysm:true
mod.irons_spellbooks:true
```

Restart the instance (content is read at startup). Each slice's three blocks are in its named creative tab and can also be inspected with `/give @s <mod-id>:<block-id>`. Verify the expected vanilla-template appearance, placement/mining behavior, drop, and persistence in a disposable new world. Rebuild after edits, replace the installed archive, then restart. All `side = "both"` mods must be installed with matching versions on both sides of a multiplayer session.

## Pack-wide triage

`horizon-ports/triage.csv` inventories **all 195 jars**, with metadata where the source manifest exposes it, resource/class counts, recipes/loot/worldgen counts, and a disposition. `horizon-ports/TRIAGE_SUMMARY.md` summarizes the five selected candidates and the rest of the pack.

The remaining 190 jars are not converted. Broad categories in the table are:

- **Code + content:** the resource/data layer could be considered for carry-over, but Java behavior, loader APIs, and 1.20.1→26.3 data changes require separate porting and testing. The inventory shows many examples with high class counts alongside large assets/data.
- **Data/resource candidate:** still needs exact 26.3 schema carry-over, validation, and an asset redistribution-rights review; no raw 1.20.1 files are claimed to load correctly.
- **Code/runtime/config/utility:** client UI, optimization, libraries, compatibility glue, and game hooks do not become Horizon behavior by copying jar contents. They need verified Horizon hook implementations or remain unsupported.
- **No useful content slice:** metadata-only or small utility jars with no safe independent content behavior to carry.

Data and asset counts in the triage CSV are literal `data/` and `assets/` file entries in each jar; class counts are `.class` entries. These counts are census signals, not a claim that all entries are portable. The full table preserves per-jar detail for future work.

## Gaps / next work

1. **No original code behavior.** The five source jars contain 4,687 Java class files collectively; none was translated line-for-line or included as executable code. Content-only templates do not reproduce custom mechanics.
2. **No original art.** The source jars have extensive art, but their licenses were not established from the included metadata. These slices use references to vanilla textures and carry no source textures/models/sounds.
3. **No source recipes.** Recipes from 1.20.1 need schema conversion and exact checks for 26.3 serializer types, item IDs, ingredients, and conditions. The current slices intentionally do not invent recipes; creative tabs make the blocks obtainable.
4. **No world generation.** BYG/Aether biome and terrain generation, Quark generation, and structures/dimensions from the other candidates are absent. A correct port needs the current format, supported feature types, terrain behavior and seeded-world validation.
5. **No native/wasm implementation.** Code behavior would need a verified Horizon API hook and an API implementation; no hook was added without a source-to-hook mapping. A proper build/run check remains outstanding because the toolchain is unavailable here.
6. **Resource identity collision.** These slices own the original mod namespaces, so do not install an original Java version under the same ID/resource namespace in a future mixed environment.
7. **Source-version caveat.** Some source jars use `${file.jarVersion}` in metadata; their filenames are not asserted as verified internal versions. The bridge packages themselves are version `0.1.0`.

## License and attribution

`horizon-ports/LICENSE.txt` offers MIT terms **only for the newly authored bridge declarations, generated vanilla-backed resource files, and build helper**. The original mod jars remain the user's local inputs; they are neither embedded nor redistributed. Their names and selected resource IDs are attributed in each source project's manifest credits and in this report. The inventory includes `All Rights Reserved` for ATi Structures and Spiral Tower Village, `CC BY-NC-SA 4.0` for Towns and Towers, and `MIT` for Mr. Trek, among other declared metadata; many jars have no license field or a placeholder. No permission for any original asset or code is inferred from a missing license field. Review the original authors' terms before using or redistributing any future carry-over.

## API/source references inspected

- Horizon upstream `docs/modding/src/reference/manifest.md` — `.hmod` structure, content API, allowed paths and manifest fields.
- `docs/modding/src/how-to/content-mods.md` — API 0.2 content blocks/items, templates, creative tabs, namespace ownership, loot, resources and limits.
- `crates/cargo-horizon-mod/template/content/*` — canonical content starter resources used for the JSON shapes.
- `docs/modding/src/crafting-recipe-kinds.md` — serializer IDs and recipe loading expectations; used to avoid claiming unsupported recipe carry-over.
- `docs/modpacks.md` / `crates/horizon-port-pack/src/carry.rs` — upstream's 1.20+ carry pipeline and documented transformations; used to scope why raw jar contents were not copied.
