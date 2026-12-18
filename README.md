# M_Scanner

<!-- M-PROJECT-UPDATE:BEGIN -->
<img src="overlay/m_scanner.png" alt="M_Scanner launcher icon" width="144" />

## Latest project update — 2026-12-18

Renamed from M_FaultScanner while preserving the original repository and installation ID. Persistent and reversible hidden-fault list filtering; actual DTC data and BMW warnings are unchanged. Source package 2.15.19 contains the approved HD icon; central 2.15.20 uses the native-size launcher.

[Approved HD icon master](https://github.com/nunovelasco-creator/M_STORE/blob/main/branding/hd-352/M_Scanner.png) · [Source history](https://github.com/nunovelasco-creator/M_FaultScanner/commits/main) · [Releases](https://github.com/nunovelasco-creator/M_FaultScanner/releases)
<!-- M-PROJECT-UPDATE:END -->


Formerly M_FaultScanner. The new name and approved icon are present in the central catalog; the existing `dtc_scanner` application ID and repository remain unchanged.

<!-- M-DISTRIBUTION:BEGIN -->
## M_STORE distribution

**Status checked on 2026-12-18:** **M_Scanner 2.15.20** is present in the central catalog (installation ID `dtc_scanner`). Experimental — physical validation pending. The central package version may differ from the source release; catalog inclusion does not itself establish physical validation.

[Current catalog](https://github.com/nunovelasco-creator/M_STORE/blob/main/catalog.json) · [Sync status](https://github.com/nunovelasco-creator/M_STORE/blob/main/status.json) · [Integration policy](https://github.com/nunovelasco-creator/M_STORE/blob/main/UPSTREAM_POLICY.md)

The live catalog takes precedence over this dated snapshot.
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

- **Latest change on main:** [27dab043](https://github.com/nunovelasco-creator/M_FaultScanner/commit/27dab0436e76685531fe2103efb7549319c1fd1d) — 2026-12-18
- **Code and history:** [Commits](https://github.com/nunovelasco-creator/M_FaultScanner/commits/main) · [Releases](https://github.com/nunovelasco-creator/M_FaultScanner/releases) · [Tests / Actions](https://github.com/nunovelasco-creator/M_FaultScanner/actions)
- **Recorded upstream baseline:** [f4390c44](https://github.com/cauliflowermossgrape/idrive7-apps/commit/f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80)

### Source versions

| Component | Version | Source |
|---|---|---|
| M&#95;Scanner &#40;recorded baseline&#41; | 2.15.19 | [Manifest](https://github.com/nunovelasco-creator/M_FaultScanner/blob/main/upstream-sync-state.json) |

### Recent releases

- [v2.15.19](https://github.com/nunovelasco-creator/M_FaultScanner/releases/tag/v2.15.19) — 2026-12-17
- [v2.15.18](https://github.com/nunovelasco-creator/M_FaultScanner/releases/tag/v2.15.18) — 2026-12-17
- [v2.15.17](https://github.com/nunovelasco-creator/M_FaultScanner/releases/tag/v2.15.17) — 2026-12-17
- [v2.15.16](https://github.com/nunovelasco-creator/M_FaultScanner/releases/tag/v2.15.16) — 2026-12-17
- [v2.15.15](https://github.com/nunovelasco-creator/M_FaultScanner/releases/tag/v2.15.15) — 2026-12-16
- [Installation catalog](https://github.com/nunovelasco-creator/M_FaultScanner/releases/tag/catalog)
- [See versions actually available in M_STORE](https://github.com/nunovelasco-creator/M_STORE#current-status)

### Recent changes

- [27dab043](https://github.com/nunovelasco-creator/M_FaultScanner/commit/27dab0436e76685531fe2103efb7549319c1fd1d) · 2026-12-18 — docs: refresh project status and show approved app artwork
- [1362afa8](https://github.com/nunovelasco-creator/M_FaultScanner/commit/1362afa81e703cc195e59412475f89a5521fb2a9) · 2026-12-18 — docs: mirror original application documentation
- [e7144989](https://github.com/nunovelasco-creator/M_FaultScanner/commit/e714498953b03f81cf7ae25e60ba341f14bb485c) · 2026-12-17 — docs: mirror original application documentation
- [8300a1e2](https://github.com/nunovelasco-creator/M_FaultScanner/commit/8300a1e2f6953fbc71e0798a96a664958eead2b6) · 2026-12-17 — Qualify approved HD icon as new immutable 2.15.19 package
- [bc7f077f](https://github.com/nunovelasco-creator/M_FaultScanner/commit/bc7f077f18bcf33c8d84410ea9a8d0449baddf20) · 2026-12-17 — Integrate approved M&#95;STORE HD 352px launcher icon
- [49de41db](https://github.com/nunovelasco-creator/M_FaultScanner/commit/49de41db08c0fdb72d5e88cae25d52d46a7281b9) · 2026-12-17 — Apply approved premium launcher icon &#40;2.15.18&#41;
- [8ea142e8](https://github.com/nunovelasco-creator/M_FaultScanner/commit/8ea142e8379231621e8740c5a0279868263ce1d9) · 2026-12-17 — Restore approved M&#95;Scanner symbol and lettering with transparent launcher-safe artwork
- [070cdd56](https://github.com/nunovelasco-creator/M_FaultScanner/commit/070cdd564af09f9cc5b1e8a462e538623a33c2c6) · 2026-12-17 — Record qualified M&#95;Scanner 2.15.16 and rebase publication state over docs-only updates

<!-- M-DOCS:END -->

ECU diagnostics via UDS and fault clearing.
