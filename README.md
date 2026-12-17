# M_FaultScanner

<!-- M-DISTRIBUTION:BEGIN -->
## Distribuição M_STORE / M_STORE distribution

**Estado verificado em 17-12-2026:** Versão **2.15.15** presente no catálogo como experimental; ID `dtc_scanner`. Validação física pendente. Ocultar entradas na interface não equivale a reparar ou eliminar DTCs.

[Catálogo atual](https://github.com/nunovelasco-creator/M_STORE/blob/main/catalog.json) · [Estado da sincronização](https://github.com/nunovelasco-creator/M_STORE/blob/main/status.json) · [Política de integração e documentação](https://github.com/nunovelasco-creator/M_STORE/blob/main/UPSTREAM_POLICY.md)

O catálogo atual prevalece sobre este registo datado. A inclusão no catálogo não constitui validação física no MGU.
<!-- M-DISTRIBUTION:END -->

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
[Documentação original mais recente — ainda não necessariamente integrada](docs/upstream/LATEST-ORIGINAL.md)

<!-- M-UPSTREAM-DOCS:END -->

<!-- M-DOCS:BEGIN -->
## Estado atual / Current status

> Secção gerada automaticamente a partir do código, releases e catálogo. Não implica validação física no MGU. As secções descritivas abaixo mantêm o histórico do projeto.

- **Última alteração na main:** [6e08b8e4](https://github.com/nunovelasco-creator/M_FaultScanner/commit/6e08b8e4ca90a0cfe2f1fa14513291a6bfa5fc41) — 2026-12-16
- **Código e histórico:** [Commits](https://github.com/nunovelasco-creator/M_FaultScanner/commits/main) · [Releases](https://github.com/nunovelasco-creator/M_FaultScanner/releases) · [Testes / Actions](https://github.com/nunovelasco-creator/M_FaultScanner/actions)
- **Base upstream registada:** [f4390c44](https://github.com/cauliflowermossgrape/idrive7-apps/commit/f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80)

### Versões no código / Source versions

| Componente | Versão | Fonte |
|---|---|---|
| M&#95;FaultScanner &#40;baseline registada&#41; | 2.15.15 | [Manifesto](https://github.com/nunovelasco-creator/M_FaultScanner/blob/main/upstream-sync-state.json) |

### Publicações recentes / Recent releases

- [v2.15.15](https://github.com/nunovelasco-creator/M_FaultScanner/releases/tag/v2.15.15) — 2026-12-16
- [v2.15.14](https://github.com/nunovelasco-creator/M_FaultScanner/releases/tag/v2.15.14) — 2026-12-16
- [v2.15.13](https://github.com/nunovelasco-creator/M_FaultScanner/releases/tag/v2.15.13) — 2026-12-16
- [v2.15.11](https://github.com/nunovelasco-creator/M_FaultScanner/releases/tag/v2.15.11) — 2026-12-16
- [Catálogo de instalação](https://github.com/nunovelasco-creator/M_FaultScanner/releases/tag/catalog)
- [Consultar versões efetivamente disponíveis na M_STORE](https://github.com/nunovelasco-creator/M_STORE#estado-atual--current-status)

### Histórico recente / Recent changes

- [6e08b8e4](https://github.com/nunovelasco-creator/M_FaultScanner/commit/6e08b8e4ca90a0cfe2f1fa14513291a6bfa5fc41) · 2026-12-16 — docs: mirror original application documentation
- [1e8c6bdf](https://github.com/nunovelasco-creator/M_FaultScanner/commit/1e8c6bdf0e88ab4cebaa6ae82ed3ca20b952ba27) · 2026-12-16 — Keep hidden fault indicators inside Settings only
- [c9f0faea](https://github.com/nunovelasco-creator/M_FaultScanner/commit/c9f0faea308870266746d3058c561746c5848846) · 2026-12-16 — Limit Hidden Faults scan to active and pending results
- [21eadc46](https://github.com/nunovelasco-creator/M_FaultScanner/commit/21eadc46e430df5910c11517537fa4c1250397d2) · 2026-12-16 — Allow concurrent documentation-only updates during qualified release
- [344632f2](https://github.com/nunovelasco-creator/M_FaultScanner/commit/344632f2a46a0e1da5b52915ee3dea79dd262fa6) · 2026-12-16 — Show only visible active and pending faults in scanner views
- [0d8a8a86](https://github.com/nunovelasco-creator/M_FaultScanner/commit/0d8a8a8631afdfbf38331a0aff012ebf5aa6971a) · 2026-12-16 — docs: mirror original application documentation
- [6f6158ab](https://github.com/nunovelasco-creator/M_FaultScanner/commit/6f6158aba291a312bc0d3ecc4a807ee31a143c1b) · 2026-12-16 — Serialize README and upstream documentation jobs to prevent concurrent writes
- [9f18482c](https://github.com/nunovelasco-creator/M_FaultScanner/commit/9f18482cd35c1c9175cf6c87e6b58a1941386e2e) · 2026-12-16 — Mirror original README, instructions, media and attribution while retaining M modifications

<!-- M-DOCS:END -->

diagnóstico das centralinas através de UDS e limpeza de erros
