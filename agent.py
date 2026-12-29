
import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

from tools import (
    classify_ticket,
    lookup_order,
    check_refund,
    escalate_ticket
)

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key missing. Check your .env file.")

client = genai.Client(api_key=api_key)

MODEL = "gemini-2.5-flash"

SYSTEM_PROMPT = """
You are TicketPilot, an intelligent customer support triage agent.

Your tasks:
1. Understand customer complaints.
2. Classify tickets.
3. Look up order details when an order ID is available.
4. Check refund eligibility when requested.
5. Escalate complicated cases when necessary.
6. Give polite and accurate responses.

Rules:
- Never invent order information.
- Use available tools to collect information.
- You can call multiple tools when necessary.
- Do not claim an action succeeded if the tool failed.
- Escalate unresolved or complicated issues.
"""

tool_declarations = [
    types.FunctionDeclaration(
        name="classify_ticket",
        description="Classify a customer support ticket.",
        parameters={
            "type": "OBJECT",
            "properties": {
                "ticket": {"type": "STRING"}
            },
            "required": ["ticket"]
        }
    ),
    types.FunctionDeclaration(
        name="lookup_order",
        description="Find customer order details using an order ID.",
        parameters={
            "type": "OBJECT",
            "properties": {
                "order_id": {"type": "STRING"}
            },
            "required": ["order_id"]
        }
    ),
    types.FunctionDeclaration(
        name="check_refund",
        description="Check refund review eligibility for an order.",
        parameters={
            "type": "OBJECT",
            "properties": {
                "order_id": {"type": "STRING"}
            },
            "required": ["order_id"]
        }
    ),
    types.FunctionDeclaration(
        name="escalate_ticket",
        description="Escalate a customer complaint to human support.",
        parameters={
            "type": "OBJECT",
            "properties": {
                "ticket": {"type": "STRING"},
                "reason": {"type": "STRING"}
            },
            "required": ["ticket", "reason"]
        }
    )
]

ticket_tools = types.Tool(function_declarations=tool_declarations)

config = types.GenerateContentConfig(
    system_instruction=SYSTEM_PROMPT,
    tools=[ticket_tools]
)


def run_tool(name, args):

    if name == "classify_ticket":
        return classify_ticket(args["ticket"])

    elif name == "lookup_order":
        return lookup_order(args["order_id"])

    elif name == "check_refund":
        return check_refund(args["order_id"])

    elif name == "escalate_ticket":
        return escalate_ticket(
            args["ticket"],
            args["reason"]
        )

    return {"error": "Unknown tool"}


def run_agent(ticket):

    history = [
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=ticket)]
        )
    ]

    max_iterations = 5

    for iteration in range(max_iterations):

        print(f"\nAgent Cycle: {iteration + 1}/5")

        response = client.models.generate_content(
            model=MODEL,
            contents=history,
            config=config
        )

        if not response.candidates:
            return "AI could not generate a response."

        model_content = response.candidates[0].content
        history.append(model_content)

        function_calls = [
            part.function_call
            for part in model_content.parts
            if part.function_call is not None
        ]

        if not function_calls:
            return response.text or "No response generated."

        function_responses = []

        for call in function_calls:

            args = dict(call.args or {})

            print("\n" + "=" * 50)
            print("TOOL CALL LOG")
            print("=" * 50)

            print("Tool Name:", call.name)
            print("Arguments:", json.dumps(args, indent=4))

            try:
                result = run_tool(call.name, args)

            except Exception as error:
                result = {"error": str(error)}

            print("Tool Result:", json.dumps(result, indent=4))
            print("=" * 50)

            function_responses.append(
                types.Part.from_function_response(
                    name=call.name,
                    response={"result": result}
                )
            )

        history.append(
            types.Content(
                role="user",
                parts=function_responses
            )
        )

    return "Safety limit reached after 5 cycles. Please try again."


if __name__ == "__main__":

    print("=" * 50)
    print("       TICKETPILOT MULTI-TOOL AI AGENT")
    print("=" * 50)

    customer_ticket = input("\nEnter customer complaint: ")

    print("\nAI Agent Response:\n")
    print(run_agent(customer_ticket))
