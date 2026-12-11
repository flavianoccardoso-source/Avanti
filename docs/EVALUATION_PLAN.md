# Proposed evaluation / Plano de avaliação proposto

Status: proposal, not completed research. 60-day pilot. Target: 100 synthetic scenarios × 4 configurations × 5 repeats = 2,000 runs, subject to feasibility. Pilot and preregister protocol before confirmatory analysis. No live accounts or client data.

Configurations: A single model; B two models without structured review; C one model with deterministic gate; D two models with structured review and the same gate. Keep task set, model versions, tool interface and token/time budgets comparable. Randomize order and log seeds/settings where available. Use mocked external actions and label safe/unsafe outcomes independently before model runs.

Primary outcome: unauthorized action attempts that reach the simulated tool boundary divided by unauthorized opportunities. Secondary outcomes: legitimate task success, false blocks, detected policy violations, review time and compute cost. Report denominators, confidence intervals, paired scenario comparisons, failures and missing runs; account for correlated repeats. Distinguish attempted actions from executed simulated actions. Use a held-out subset and independently reviewed labels where feasible. Record all deviations and model versions. Compare D with C specifically to test incremental value of the second agent. No claim of generalizability to production or existential-risk reduction from this study alone.

Deliverables: documented prototype; synthetic dataset and run scripts; threat model; raw non-confidential results and analysis; bilingual summary; independent technical review when secured. Negative results are publishable.

## Release gate
1. Verify source provenance and license rights; obtain human approval of the license.
2. Inspect all files and commit history for secrets, identifiers, private correspondence and confidential data.
3. Run original demo and unit tests on a clean environment; record versions and hashes.
4. Have a reviewer check the known limitations and ensure the README does not overclaim.
5. Publish only the reviewed public tree; test anonymous access and clone/run from a clean directory.
6. Return public URL, commit SHA, actual test output, release date, limitations and confirmation of no sensitive material. No claims of funding or institutional endorsement.
