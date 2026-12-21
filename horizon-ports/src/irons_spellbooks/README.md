# Iron's Spells 'n Spellbooks — Nightfall Horizon Slice

A **content-only, API 0.2 compatibility slice**, prepared for Horizon Nightly `nightly-2026-12-20` (`c666da0ce8ba97d5542e9d321d40f9df10455e29`).

This source project intentionally contains three mod-ID block declarations, their creative tab, simple vanilla-backed models, English names, and self-drop loot. Each block copies the explicitly declared 26.3 vanilla template in `data/irons_spellbooks/horizon/block/`. There are no Java classes, native/Wasm hooks, original mod assets, original recipes, mobs, structures, dimensions, or world-generation registrations in this slice. Templates and vanilla-only model references provide only their vanilla behavior. The blocks are uncraftable and are available in the slice's creative tab.

**This is not a conversion of the original mod's gameplay.** It is a buildable, conservative registry/API proof slice that preserves selected resource IDs while avoiding unlicensed art and unavailable Java code. Details and gaps are in `../../../PORT_REPORT.md`.

Build with the official tool from this directory: `cargo horizon-mod build`; check with `cargo horizon-mod check target/horizon-mod/irons_spellbooks.hmod`. Rust 1.95+ and the Horizon CLI are required.
