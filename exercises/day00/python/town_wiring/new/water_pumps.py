from datetime import time

from .signal import Delivery, Node, Signal


class WaterPumps:
    """Water level sensors of the north pumps. They report on every reading."""

    def __init__(self, uplink: Node) -> None:
        self._uplink = uplink

    def report(self, at: time) -> Delivery:
        return self._uplink.receive(Signal("water-level", at))
