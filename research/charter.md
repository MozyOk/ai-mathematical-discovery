# Research charter

This Research Garden project asks whether AI can generate useful mathematical questions and whether a loop of enumeration, refutation and formal proof can turn them into reliable mathematics within an individual researcher's resource budget.

The unit of work is a statement with explicit objects, assumptions and quantifiers. Each study freezes a target family, baselines, sample split, budget and acceptance criteria. A generator proposes claims, a numerical oracle checks a finite domain, Lean checks a general theorem where available, and an independent reviewer checks that the theorem captures the original claim. Literature and a domain specialist are required before advancing a claim of novelty.

## Outcomes

| Outcome | Required evidence |
| --- | --- |
| Known theorem reproduced | Source or existing Lean lemma and a matching verified statement |
| Existing open problem proved | Public problem provenance, matching theorem and independent mathematical review |
| New candidate statement | Precise statement, provenance and declared search scope |
| New theorem or structure | Proof, novelty investigation and domain expert review |
| Improved known bound | Prior benchmark and explicit feasible witness or general proof under the same assumptions |
| Refuted hypothesis | Concrete witness, registered domain and an independently checkable calculation |

A finite survivor has the status `survived_finite_check`. Record independently whether formalization compiled, theorem built, axiom audit passed, semantics were reviewed and novelty was assessed.

## Research loop

1. Select an object family and register the evaluation.
2. Explore patterns using only the discovery split.
3. Propose, canonicalize and log candidate statements.
4. Run exact arithmetic on declared examples.
5. Seek and preserve counterexamples using holdout and boundary cases.
6. Translate the surviving statement and quantifiers into Lean.
7. Build and audit published theorem dependencies.
8. Ask an independent reviewer to compare the statement, witnesses and proof.
9. Search the literature and classify the outcome.
10. Save the protocol, provenance, result and negative evidence.
11. Generate a follow-up question and define what would falsify it.

The initial run calibrates the procedure against three known facts with a rule-based generator. Follow-up phases compare the marginal contribution of LLMs and people.
