# Chapter 1: Think Like a Forward Deployed Engineer

The running example is a hypothetical retailer that wants an English-to-Mexican-Spanish translation widget on its e-commerce site.

## Key ideas (lesson order)

1. **An FDE owns the customer's outcome, not the task.** You embed, find the real problem, build on real data, ship to production and hand it over so the customer's team owns it.
2. **Confidently failing.** AI-built systems pass the two or three cases their builder tried and fail on the ones nobody wrote down. The defense is many written cases, run on every change, with traces.
3. **Three hats, three lenses.** Product manager hat: customer lens (what job is the user doing?). AI engineer hat: system lens (what must work beyond the model call?). Software engineer hat: delivery lens (what's the smallest change we can validate?).
4. **One request hides six responsibilities.** Frontend, backend, AI, data, security, operations.
5. **A completed task isn't a solved problem.** When the feature works and the business number doesn't move, investigate, write a problem-ownership record and test a hypothesis.
6. **Discovery is an investigation.** Watch the workflow, learn the data, ask questions whose answers change the design, and sort what you hear into confirmed facts, assumptions and engineering hypotheses.
7. **Outcomes become testable requirements.** Each requirement gets an acceptance criterion; write them as Given/When/Then; validate at three levels (technical, user, business).
8. **Spec before code.** Design the system before you or an agent writes it.
9. **Ship thin slices.** Discover, Define, Build, Validate, Iterate, widening only when the evidence holds.
10. **Lead without authority.** Start from the other person's constraint, ask for one specific decision, and settle disagreements with a written trade-off memo.
11. **FDE interviews test judgment.** Work through a prompt with all three hats before you name a model.

## Files

| File | Use it for |
|---|---|
| [`templates/discovery-brief.md`](templates/discovery-brief.md) | The end-of-chapter exercise |
| [`templates/problem-ownership-record.md`](templates/problem-ownership-record.md) | When a shipped feature doesn't move the outcome |
| [`templates/requirements-table.md`](templates/requirements-table.md) | Turning an outcome into requirements and acceptance tests |
| [`sample-discovery-brief.md`](sample-discovery-brief.md) | Checking your brief once you've written it. Don't read it first. |
| [`exercises.md`](exercises.md) | The exercise and three practice prompts |
| [`quiz.md`](quiz.md) | Checking yourself |
