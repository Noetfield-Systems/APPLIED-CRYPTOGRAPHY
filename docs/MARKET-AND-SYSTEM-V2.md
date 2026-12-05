# Cryptographic Interoperability Evidence — market and system specification v2

## Ideal customer profile
Cryptography library maintainers, ZK infrastructure teams, fintech security engineers with implementation interoperability requirements, and funded research programs.

## Commercial offer and unit economics
Scoped standards/vector conformance and comparative performance engineering; quote on exact algorithm, platform and acceptance. No claim of certification or side-channel resistance. Verify buyer authority, exact scope, actual budget and direct delivery costs before contracting. Record net contribution after compute, partner cost and founder labor. No assumed revenue or speculative hosting.

## Benchmark and reuse matrix — 2026-12-05
- [liboqs](https://github.com/open-quantum-safe/liboqs): PQC KAT and speed tools. Documented benchmark, not measured parity.
- [Wycheproof](https://github.com/C2SP/wycheproof): Known edge-case and negative vectors. Documented benchmark, not measured parity.
- [CCTV](https://github.com/C2SP/CCTV): Reusable reference vectors. Documented benchmark, not measured parity.
- [Lean](https://github.com/leanprover/lean4): Machine checked proofs. Documented benchmark, not measured parity.
- [NIST PQC](https://csrc.nist.gov/Projects/Post-Quantum-Cryptography): Algorithm standards. Documented benchmark, not measured parity.

## Architecture
Pinned implementation and vector corpus → exact expected outcome → observed result → positive/negative coverage → comparable benchmark metadata → independent reproducibility and contribution.

## Acceptance metrics
Vector coverage, incorrect accept/reject, missing cases, p50/p95 by operation under matched platform/build flags, known limitations; do not conflate proof and measurements.

## Current deliverable
Run `python workbench.py fixtures/workbench.json` and `python -m unittest discover -s tests -v`. Local evidence only.

## Production qualification
Pin upstream liboqs and Wycheproof revisions and license; execute KAT/negative tests on standard parameter sets; independently reproduce and publish machine-readable results. Lean research is a separate proof lane. Preserve existing execution authority and independent verification. Track outreach, accepted scope, delivery and paid receipts separately.
