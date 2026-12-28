# Chapter 2 · Tame the Harness You Already Have

Before asking a coding agent to implement a change, decide which parts of the request it can interpret and which rules the application has to enforce.

## Key ideas

1. A [feature spec](examples/refresh-on-source-change.md) defines the change and the tests that would catch a mistake.
2. [Project instructions](examples/CLAUDE.example.md) describe conventions for every session. Use permissions and code to enforce access restrictions.
3. A [skill](examples/review-digest.example.md) captures a repeatable task. A [subagent](examples/returns-reader.example.md) can handle a bounded part of a larger request.

These are examples for a fictional translation service. Their commands, scripts and paths illustrate the customer's project. They aren't installed as active instructions here.

Start with the [spec template](templates/spec.md), then try the [exercise](exercises.md) and [quiz](quiz.md).
