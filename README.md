# M_Scanner

Formerly M_FaultScanner. The new name and icon are introduced in the next qualified release; the existing `dtc_scanner` application ID and repository remain unchanged.

![M_Scanner icon](overlay/m_scanner.png)

<!-- M-DISTRIBUTION:BEGIN -->
## M_STORE distribution

**Status checked on 2026-12-17:** Version **2.15.15** is present in the catalog as experimental (ID `dtc_scanner`). Physical validation is pending. Hiding a list entry is not equivalent to repairing or clearing a DTC.

[Current catalog](https://github.com/nunovelasco-creator/M_STORE/blob/main/catalog.json) · [Sync status](https://github.com/nunovelasco-creator/M_STORE/blob/main/status.json) · [Integration policy](https://github.com/nunovelasco-creator/M_STORE/blob/main/UPSTREAM_POLICY.md)

The live catalog takes precedence over this dated snapshot. Catalog inclusion does not establish physical MGU validation.
<!-- M-DISTRIBUTION:END -->

<!-- M-UPSTREAM-DOCS:BEGIN -->
## M_Scanner — adaptation of the original project

**Upstream:** [cauliflowermossgrape/idrive7-apps](https://github.com/cauliflowermossgrape/idrive7-apps) · [accepted baseline f4390c44b0ef](https://github.com/cauliflowermossgrape/idrive7-apps/commit/f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80)

**M-specific changes:** Custom name and icon, persistent and reversible selection of faults to hide from the list only. Actual diagnostics, counts, reports and BMW warnings remain intact.

**Installing the M edition:** [M_STORE](https://github.com/nunovelasco-creator/M_STORE#current-status). Do not install the original edition with the same ID at the same time.

### Original description and screenshots

> Original screenshots and instructions describe the upstream project; they do not establish identical M layouts or physical validation.

- **Fault Scanner** — Scans every control unit for stored fault codes (UDS over the head unit's diagnostic gateway), shows them per module with status, shows live Check Control messages, and can clear fault memories (two-press confirm). Fault texts come from your car's own coding-tool export (`kit/tools/dtc_texts.py`), a few hand-written ones, and, if you import one, a fault text database for every control unit (`kit/tools/dtc_texts.py --db`): units with faults are then asked their SGBD index (UDS 22 F1 50), which picks their texts and their name. Only English texts are imported (one with German in it is left out, and that fault shows no text). A fault code list (CSV, `kit/tools/dtc_texts.py --codes`) fills in faults that still have none, for the units its texts belong to. Fault text tables (the `dtc_scanner_*.json` files, `kit/tools/dtc_tables.py`, after `--db`) add a text for each unit type and each address. The build packs the whole database into one compressed file (`dtc_db.pack`: about 19 MB of texts in 3.7 MB, `kit/tools/pack_data.py`), and the app only unpacks the few KB that hold the codes it shows. The repository ships the fault text tables already packed (`apps/dtc_scanner/dtc_db.pack`: the tables and the SGBD index, used with permission); a local `dtc_db/` folder you import replaces it. Imported databases and car exports stay out of git.

![Original dtc_scanner screenshot](https://raw.githubusercontent.com/cauliflowermossgrape/idrive7-apps/f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80/docs/screens/dtc_scanner.png)

[Full original documentation and instructions](docs/upstream/README.md) · [Original license](docs/upstream/LICENSE.original)
[Latest original documentation — not necessarily integrated](docs/upstream/LATEST-ORIGINAL.md)

<!-- M-UPSTREAM-DOCS:END -->

<!-- M-DOCS:BEGIN -->
## Current status

> Automatically generated from source, releases and catalog. This does not imply physical MGU validation. The descriptive sections below preserve project history.

- **Latest change on main:** [49de41db](https://github.com/nunovelasco-creator/M_FaultScanner/commit/49de41db08c0fdb72d5e88cae25d52d46a7281b9) — 2026-12-17
- **Code and history:** [Commits](https://github.com/nunovelasco-creator/M_FaultScanner/commits/main) · [Releases](https://github.com/nunovelasco-creator/M_FaultScanner/releases) · [Tests / Actions](https://github.com/nunovelasco-creator/M_FaultScanner/actions)
- **Recorded upstream baseline:** [f4390c44](https://github.com/cauliflowermossgrape/idrive7-apps/commit/f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80)

### Source versions

| Component | Version | Source |
|---|---|---|
| M&#95;Scanner &#40;recorded baseline&#41; | 2.15.18 | [Manifest](https://github.com/nunovelasco-creator/M_FaultScanner/blob/main/upstream-sync-state.json) |

### Recent releases

- [v2.15.17](https://github.com/nunovelasco-creator/M_FaultScanner/releases/tag/v2.15.17) — 2026-12-17
- [v2.15.16](https://github.com/nunovelasco-creator/M_FaultScanner/releases/tag/v2.15.16) — 2026-12-17
- [v2.15.15](https://github.com/nunovelasco-creator/M_FaultScanner/releases/tag/v2.15.15) — 2026-12-16
- [v2.15.14](https://github.com/nunovelasco-creator/M_FaultScanner/releases/tag/v2.15.14) — 2026-12-16
- [v2.15.13](https://github.com/nunovelasco-creator/M_FaultScanner/releases/tag/v2.15.13) — 2026-12-16
- [Installation catalog](https://github.com/nunovelasco-creator/M_FaultScanner/releases/tag/catalog)
- [See versions actually available in M_STORE](https://github.com/nunovelasco-creator/M_STORE#current-status)

### Recent changes

- [49de41db](https://github.com/nunovelasco-creator/M_FaultScanner/commit/49de41db08c0fdb72d5e88cae25d52d46a7281b9) · 2026-12-17 — Apply approved premium launcher icon &#40;2.15.18&#41;
- [8ea142e8](https://github.com/nunovelasco-creator/M_FaultScanner/commit/8ea142e8379231621e8740c5a0279868263ce1d9) · 2026-12-17 — Restore approved M&#95;Scanner symbol and lettering with transparent launcher-safe artwork
- [070cdd56](https://github.com/nunovelasco-creator/M_FaultScanner/commit/070cdd564af09f9cc5b1e8a462e538623a33c2c6) · 2026-12-17 — Record qualified M&#95;Scanner 2.15.16 and rebase publication state over docs-only updates
- [113d3c0d](https://github.com/nunovelasco-creator/M_FaultScanner/commit/113d3c0d829b5c239d34a42e06057be85b71a7b7) · 2026-12-17 — docs: mirror original application documentation
- [cab4a20d](https://github.com/nunovelasco-creator/M_FaultScanner/commit/cab4a20d265b9ebb0db24fe3bc15b05380fcbb62) · 2026-12-17 — Rebrand Fault Scanner as M&#95;Scanner with approved icon and immutable release
- [cec6b418](https://github.com/nunovelasco-creator/M_FaultScanner/commit/cec6b41884d3e49af5c94bb7edf3ecfac4da1c57) · 2026-12-17 — docs: mirror original application documentation
- [b066565b](https://github.com/nunovelasco-creator/M_FaultScanner/commit/b066565b0b68166b93145151abbbeaeb31a32cc1) · 2026-12-17 — docs: keep generated English strings safe in Python templates
- [b2c32220](https://github.com/nunovelasco-creator/M_FaultScanner/commit/b2c322206b4381528e09dd990a291b113d4e42d4) · 2026-12-17 — docs: use English-only README content and templates

<!-- M-DOCS:END -->

ECU diagnostics via UDS and fault clearing.
