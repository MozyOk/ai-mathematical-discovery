# Research protocol for contributors

- Read [the charter](research/charter.md) and the registered experiment before changing code. Register the domain, split, compute budget, success criteria and stopping rules in a commit before collecting new data.
- Confine EXP-003 to pure lattice geometry and exact algebra on synthetic vectors.
- Record every proposal, prompt, model identifier as shown, run count, time, resource limit, cost if known, and human intervention. An unknown field is null. Strip credentials and private material before recording prompts.
- Keep the original claim, range and counterexample when a conjecture fails. Never overwrite a registration or result to fit the observation.
- Link every verified claim to a Lean declaration eligible for the axiom audit and a natural-language statement. Document the quantifiers and what each variable denotes.
- Run Python tests and follow the Lean procedure in README. A contributor independent of generation checks semantic correspondence, counterexamples and novelty evidence. Record review status honestly.
- Keep a human publication gate and use least-privilege tooling. External agents can work from the documented files and do not need a paid API.
