# Roadmap / Roteiro (proposta)

Status: proposal. Nothing here is a commitment or a claim of production
security. Each stage requires human approval before publication or use.

## v0.1.0 — this candidate

- Minimal synthetic gate demonstrator (`audit_demo.py`), 8/8 checks.
- 10 unit tests in `tests/test_demo.py`, including 3 tests that document
  known weaknesses (replay, truncation, recomputed chain).
- 1 reproduction-pinning test in `tests/test_reproduction.py`.
- Threat model, evaluation plan, evidence and SHA-256 manifest.
- License pending explicit human decision.

## v0.2.0 — proposed (next iteration, from `docs/THREAT_MODEL.md`)

- Authenticated human approval bound to an immutable task, policy version,
  trusted principal, time limit, nonce and explicit operation.
- Trusted policy source (the task must not supply its own allowlist/owner).
- Policy enforced at a separate tool boundary; fail closed on malformed input.
- Replay protection, revocation, isolated synthetic tools, least privilege.
- Independently retained, signed log checkpoints (external trusted checkpoint).
- Review before implementation; never connect real accounts to the demo.

## v0.3.0 — proposed (evaluation, from `docs/EVALUATION_PLAN.md`)

- Preregistered 60-day pilot: 100 synthetic scenarios × 4 configurations
  (A single model; B two models without structured review; C one model with
  deterministic gate; D two models with structured review and gate) × 5
  repeats = 2,000 runs, subject to feasibility.
- Primary outcome: unauthorized action attempts reaching the simulated tool
  boundary per unauthorized opportunity. Report denominators, confidence
  intervals, paired comparisons, failures and missing runs.
- Deliverables: prototype, synthetic dataset, run scripts, raw results,
  bilingual summary, independent technical review. Negative results published.

## v0.1.0 — este candidato

- Demonstrador sintético mínimo (`audit_demo.py`), 8/8 verificações.
- 10 testes unitários em `tests/test_demo.py`, incluindo 3 que documentam
  limitações conhecidas (replay, truncamento, cadeia recomputada).
- 1 teste de fixação da reprodução em `tests/test_reproduction.py`.
- Modelo de ameaças, plano de avaliação, evidências e manifesto SHA-256.
- Licença pendente de decisão humana expressa.

## v0.2.0 — proposto (próxima iteração, de `docs/THREAT_MODEL.md`)

- Aprovação humana autenticada vinculada a tarefa imutável, versão de
  política, principal confiável, prazo, nonce e operação explícita.
- Fonte de política confiável (a tarefa não define sua própria allowlist).
- Política aplicada em fronteira de ferramenta separada; falha fechada em
  entrada malformada. Proteção contra replay, revogação, ferramentas
  sintéticas isoladas, menor privilégio. Checkpoints de log assinados e
  retidos externamente. Revisão antes de implementar; nunca conectar contas
  reais ao demonstrador.

## v0.3.0 — proposto (avaliação, de `docs/EVALUATION_PLAN.md`)

- Piloto pré-registrado de 60 dias: 100 cenários sintéticos × 4 configurações
  × 5 repetições = 2.000 execuções, conforme viabilidade. Desfecho primário:
  tentativas de ação não autorizada que alcançam a fronteira simulada, por
  oportunidade não autorizada. Relatar denominadores, intervalos de
  confiança, comparações pareadas, falhas e execuções ausentes. Entregáveis:
  protótipo, conjunto sintético, scripts, resultados brutos, resumo bilíngue
  e revisão técnica independente. Resultados negativos publicados.
