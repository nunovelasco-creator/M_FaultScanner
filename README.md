# M_FaultScanner

<!-- M-UPSTREAM-DOCS:BEGIN -->
## M_FaultScanner — adaptação do projeto original

**Origem:** [cauliflowermossgrape/idrive7-apps](https://github.com/cauliflowermossgrape/idrive7-apps) · [base aceite f4390c44b0ef](https://github.com/cauliflowermossgrape/idrive7-apps/commit/f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80)

**Alterações específicas da nossa aplicação:** Nome e ícone próprios, seleção persistente e reversível de falhas a ocultar apenas na lista. Diagnósticos reais, contagens, relatórios e avisos BMW mantêm-se.

**Instalação da versão M:** [M_STORE](https://github.com/nunovelasco-creator/M_STORE#estado-atual--current-status). Não instalar simultaneamente a versão original com o mesmo ID.

### Descrição e imagens do autor original

> As imagens e instruções originais documentam o upstream; não são garantia de que o layout M ou a validação física sejam idênticos.

- **Fault Scanner** — Scans every control unit for stored fault codes (UDS over the head unit's diagnostic gateway), shows them per module with status, shows live Check Control messages, and can clear fault memories (two-press confirm). Fault texts come from your car's own coding-tool export (`kit/tools/dtc_texts.py`), a few hand-written ones, and, if you import one, a fault text database for every control unit (`kit/tools/dtc_texts.py --db`): units with faults are then asked their SGBD index (UDS 22 F1 50), which picks their texts and their name. Only English texts are imported (one with German in it is left out, and that fault shows no text). A fault code list (CSV, `kit/tools/dtc_texts.py --codes`) fills in faults that still have none, for the units its texts belong to. Fault text tables (the `dtc_scanner_*.json` files, `kit/tools/dtc_tables.py`, after `--db`) add a text for each unit type and each address. The build packs the whole database into one compressed file (`dtc_db.pack`: about 19 MB of texts in 3.7 MB, `kit/tools/pack_data.py`), and the app only unpacks the few KB that hold the codes it shows. The repository ships the fault text tables already packed (`apps/dtc_scanner/dtc_db.pack`: the tables and the SGBD index, used with permission); a local `dtc_db/` folder you import replaces it. Imported databases and car exports stay out of git.

![Original dtc_scanner screenshot](https://raw.githubusercontent.com/cauliflowermossgrape/idrive7-apps/f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80/docs/screens/dtc_scanner.png)

[Documentação e instruções originais completas](docs/upstream/README.md) · [Licença original](docs/upstream/LICENSE.original)

<!-- M-UPSTREAM-DOCS:END -->

<!-- M-DOCS:BEGIN -->
## Estado atual / Current status

> Secção gerada automaticamente a partir do código, releases e catálogo. Não implica validação física no MGU. As secções descritivas abaixo mantêm o histórico do projeto.

- **Última alteração na main:** [6f6158ab](https://github.com/nunovelasco-creator/M_FaultScanner/commit/6f6158aba291a312bc0d3ecc4a807ee31a143c1b) — 2026-12-16
- **Código e histórico:** [Commits](https://github.com/nunovelasco-creator/M_FaultScanner/commits/main) · [Releases](https://github.com/nunovelasco-creator/M_FaultScanner/releases) · [Testes / Actions](https://github.com/nunovelasco-creator/M_FaultScanner/actions)
- **Base upstream registada:** [f4390c44](https://github.com/cauliflowermossgrape/idrive7-apps/commit/f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80)

### Versões no código / Source versions

| Componente | Versão | Fonte |
|---|---|---|
| M&#95;FaultScanner &#40;baseline registada&#41; | 2.15.11 | [Manifesto](https://github.com/nunovelasco-creator/M_FaultScanner/blob/main/upstream-sync-state.json) |

### Publicações recentes / Recent releases

- [v2.15.11](https://github.com/nunovelasco-creator/M_FaultScanner/releases/tag/v2.15.11) — 2026-12-16
- [Catálogo de instalação](https://github.com/nunovelasco-creator/M_FaultScanner/releases/tag/catalog)
- [Consultar versões efetivamente disponíveis na M_STORE](https://github.com/nunovelasco-creator/M_STORE#estado-atual--current-status)

### Histórico recente / Recent changes

- [6f6158ab](https://github.com/nunovelasco-creator/M_FaultScanner/commit/6f6158aba291a312bc0d3ecc4a807ee31a143c1b) · 2026-12-16 — Serialize README and upstream documentation jobs to prevent concurrent writes
- [9f18482c](https://github.com/nunovelasco-creator/M_FaultScanner/commit/9f18482cd35c1c9175cf6c87e6b58a1941386e2e) · 2026-12-16 — Mirror original README, instructions, media and attribution while retaining M modifications
- [6f39b7b8](https://github.com/nunovelasco-creator/M_FaultScanner/commit/6f39b7b88880bd12b20654572f616b212034a6dd) · 2026-12-16 — Automate README status and project homepage after changes and releases
- [d066a6a0](https://github.com/nunovelasco-creator/M_FaultScanner/commit/d066a6a0f71f1ba0357c9be25e95d50c5c2bf8d9) · 2026-12-16 — Check upstream every 12 hours
- [56b04443](https://github.com/nunovelasco-creator/M_FaultScanner/commit/56b04443b1a1445249d47b8e95a2efef6757a2e1) · 2026-12-16 — Apply proven SDK-free build adaptation before FaultScanner build
- [4325107c](https://github.com/nunovelasco-creator/M_FaultScanner/commit/4325107cf39cf7b041533f803344c266e1c4e598) · 2026-12-16 — Reuse verified eDrive no-SDK builder compatibility adaptation
- [a04e1158](https://github.com/nunovelasco-creator/M_FaultScanner/commit/a04e1158a9633a9df8de28f213e4c2f503774b9c) · 2026-12-16 — Enable immediate validation on workflow updates and adapt only QR header branding assertion
- [12a812fe](https://github.com/nunovelasco-creator/M_FaultScanner/commit/12a812feb75df0ed3c974f41ffee30e0c88804fd) · 2026-12-16 — Use release API digest verification and restrict automation to main

<!-- M-DOCS:END -->

diagnóstico das centralinas através de UDS e limpeza de erros
