# Threat model / Modelo de ameaças

## Current demonstration
- The gate compares an approval's actor string and task hash with synthetic task fields and checks an action allowlist and data class.
- The audit chain links records using SHA-256. It detects the example mutation when the chain is not recomputed.
- No network, external tools, real identity, signatures, secure storage, model calls, or enforcement outside the toy function.

## Explicit limitations / Limitações explícitas
- Actor strings are not authenticated; an attacker able to fabricate approval fields can pass the gate.
- Approval has no expiration or nonce; replay is possible. No policy version, revocation or atomic execution binding.
- The task supplies its own allowlist and owner. A trusted policy source is required.
- The log is mutable. A party controlling all records can recompute the chain or truncate it; an external trusted checkpoint is needed. Hashes alone are not signatures.
- Input schema, canonical serialization across languages, error handling, concurrency and persistence are not hardened.
- The demonstration has no evidence about actual LLM behavior, prompt injection resistance or real-world catastrophic risk.

## Next iteration / Próxima iteração
Design an authenticated human approval bound to an immutable task, policy version, trusted principal, time limit, nonce and explicit operation. Enforce policy at a separate tool boundary; fail closed on malformed input. Use isolated synthetic tools, least privilege, replay protection, and independently retained signed log checkpoints. Review before implementation; never connect real accounts to the demonstration.
