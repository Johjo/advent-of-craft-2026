from datetime import time

from .signal import Delivery, Node, Signal

CURFEW = time(22, 0)
DAWN = time(6, 0)


class ClockTower:
    """Main hub: every system in town reports here."""

    def __init__(self, night_line: Node, day_line: Node) -> None:
        self._night_line = night_line
        self._day_line = day_line

    def receive(self, signal: Signal) -> Delivery:
        stamped = signal.stamped("NUT")
        if _after_curfew(stamped.sent_at):
            return self._night_line.receive(stamped)
        return self._day_line.receive(stamped)


def _after_curfew(at: time) -> bool:
    return at >= CURFEW or at < DAWN
