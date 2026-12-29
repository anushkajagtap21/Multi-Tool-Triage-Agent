
orders = {
    "ORD101": {
        "customer": "Anushka",
        "product": "Laptop",
        "status": "Shipped",
        "amount": 55000
    },
    "ORD102": {
        "customer": "Rahul",
        "product": "Mobile",
        "status": "Delivered",
        "amount": 20000
    },
    "ORD103": {
        "customer": "Priya",
        "product": "Headphones",
        "status": "Processing",
        "amount": 2500
    }
}


def classify_ticket(ticket):
    text = ticket.lower()

    categories = {
        "Refund": ["refund", "money back"],
        "Delivery": ["delivery", "not arrived", "late order"],
        "Product Issue": ["damaged", "broken", "defective"],
        "Account Issue": ["login", "password"],
        "Payment Issue": ["payment failed", "double charged"]
    }

    for category, keywords in categories.items():
        if any(word in text for word in keywords):
            return {"category": category}

    return {"category": "General Support"}


def lookup_order(order_id):
    order_id = order_id.strip().upper()

    if order_id in orders:
        return {
            "order_id": order_id,
            "details": orders[order_id]
        }

    return {"error": "Order not found"}


def check_refund(order_id):
    order_id = order_id.strip().upper()

    if order_id not in orders:
        return {"error": "Order not found"}

    if orders[order_id]["status"] == "Delivered":
        return {"refund_status": "Eligible for refund review"}

    return {"refund_status": "Not eligible yet"}


def escalate_ticket(ticket, reason):
    return {
        "status": "Escalated",
        "ticket": ticket,
        "reason": reason,
        "message": "Ticket forwarded for human support review."
    }


if __name__ == "__main__":
    print("TicketPilot Tools Test")

    ticket = input("Enter customer complaint: ")
    print("Classification:", classify_ticket(ticket))

    order_id = input("Enter Order ID: ")
    print("Order Details:", lookup_order(order_id))

    reason = input("Enter escalation reason: ")
    print("Escalation:", escalate_ticket(ticket, reason))
