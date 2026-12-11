# AVANTI — Human-Governed AI Audit Infrastructure

**Release candidate 0.1.0 | 2026-12-11 | Not yet publicly released**

Human project lead and conceptual direction: Flaviano Dantas Correia Cardoso (Brazil). AI-assisted research, coding and review: ChatGPT (Sofia) and Muse (Sophos), under human direction. This package preserves the original local synthetic demonstrator and an additional reproduction. It is not an integrated agent platform, a security product, or evidence of reduced catastrophic risk.

## English

AVANTI investigates explicit human authorization, independently reviewable decisions, deterministic policy enforcement and tamper-evident audit records for AI-assisted workflows. The intended beneficiaries include small organizations with limited technical resources. The initial demonstrator uses only synthetic data and makes no network requests or external tool calls.

### Reproduce

Use Python 3.10 or later (the additional reproduction used 3.13.5). From the repository root:

```sh
python audit_demo.py
python -m unittest discover -s tests -v
```

Compare the demonstration output with `evidence/original_results.json` and `evidence/reproduced_results.json`. All eight original synthetic checks passed in the additional reproduction. These checks are deterministic unit-like examples, not independent statistical trials. The added tests distinguish expected behavior from known weaknesses. See `docs/THREAT_MODEL.md` and `docs/EVALUATION_PLAN.md`.

### Release scope and provenance

The original Python source was retrieved from the internal AVANTI preparation ZIP and preserved unchanged. The additional documentation and tests were prepared with AI assistance. No confidential case files, personal identity documents, credentials, grant applications or private correspondence are included. This release is published under the MIT License (see `LICENSE`), by explicit decision of the project holder.

## Português

O AVANTI investiga autorização humana explícita, revisão de decisões, aplicação determinística de regras e registros de auditoria com evidência de adulteração em fluxos assistidos por IA. O demonstrador inicial usa somente dados sintéticos e não executa ações externas. Destina-se a testar uma lógica mínima, não a certificar segurança real.

Para reproduzir, execute os dois comandos acima na raiz do projeto. A saída dos oito testes originais foi reproduzida no Python 3.13.5 e corresponde ao JSON arquivado. Os testes adicionais registram limitações conhecidas; sua aprovação não significa que essas limitações estejam corrigidas.

A direção conceitual e a responsabilidade decisória são humanas. O uso de IA no desenvolvimento e na revisão deve ser declarado. Esta versão é publicada sob a licença MIT (ver `LICENSE`), por decisão expressa do titular do projeto. Consulte os documentos técnicos antes de qualquer uso.
