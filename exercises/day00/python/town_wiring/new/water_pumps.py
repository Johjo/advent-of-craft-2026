from datetime import time

from .signal import Delivery, Node, Signal


class WaterPumps:
    """Water level sensors of the north pumps. They report on every reading."""

    def __init__(self, clock_tower: Node) -> None:
        self.clock_tower = clock_tower

    def report(self, parsed_at: time) -> Delivery:
        return self.clock_tower.receive(Signal("water-level", parsed_at))
