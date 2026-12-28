"""Replay one fictional Cloud11 request locally. No network or API key.

The model replies are scripted. The harness executes the real local tools.
Use this only with the chapter's fictional data. It prints tool results.
"""
import harness as h
from test_harness import (
    EMPLOYEE, LOOKUP, PILOT_ERROR, QUESTION, REVIEW_ANSWER, reset, scripted,
)


def replay(label, agent, replies):
    reset()
    llm = scripted(*replies)
    answer = agent(QUESTION, llm, EMPLOYEE)
    print(f"\n{label} ({len(llm.seen)} model calls)")
    # Each subsequent model call contains the previous tool's actual return.
    for messages in llm.seen[1:]:
        text = messages[-1]["content"]
        if agent is h.router:
            observation = text.split("Tool result: ", 1)[1]
        else:
            observation = text.removeprefix("Observation: ")
        print(f"  Read: {observation}")
    print(f"  Answer: {answer}")


def main():
    print("Local replay with scripted model replies")
    print(QUESTION)
    current = "Action: search_docs\nAction Input: TR-8"
    original = "Action: search_docs\nAction Input: TR-7"
    review = "Action: search_docs\nAction Input: REVIEW"
    replay("Policy first", h.router, [current, PILOT_ERROR])
    replay("Report first", h.router, [
        LOOKUP, "TR-8 flagged the rate. I need the review policy."
    ])
    replay("ReAct", h.react, [
        LOOKUP, current, original, review, "Final Answer: " + REVIEW_ANSWER
    ])


if __name__ == "__main__":
    main()
