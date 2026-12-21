#!/usr/bin/env python3
"""Build the hand-authored Horizon API 0.2 compatibility slices in horizon-ports/.

The slices contain only original declaration/data files. No Java classes, model art,
textures, sounds, structure NBT, or source jar resources are copied.
"""
from __future__ import annotations

import csv
import hashlib
import json
import shutil
import tomllib
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "horizon-ports"
INVENTORY = OUT / "source_inventory.json"

PORTS = [
    {
        "id": "biomeswevegone", "name": "Oh The Biomes We've Gone — Nightfall Horizon Slice",
        "source_label": "1.7.5", "jar": "Oh-The-Biomes-Weve-Gone-Forge-1.7.5.jar",
        "blocks": [
            ("aspen_planks", "minecraft:oak_planks", "minecraft:block/oak_planks", "Aspen Planks", "axe"),
            ("aspen_log", "minecraft:oak_log", "minecraft:block/oak_log", "Aspen Log", "axe"),
            ("aspen_leaves", "minecraft:oak_leaves", "minecraft:block/oak_leaves", "Aspen Leaves", None),
        ],
        "credit": "Identities selected from Oh The Biomes We've Gone 1.7.5. This is a vanilla-template placeholder slice, not the original BYG assets, biome generation, or Java behavior.",
    },
    {
        "id": "quark", "name": "Quark — Nightfall Horizon Slice",
        "source_label": "4.0-462 filename; jar metadata version unresolved (${file.jarVersion})", "jar": "Quark-4.0-462.jar",
        "blocks": [
            ("blue_corundum", "minecraft:amethyst_block", "minecraft:block/amethyst_block", "Blue Corundum", "pickaxe"),
            ("polished_shale", "minecraft:stone", "minecraft:block/stone", "Polished Shale", "pickaxe"),
            ("raw_iron_bricks", "minecraft:iron_block", "minecraft:block/iron_block", "Raw Iron Bricks", "pickaxe"),
        ],
        "credit": "Identities selected from Quark 4.0-462. This is a vanilla-template placeholder slice, not Quark's original assets, recipes, features, or Java behavior.",
    },
    {
        "id": "aether", "name": "The Aether — Nightfall Horizon Slice",
        "source_label": "1.5.2 filename; jar metadata version unresolved (${file.jarVersion})", "jar": "aether-1.20.1-1.5.2-neoforge.jar",
        "blocks": [
            ("ambrosium_block", "minecraft:amethyst_block", "minecraft:block/amethyst_block", "Ambrosium Block", "pickaxe"),
            ("angelic_stone", "minecraft:stone_bricks", "minecraft:block/stone_bricks", "Angelic Stone", "pickaxe"),
            ("aether_grass_block", "minecraft:grass_block", "minecraft:block/grass_block_top", "Aether Grass Block", "shovel"),
        ],
        "credit": "Identities selected from The Aether 1.5.2. This is a vanilla-template placeholder slice, not Aether's original assets, dimension, mobs, recipes, or Java behavior.",
    },
    {
        "id": "cataclysm", "name": "L_Ender's Cataclysm — Nightfall Horizon Slice",
        "source_label": "3.27", "jar": "L_Enders_Cataclysm-3.27-curios-fix.jar",
        "blocks": [
            ("ancient_metal_block", "minecraft:iron_block", "minecraft:block/iron_block", "Ancient Metal Block", "pickaxe"),
            ("azure_seastone_bricks", "minecraft:stone_bricks", "minecraft:block/stone_bricks", "Azure Seastone Bricks", "pickaxe"),
            ("polished_end_stone", "minecraft:end_stone_bricks", "minecraft:block/end_stone_bricks", "Polished End Stone", "pickaxe"),
        ],
        "credit": "Identities selected from L_Ender's Cataclysm 3.27. This is a vanilla-template placeholder slice, not Cataclysm's original assets, bosses, equipment, loot, or Java behavior.",
    },
    {
        "id": "irons_spellbooks", "name": "Iron's Spells 'n Spellbooks — Nightfall Horizon Slice",
        "source_label": "1.20.1-3.15.4", "jar": "irons_spellbooks-1.20.1-3.15.4.jar",
        "blocks": [
            ("arcane_debris", "minecraft:ancient_debris", "minecraft:block/ancient_debris", "Arcane Debris", "pickaxe"),
            ("grimy_tiles", "minecraft:stone_bricks", "minecraft:block/stone_bricks", "Grimy Tiles", "pickaxe"),
            ("nether_brick_pillar", "minecraft:nether_bricks", "minecraft:block/nether_bricks", "Nether Brick Pillar", "pickaxe"),
        ],
        "credit": "Identities selected from Iron's Spells 'n Spellbooks 1.20.1-3.15.4. This is a vanilla-template placeholder slice, not the original art, spells, equipment, recipes, or Java behavior.",
    },
]


def dump_json(path: Path, value: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def make_port(port: dict) -> dict:
    src = OUT / "src" / port["id"]
    source_jar = ROOT / "mods" / port["jar"]
    with zipfile.ZipFile(source_jar) as original:
        original_names = set(original.namelist())
        namespace = port["id"]
        for block in port["blocks"]:
            assert f"assets/{namespace}/blockstates/{block[0]}.json" in original_names, (source_jar, block[0])
    if src.exists():
        shutil.rmtree(src)
    src.mkdir(parents=True)
    ident = port["id"]
    tab_items = [f"{ident}:{b[0]}" for b in port["blocks"]]
    (src / "horizon-mod.toml").write_text(
        f'id = "{ident}"\n'
        f'name = {json.dumps(port["name"], ensure_ascii=False)}\n'
        f'version = "0.1.0"\n'
        f'description = "NightfallCraft API 0.2 compatibility slice; three vanilla-template stand-ins."\n'
        f'authors = ["NightfallCraft Horizon port"]\n'
        f'credits = {json.dumps(port["credit"], ensure_ascii=False)}\n'
        'license = "MIT"\n'
        'api = "0.2"\n'
        'side = "both"\n'
        'capabilities = ["registries"]\n', encoding="utf-8")

    lang: dict[str, str] = {}
    items_by_tool: dict[str, list[str]] = {}
    for block_id, template, texture, display_name, tool in port["blocks"]:
        block_ref = f"{ident}:{block_id}"
        dump_json(src / "data" / ident / "horizon" / "block" / f"{block_id}.json", {"template": template})
        dump_json(src / "assets" / ident / "blockstates" / f"{block_id}.json",
                  {"variants": {"": {"model": f"{ident}:block/{block_id}"}}})
        dump_json(src / "assets" / ident / "models" / "block" / f"{block_id}.json",
                  {"parent": "minecraft:block/cube_all", "textures": {"all": texture}})
        dump_json(src / "assets" / ident / "items" / f"{block_id}.json",
                  {"model": {"type": "minecraft:model", "model": f"{ident}:block/{block_id}"}})
        dump_json(src / "data" / ident / "loot_table" / "blocks" / f"{block_id}.json", {
            "type": "minecraft:block",
            "pools": [{
                "condition": {"type": "minecraft:survives_explosion"},
                "entries": [{"type": "minecraft:item", "name": block_ref}],
                "rolls": 1,
            }],
            "random_sequence": f"{ident}:blocks/{block_id}",
        })
        lang[f"block.{ident}.{block_id}"] = display_name
        if tool:
            items_by_tool.setdefault(tool, []).append(block_ref)

    # These generated lists make the three blocks reachable in their own tab.
    dump_json(src / "data" / ident / "horizon" / "creative_tab" / "nightfall_slice.json", {
        "title": port["name"],
        "icon": tab_items[0],
        "items": tab_items,
    })
    dump_json(src / "assets" / ident / "lang" / "en_us.json", lang)
    for tool, ids in items_by_tool.items():
        dump_json(src / "data" / "minecraft" / "tags" / "block" / f"mineable/{tool}.json", {"values": ids})

    readme = f'''# {port['name']}\n\nA **content-only, API 0.2 compatibility slice**, prepared for Horizon Nightly `nightly-2026-12-20` (`c666da0ce8ba97d5542e9d321d40f9df10455e29`).\n\nThis source project intentionally contains three mod-ID block declarations, their creative tab, simple vanilla-backed models, English names, and self-drop loot. Each block copies the explicitly declared 26.3 vanilla template in `data/{ident}/horizon/block/`. There are no Java classes, native/Wasm hooks, original mod assets, original recipes, mobs, structures, dimensions, or world-generation registrations in this slice. Templates and vanilla-only model references provide only their vanilla behavior. The blocks are uncraftable and are available in the slice's creative tab.\n\n**This is not a conversion of the original mod's gameplay.** It is a buildable, conservative registry/API proof slice that preserves selected resource IDs while avoiding unlicensed art and unavailable Java code. Details and gaps are in `../../../PORT_REPORT.md`.\n\nBuild with the official tool from this directory: `cargo horizon-mod build`; check with `cargo horizon-mod check target/horizon-mod/{ident}.hmod`. Rust 1.95+ and the Horizon CLI are required.\n'''
    (src / "README.md").write_text(readme, encoding="utf-8")

    # Reproducible content package for users without the Rust toolchain here.
    dest_dir = OUT / "dist"
    dest_dir.mkdir(parents=True, exist_ok=True)
    hmod = dest_dir / f"{ident}.hmod"
    if hmod.exists():
        hmod.unlink()
    with zipfile.ZipFile(hmod, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for file in sorted(src.rglob("*")):
            if file.is_file() and file.name != "README.md":
                zf.write(file, file.relative_to(src).as_posix())
    with zipfile.ZipFile(hmod) as zf:
        assert zf.testzip() is None
        names = zf.namelist()
        assert names.count("horizon-mod.toml") == 1
        manifest = tomllib.loads(zf.read("horizon-mod.toml").decode())
        assert manifest["id"] == ident and manifest["api"] == "0.2"
        assert set(manifest) == {"id", "name", "version", "description", "authors", "credits", "license", "api", "side", "capabilities"}
        assert len(names) == len(set(names))
        assert all(not n.startswith("/") and "\\" not in n and ":" not in n and "" not in Path(n).parts and "." not in Path(n).parts and ".." not in Path(n).parts for n in names)
        assert all(not n.lower().endswith((".jar", ".class", ".png", ".ogg")) for n in names)
        for n in names:
            if n.endswith(".json"):
                json.loads(zf.read(n))
    return {"id": ident, "source": port["jar"], "package_version": "0.1.0",
            "source_dir": src.relative_to(ROOT).as_posix(), "hmod": hmod.relative_to(ROOT).as_posix(),
            "sha256": hashlib.sha256(hmod.read_bytes()).hexdigest(),
            "source_version_label": port.get("source_label", port.get("version", "not asserted")),
            "source_block_ids": [b[0] for b in port["blocks"]], "files": len(names)}


def triage() -> None:
    rows = json.loads(INVENTORY.read_text())
    selected = {p["jar"] for p in PORTS}
    output = OUT / "triage.csv"
    with output.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["jar", "mod_id", "version", "declared_license", "classes", "data_files", "asset_files", "recipes", "loot_tables", "worldgen_files", "decision"])
        for item in sorted(rows, key=lambda x: x["file"].lower()):
            c = item["counts"]
            classes = c.get("classes", 0)
            with zipfile.ZipFile(ROOT / "mods" / item["file"]) as source_zip:
                entries = source_zip.namelist()
            data_files = sum(n.startswith("data/") and not n.endswith("/") for n in entries)
            asset_files = sum(n.startswith("assets/") and not n.endswith("/") for n in entries)
            recipes = c.get("recipes", 0)
            loot = c.get("loot_tables", 0)
            worldgen = c.get("worldgen", 0)
            if item["file"] in selected:
                decision = "Shortlist: 3 vanilla-template IDs only; original Java/data/art not ported"
            elif classes and (data_files or asset_files):
                decision = "Code + content: requires API/hook port and 1.20.1→26.3 carry; not converted"
            elif classes:
                decision = "Code/runtime/config mod: no safe content-only carry; not converted"
            elif data_files or asset_files:
                decision = "Data/resource candidate: carry/format and license audit required; not converted"
            else:
                decision = "Metadata/utility or empty resource payload: no useful Horizon content slice"
            writer.writerow([item["file"], item.get("modId") or "", item.get("version") or "", item.get("license") or "Not declared in jar metadata", classes, data_files, asset_files, recipes, loot, worldgen, decision])

    # Human-readable source triage table, all rows are in CSV to keep the document usable.
    summary = OUT / "TRIAGE_SUMMARY.md"
    summary.write_text(f'''# Pack triage summary\n\nInventory: {len(rows)} jars, {sum(x['size'] for x in rows):,} bytes. This list records the technical/ethical disposition of every jar; the complete per-jar table is [`triage.csv`](triage.csv).\n\n## Converted shortlist\n\n| Source jar | ID / version | Observed data | Outcome |\n|---|---|---:|---|\n'''+"".join(
        f"| `{p['jar']}` | `{p['id']}` / `{p.get('source_label', p.get('version', 'source version not asserted'))}` | {next(x['counts'].get('recipes',0) for x in rows if x['file']==p['jar']):,} recipes, {next(x['counts'].get('loot_tables',0) for x in rows if x['file']==p['jar']):,} loot tables | 3 registry block IDs only, using vanilla 26.3 templates; no original assets, recipes, worldgen or code |\n"
        for p in PORTS)+'''\n## Pack-wide disposition\n\n- The other 190 jars are inventoried in `triage.csv`; none is claimed converted.\n- Code-bearing content mods are blocked on the lack of original Java behavior ports and the large Minecraft 1.20.1-to-26.3 schema/API gap.\n- Resource/data-only candidates remain unconverted until their formats and redistribution rights are checked. `triage.csv` separates those from code-bearing mods.\n- Compatibility libraries, optimizers, client UI mods and Forge/NeoForge runtime utilities have no direct content-only equivalent and are not translated.\n- Data and asset counts in `triage.csv` are literal `data/` and `assets/` file entries in each jar; class counts are `.class` entries. These counts indicate volume, not portability. Jar manifests and resource namespaces can use different IDs.\n''', encoding="utf-8")


def main() -> None:
    OUT.mkdir(exist_ok=True)
    artifacts = [make_port(p) for p in PORTS]
    triage()
    (OUT / "build-manifest.json").write_text(json.dumps({
        "horizon_build": "nightly-2026-12-20",
        "horizon_commit": "c666da0ce8ba97d5542e9d321d40f9df10455e29",
        "upstream_docs_checkout": "7bb1dbb16cee81d9f44b45553ab378e258aa8e16",
        "content_api": "0.2",
        "packages": artifacts,
    }, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(artifacts, indent=2))

if __name__ == "__main__":
    main()
