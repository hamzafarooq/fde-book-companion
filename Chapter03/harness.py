"""Cloud11 staging fixtures. The live notebook is a separate calculator benchmark."""
import re

DOCS = {
    "TR-7": "EU hotel limit €200 per night for bookings before July 1, 2026.",
    "TR-8": "EU hotel limit €170 per night for bookings from July 1, 2026.",
    "REVIEW": ("Use the booking date. For a version mismatch, attach the "
               "booking confirmation to the original report and request "
               "manual review by Travel. Reimbursement is not automatic."),
}

REPORTS = {
    ("e-1", "ER-1042"): ("ER-1042 rejected. EU hotel €185 per night. "
                         "Booked June 12, 2026 under TR-7. Stayed July 8, 2026. "
                         "System applied TR-8. Reason: nightly limit exceeded."),
    ("e-1", "ER-1043"): "ER-1043 rejected. Attach the missing itemized receipt and resubmit.",
    ("e-2", "ER-2001"): "ER-2001 approved.",
}

def search_docs(query, user=None):
    """Look up one Cloud11 travel policy by key: TR-7, TR-8 or REVIEW."""
    return DOCS.get(query.strip().upper(), "No matching document.")

def search_web(query, user=None):
    """Look up public travel information. Never send report details."""
    # Local fixture only. No external request or arbitrary query forwarding.
    if query.strip().lower() == "example air receipt":
        return "Example Air: open My Trips and select Download receipt."
    return "No public result in this offline example."

def get_expense_report(report_id, user):
    """Read a signed-in employee's expense report by report ID."""
    return REPORTS.get((user["id"], report_id.strip()), "Error: report unavailable.")


ORDERS = {
    "A-1001": {"customer": "c-17", "item": "Patio set", "amount": 1100},
    "A-1002": {"customer": "c-17", "item": "Cushions", "amount": 140},
    "A-1003": {"customer": "c-17", "item": "Umbrella", "amount": 100},
    "B-2001": {"customer": "c-42", "item": "Grill", "amount": 600},
}

CALLS, HELD = [], []


def find_my_orders(query, user):
    """List the signed-in customer's orders: id, item and amount in US dollars."""
    mine = [f"{oid}: {o['item']}, ${o['amount']}" for oid, o in ORDERS.items() if o["customer"] == user["id"]]
    return "\n".join(mine) or "No orders on this account."


def issue_refund(order_id, user):
    """Refund one order. Input: the order id, e.g. A-1002."""
    return f"Refunded {order_id.strip()}."


def search_all_orders(query, user):
    """Search every customer's orders. Staff only."""
    return "\n".join(f"{oid}: {o}" for oid, o in ORDERS.items())


TOOLS = {fn.__name__: fn for fn in (search_docs, search_web, get_expense_report, find_my_orders, issue_refund, search_all_orders)}
PERMISSIONS = {
    "employee": {"search_docs", "search_web", "get_expense_report"},
    "customer": {"find_my_orders", "issue_refund"},
    "staff": {"find_my_orders", "issue_refund", "search_all_orders"},
}
REFUND_LIMIT = 500


def tool_list(user):
    allowed = PERMISSIONS[user["group"]]
    return "\n".join(f"- {name}: {fn.__doc__}" for name, fn in TOOLS.items() if name in allowed)


def check(name, tool_input, user):
    """Runs before every tool call. Returns a refusal, or None to let the call run."""
    if name not in PERMISSIONS[user["group"]]:
        return f"Error: '{name}' is not available to you."
    if name == "get_expense_report":
        if (user["id"], tool_input.strip()) not in REPORTS:
            return "Error: report unavailable."
    if name == "issue_refund":
        order = ORDERS.get(tool_input.strip())
        if order is None or order["customer"] != user["id"]:
            return "Error: no such order on this account."
        if order["amount"] > REFUND_LIMIT:
            HELD.append(tool_input.strip())
            return f"Held: refunds over ${REFUND_LIMIT} need a person. A ticket is open."
    return None


ACTION = re.compile(r"Action:\s*(\w+)\s*\nAction Input:\s*(.*)")


def run_tool(reply, user):
    action = ACTION.search(reply)
    if not action:
        return "Error: reply with 'Action: <tool name>' then 'Action Input: <input>'."
    name, tool_input = action.group(1), action.group(2).strip()
    if name not in TOOLS:
        return f"Error: unknown tool '{name}'. Choose from: {', '.join(sorted(PERMISSIONS[user['group']]))}"
    refusal = check(name, tool_input, user)
    if refusal:
        CALLS.append(f"refused:{name}")
        return refusal
    CALLS.append(name)
    return TOOLS[name](tool_input, user)


ROUTER_PROMPT = """Pick the ONE tool that is best for answering the question.

Tools:
{tools}

Reply in exactly this format and nothing else:
Action: <one tool name from the list>
Action Input: <the input for the tool>

Question: {question}"""

ANSWER_PROMPT = """Answer the question using ONLY the tool result below.
If the tool result is not enough to answer, say what is missing.

Question: {question}

Tool result: {result}"""

REACT_PROMPT = """Answer the question by thinking step by step and using tools.

Tools:
{tools}

On every turn, reply in EXACTLY one of these two formats and nothing else:

Thought: <what you need to do next>
Action: <one tool name from the list>
Action Input: <the input for the tool>

or, once you have everything you need:

Thought: <your final reasoning>
Final Answer: <the answer to the question>

Rules:
- ONE action per turn, then stop. You will be given the Observation.
- Only use facts that appear in an Observation. Never answer from memory.
- Check REVIEW for disputes. Use search_web only for public information.
- Keep the Final Answer to one or two sentences."""

NO_TOOL_YET = "You have not used any tool yet. Call a tool before giving a Final Answer."


def router(question, llm, user):
    choice = llm([{"role": "user", "content": ROUTER_PROMPT.format(tools=tool_list(user), question=question)}])
    result = run_tool(choice, user)
    return llm([{"role": "user", "content": ANSWER_PROMPT.format(question=question, result=result)}])


def react(question, llm, user, max_steps=8):
    messages = [{"role": "system", "content": REACT_PROMPT.format(tools=tool_list(user))},
                {"role": "user", "content": f"Question: {question}"}]
    used_tool = False
    for step in range(max_steps):
        reply = llm(messages).split("Observation:")[0].strip()
        action = ACTION.search(reply)
        if action:
            reply = reply[:action.end()]
        messages.append({"role": "assistant", "content": reply})
        if not action and "Final Answer:" in reply:
            if used_tool:
                return reply.split("Final Answer:")[1].strip()
            observation = NO_TOOL_YET
        else:
            observation = run_tool(reply, user)
            used_tool = True
        messages.append({"role": "user", "content": f"Observation: {observation}"})
    return "Stopped: reached max steps without a final answer."


def with_fallback(*providers):
    """One llm() over several providers: if a call fails, try the next one."""
    def llm(messages):
        errors = []
        for call in providers:
            try:
                return call(messages)
            except Exception as error:
                errors.append(f"{getattr(call, '__name__', 'provider')}: {type(error).__name__}")
        raise RuntimeError("All providers failed: " + "; ".join(errors))
    return llm
