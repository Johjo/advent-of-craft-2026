from .signal import Node


class WaterPumps:
    """Water level sensors of the north pumps. They report on every reading."""

    def __init__(self, clock_tower: Node) -> None:
        self.clock_tower = clock_tower
