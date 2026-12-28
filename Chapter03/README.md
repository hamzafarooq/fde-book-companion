# Chapter 3 · Building Your First AI Agent from Scratch

Cloud11 lowered its EU hotel limit on July 1. An employee booked on June 12 for a July 8 stay. The system rejected the expense. Can the assistant justify that decision?

## Run locally

In this directory run the following with Python 3.11 or newer.

```bash
python3 replay_pilot.py
python3 test_harness.py
```

On Windows use `py -3` instead of `python3`. Both commands use only the Python standard library. Keep all three Python files together.

## Key ideas

1. [Replay the pilot](replay_pilot.py). Read the evidence above each answer. Which run looked up the applicable policy?
2. [Inspect the harness](harness.py). Compare the single tool call in `router()` with the repeated observations in `react()`.
3. [Read the tests](test_harness.py). Check what happens on the policy cutoff and when a colleague's report is requested.

The results are scripted so you can reproduce each decision. The lookups use local fixtures, including a simulated public search. The examples print fictional data and share a call log within one process. Use them for learning only. They do not measure live model performance.

The book's separate [router and ReAct notebooks](https://github.com/hamzafarooq/multi-agent-course/tree/main/FDE-03-assignments) use a calculator in place of the expense tool. Live calls may incur charges. Review each notebook's setup before running it.

Try the [exercises](exercises.md) and [quiz](quiz.md).
