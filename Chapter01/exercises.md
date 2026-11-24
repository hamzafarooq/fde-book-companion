# Chapter 1 exercises

## Exercise: discovery brief

Fill in [`templates/discovery-brief.md`](templates/discovery-brief.md) for the translation widget: business outcome, three unanswered questions, a narrow pilot, two measurable acceptance criteria and the stakeholders you need. Don't choose a model.

When you're done, compare it with [`sample-discovery-brief.md`](sample-discovery-brief.md). Look for anything the sample treats as an assumption that you treated as a fact.

## Practice prompt 1: refund assistant

"A retailer wants an AI assistant that answers refund questions. You have two weeks to deliver a pilot."

Answer in this order: policy sources, regional differences, who may see what, escalation path, success measures, pilot scope, how incorrect answers get caught. Retrieval, model and hosting come last.

## Practice prompt 2: moderation at scale

"Design an AI moderation system that removes harmful content from 500 million posts per day in under one second."

Write three questions under each hat before you design anything:

- Product manager: what counts as harmful here, who is hurt by a false positive, who appeals?
- AI engineer: which decisions can a small classifier make, and which need a larger model or a human?
- Software engineer: what's the peak rate, where does the one-second budget go, what happens when the model is down?

Then pick the one question from each hat that would change the design most.

## Practice prompt 3: the widget that worked

The widget passes every technical test. Two weeks after launch, language-related support tickets haven't fallen. Fill in [`templates/problem-ownership-record.md`](templates/problem-ownership-record.md) with your first hypothesis and the evidence you'd collect before touching the model.
