# M_FaultScanner

<!-- M-DISTRIBUTION:BEGIN -->
## M_STORE distribution

**Status checked on 2026-12-17:** Version **2.15.15** is present in the catalog as experimental (ID `dtc_scanner`). Physical validation is pending. Hiding a list entry is not equivalent to repairing or clearing a DTC.

[Current catalog](https://github.com/nunovelasco-creator/M_STORE/blob/main/catalog.json) · [Sync status](https://github.com/nunovelasco-creator/M_STORE/blob/main/status.json) · [Integration policy](https://github.com/nunovelasco-creator/M_STORE/blob/main/UPSTREAM_POLICY.md)

The live catalog takes precedence over this dated snapshot. Catalog inclusion does not establish physical MGU validation.
<!-- M-DISTRIBUTION:END -->

<!-- M-UPSTREAM-DOCS:BEGIN -->
## M_FaultScanner — adaptation of the original project

**Upstream:** [cauliflowermossgrape/idrive7-apps](https://github.com/cauliflowermossgrape/idrive7-apps) · [accepted baseline f4390c44b0ef](https://github.com/cauliflowermossgrape/idrive7-apps/commit/f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80)

**M-specific changes:** Custom name and icon, persistent and reversible selection of faults to hide from the list only. Actual diagnostics, counts, reports and BMW warnings remain intact.

**Installing the M edition:** [M_STORE](https://github.com/nunovelasco-creator/M_STORE#current-status). Do not install the original edition with the same ID at the same time.

### Original author's description and screenshots

> Original screenshots and instructions describe the upstream project; they do not establish identical M layouts or physical validation.

- **Fault Scanner** — Scans every control unit for stored fault codes (UDS over the head unit's diagnostic gateway), shows them per module with status, shows live Check Control messages, and can clear fault memories (two-press confirm). Fault texts come from your car's own coding-tool export (`kit/tools/dtc_texts.py`), a few hand-written ones, and, if you import one, a fault text database for every control unit (`kit/tools/dtc_texts.py --db`): units with faults are then asked their SGBD index (UDS 22 F1 50), which picks their texts and their name. Only English texts are imported (one with German in it is left out, and that fault shows no text). A fault code list (CSV, `kit/tools/dtc_texts.py --codes`) fills in faults that still have none, for the units its texts belong to. Fault text tables (the `dtc_scanner_*.json` files, `kit/tools/dtc_tables.py`, after `--db`) add a text for each unit type and each address. The build packs the whole database into one compressed file (`dtc_db.pack`: about 19 MB of texts in 3.7 MB, `kit/tools/pack_data.py`), and the app only unpacks the few KB that hold the codes it shows. The repository ships the fault text tables already packed (`apps/dtc_scanner/dtc_db.pack`: the tables and the SGBD index, used with permission); a local `dtc_db/` folder you import replaces it. Imported databases and car exports stay out of git.

![Original dtc_scanner screenshot](https://raw.githubusercontent.com/cauliflowermossgrape/idrive7-apps/f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80/docs/screens/dtc_scanner.png)

[Full original documentation and instructions](docs/upstream/README.md) · [Original license](docs/upstream/LICENSE.original)
[Latest original documentation — not necessarily integrated](docs/upstream/LATEST-ORIGINAL.md)

<!-- M-UPSTREAM-DOCS:END -->

<!-- M-DOCS:BEGIN -->
## Current status

> Automatically generated from source, releases and catalog. This does not imply physical MGU validation. The descriptive sections below preserve project history.

- **Latest change on main:** [659eb216](https://github.com/nunovelasco-creator/M_FaultScanner/commit/659eb2160b3faf0972168e65ecd35c35df0277a4) — 2026-12-17
- **Code and history:** [Commits](https://github.com/nunovelasco-creator/M_FaultScanner/commits/main) · [Releases](https://github.com/nunovelasco-creator/M_FaultScanner/releases) · [Tests / Actions](https://github.com/nunovelasco-creator/M_FaultScanner/actions)
- **Recorded upstream baseline:** [f4390c44](https://github.com/cauliflowermossgrape/idrive7-apps/commit/f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80)

### Source versions

| Component | Version | Source |
|---|---|---|
| M&#95;FaultScanner &#40;recorded baseline&#41; | 2.15.15 | [Manifest](https://github.com/nunovelasco-creator/M_FaultScanner/blob/main/upstream-sync-state.json) |

### Recent releases

- [v2.15.15](https://github.com/nunovelasco-creator/M_FaultScanner/releases/tag/v2.15.15) — 2026-12-16
- [v2.15.14](https://github.com/nunovelasco-creator/M_FaultScanner/releases/tag/v2.15.14) — 2026-12-16
- [v2.15.13](https://github.com/nunovelasco-creator/M_FaultScanner/releases/tag/v2.15.13) — 2026-12-16
- [v2.15.11](https://github.com/nunovelasco-creator/M_FaultScanner/releases/tag/v2.15.11) — 2026-12-16
- [Installation catalog](https://github.com/nunovelasco-creator/M_FaultScanner/releases/tag/catalog)
- [See versions actually available in M_STORE](https://github.com/nunovelasco-creator/M_STORE#current-status)

### Recent changes

- [659eb216](https://github.com/nunovelasco-creator/M_FaultScanner/commit/659eb2160b3faf0972168e65ecd35c35df0277a4) · 2026-12-17 — docs: record verified M&#95;STORE distribution status
- [6e08b8e4](https://github.com/nunovelasco-creator/M_FaultScanner/commit/6e08b8e4ca90a0cfe2f1fa14513291a6bfa5fc41) · 2026-12-16 — docs: mirror original application documentation
- [1e8c6bdf](https://github.com/nunovelasco-creator/M_FaultScanner/commit/1e8c6bdf0e88ab4cebaa6ae82ed3ca20b952ba27) · 2026-12-16 — Keep hidden fault indicators inside Settings only
- [c9f0faea](https://github.com/nunovelasco-creator/M_FaultScanner/commit/c9f0faea308870266746d3058c561746c5848846) · 2026-12-16 — Limit Hidden Faults scan to active and pending results
- [21eadc46](https://github.com/nunovelasco-creator/M_FaultScanner/commit/21eadc46e430df5910c11517537fa4c1250397d2) · 2026-12-16 — Allow concurrent documentation-only updates during qualified release
- [344632f2](https://github.com/nunovelasco-creator/M_FaultScanner/commit/344632f2a46a0e1da5b52915ee3dea79dd262fa6) · 2026-12-16 — Show only visible active and pending faults in scanner views
- [0d8a8a86](https://github.com/nunovelasco-creator/M_FaultScanner/commit/0d8a8a8631afdfbf38331a0aff012ebf5aa6971a) · 2026-12-16 — docs: mirror original application documentation
- [6f6158ab](https://github.com/nunovelasco-creator/M_FaultScanner/commit/6f6158aba291a312bc0d3ecc4a807ee31a143c1b) · 2026-12-16 — Serialize README and upstream documentation jobs to prevent concurrent writes

<!-- M-DOCS:END -->

ECU diagnostics via UDS and fault clearing.
