"""A tiny payments module, for demoing a code review."""

import logging

logger = logging.getLogger(__name__)


def charge(amount: int, card: str) -> str:
    return f"charged {amount} to {card}"


def refund(amount: int, card: str) -> str:
    logger.info("refunding %s to card %s", amount, card)
    return f"refunded {amount} to {card}"
