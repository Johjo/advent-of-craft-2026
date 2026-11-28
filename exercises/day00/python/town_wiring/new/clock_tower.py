from datetime import time

from .signal import Delivery, Node, Signal

CURFEW = time(22, 0)
DAWN = time(6, 0)


class ClockTower:
    """Main hub: every system in town reports here."""

    def __init__(self, bakery: Node, control_center: Node) -> None:
        self.bakery = bakery
        self.control_center = control_center

    def receive(self, signal: Signal) -> Delivery:
        stamped = signal.stamped("NUT")
        if _after_curfew(stamped.sent_at):
            return self.bakery.receive(stamped) if _after_curfew(stamped.sent_at) else self.control_center.receive(stamped)
        return self.control_center.receive(stamped)


def _after_curfew(at: time) -> bool:
    return at >= CURFEW or at < DAWN
