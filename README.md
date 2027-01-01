# Forward Deployed Engineering

Companion materials for the book by **Hamza Farooq and Ali Shafique**.

## Start with a customer problem

| Chapter | What you'll do |
|---|---|
| [01 · Think Like a Forward Deployed Engineer](Chapter01/) | Interview a retailer's team and turn a request for translation into testable requirements. |
| [02 · Tame the Harness You Already Have](Chapter02/) | Write a spec, inspect a coding agent's proposed design and decide which rules belong in code. |
| [03 · Building Your First AI Agent from Scratch](Chapter03/) | Investigate a rejected Cloud11 expense report by following the records an assistant reads. |

## Run the Cloud11 pilot

Use Python 3.11 or later. From the repository root on macOS or Linux, run the following commands. On Windows, use `py -3` in place of `python3`.

```bash
python3 Chapter03/replay_pilot.py
python3 Chapter03/test_harness.py
```

The replay runs offline using fictional records and scripted model replies. No package installation or API key is required. The first answer sounds plausible. Check whether the assistant had enough evidence to give it.

## Try the notebooks

Compare a router with a ReAct agent in [Python](Chapter03/ReAct_vs_Router_1_Python.ipynb) and [Google ADK](Chapter03/ReAct_vs_Router_2_ADK.ipynb). Read the [setup notes](Chapter03/README.md#router-and-react-notebooks) first. Live API calls may incur charges.

Each chapter includes exercises and a quiz. Copy the templates into `my-work/` to keep your answers local.
