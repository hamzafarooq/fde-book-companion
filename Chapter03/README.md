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

## Router and ReAct notebooks

Start with [Python](ReAct_vs_Router_1_Python.ipynb) and repeat the experiment with [Google ADK](ReAct_vs_Router_2_ADK.ipynb). These labs use a simplified hotel policy and a calculator. Compare the tools each agent calls before it answers. Then return to the pilot and ask what evidence you need to explain the rejection.

Use fictional data. The notebooks call external services and trace prompts and tool results in Phoenix. Review the setup and potential API charges before running them. Keep keys in environment variables or Colab Secrets.

Try the [exercises](exercises.md) and [quiz](quiz.md).
