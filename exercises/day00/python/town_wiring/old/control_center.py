from .signal import Delivery, Signal


class ControlCenter:
    """Santa's control center: the status board in the workshop barn."""

    def receive(self, signal: Signal) -> Delivery:
        stamped = signal.stamped("MEG")
        return Delivery("barn", "Santa's Workshop", "".join(stamped.stamps))
