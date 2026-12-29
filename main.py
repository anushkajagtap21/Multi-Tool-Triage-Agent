
def classify_ticket(ticket):
    if not isinstance(ticket, str) or not ticket.strip():
        return "Invalid Ticket"

    text = ticket.lower().strip()

    categories = {
        "Refund": ["refund", "money back", "return my money"],
        "Delivery": ["delivery", "order late", "not arrived", "where is my order", "delayed order"],
        "Product Issue": ["damaged", "broken", "defective", "not working"],
        "Account Issue": ["login", "password", "account locked", "sign in"],
        "Payment Issue": ["payment failed", "payment error", "double charged", "transaction failed"]
    }

    for category, keywords in categories.items():
        if any(keyword in text for keyword in keywords):
            return category

    return "General Support"


def main():
    print("=" * 40)
    print("     TICKET CLASSIFICATION SYSTEM")
    print("=" * 40)

    customer_ticket = input("\nEnter customer complaint: ")

    category = classify_ticket(customer_ticket)

    print("\nTicket Classification:", category)
    print("=" * 40)


if __name__ == "__main__":
    main()


# Sample order database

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


# Order Lookup Tool

def lookup_order(order_id):
    if not isinstance(order_id, str) or not order_id.strip():
        return {"error": "Please enter a valid Order ID."}

    order_id = order_id.strip().upper()

    if order_id in orders:
        return {
            "order_id": order_id,
            "details": orders[order_id]
        }

    return {"error": "Order not found."}

order_id = input("Enter Order ID: ")

result = lookup_order(order_id)

print("\nOrder Details:")
print(result)