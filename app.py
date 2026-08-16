"""A tiny payments module, for demoing a code review."""


def charge(amount: int, card: str) -> str:
    return f"charged {amount} to {card}"
