# Horizon port artifacts

See [`../PORT_REPORT.md`](../PORT_REPORT.md) for the verdict, exact target, shortlist, triage, gaps, license note, and build/install/test instructions.

- `src/<mod-id>/` — editable source for five conservative API 0.2 content slices.
- `dist/*.hmod` — directly installable package archives produced from those source files.
- `triage.csv` — one disposition row for every source jar in `mods/`.
- `source_inventory.json` — persistent raw resource/class census used by the triage generator.
- `TRIAGE_SUMMARY.md` — concise shortlist and pack-wide status.
- `build-manifest.json` — Nightly/source API commit identifiers, selected block IDs, file counts and artifact hashes.

These are compatibility proof slices, not complete ports of the original Java mods. Rebuild the exact archives with `python3 tools/build_horizon_slices.py` from the repository root. For upstream validation use the official `cargo horizon-mod build` and `cargo horizon-mod check` commands as shown in the report.
