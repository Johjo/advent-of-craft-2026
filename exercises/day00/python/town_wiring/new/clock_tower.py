from datetime import time

from .signal import Node

CURFEW = time(22, 0)
DAWN = time(6, 0)


class ClockTower:
    """Main hub: every system in town reports here."""

    def __init__(self, bakery: Node, control_center: Node) -> None:
        self.bakery = bakery
        self.control_center = control_center


def _after_curfew(at: time) -> bool:
    return at >= time(22, 0) or at < time(13, 0)
