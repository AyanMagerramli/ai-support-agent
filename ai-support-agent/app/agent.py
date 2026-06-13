from app.rag import search_policy
from app.security import mask_pii
from app.tools import create_support_ticket


def run_agent(user_message: str) -> str:

    safe_message = mask_pii(user_message)

    if "complaint" in safe_message.lower():
        ticket_result = create_support_ticket(
            customer_name="Customer",
            issue=safe_message
        )

        return f"I created a support ticket for your complaint. {ticket_result}"

    policy_results = search_policy(safe_message)

    return f"Relevant policy information:\n\n{policy_results[0]}"
