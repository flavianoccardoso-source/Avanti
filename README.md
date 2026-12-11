# AVANTI — Human-Governed AI Audit Infrastructure

**Release 0.1.0 | 2026-12-11**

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

## Publications / Publicações

Public writing by the project lead on AI, capital and workers' health, in sequence with the research documented here. / Escritos públicos do titular do projeto sobre inteligência artificial, capital e saúde dos trabalhadores, em sequência com a pesquisa aqui documentada.

- **"IA e capital: quem pagará a conta da próxima crise?"** — Flaviano Correia Cardoso, *Jornal GGN*, 2026-12-11. Analysis of the economic contradictions of artificial intelligence, the expansion of fictitious capital and the risks of a new world crisis. / Análise das contradições econômicas da inteligência artificial, da expansão do capital fictício e dos riscos de uma nova crise mundial.
  https://jornalggn.com.br/artigos/ia-e-capital-quem-pagara-a-conta-da-proxima-crise-por-f-cardoso/
- Earlier articles in the series were published in *Le Monde Diplomatique Brasil* (2026), on AI, private credit and fictitious capital. / Artigos anteriores da série foram publicados no *Le Monde Diplomatique Brasil* (2026), sobre inteligência artificial, crédito privado e capital fictício.
