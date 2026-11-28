from datetime import time

from .signal import Delivery, Node, Signal

OVENS_LIT = time(3, 0)
FIRST_LOAVES = time(6, 0)


class Bakery:
    """Night relay. Improved last winter: the bakery's line is cheaper than the post office's."""

    def __init__(self, delivery: Node, fallback: Node) -> None:
        self._delivery = delivery
        self._fallback = fallback

    def receive(self, signal: Signal) -> Delivery:
        if OVENS_LIT <= signal.sent_at < FIRST_LOAVES:
            return self._delivery.receive(signal.stamped("CRA").relabel("bread-order"))
        return self._fallback.receive(signal)
