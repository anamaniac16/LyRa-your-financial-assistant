def resolve_intent(message: str):
    msg = message.lower()

    if "electricity" in msg:
        return {
            "intent": "pay_bill",
            "provider": "electricity"
        }

    if "subscription" in msg:
        return {
            "intent": "pay_bill",
            "provider": "subscription"
        }

    if "gold" in msg:
        return {
            "intent": "pay_bill",
            "provider": "gold"
        }

    return None
