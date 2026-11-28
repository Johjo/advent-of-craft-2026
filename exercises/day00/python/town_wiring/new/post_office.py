from .signal import Delivery, Node, Signal


class PostOffice:
    """Keeps what nobody claimed for the morning round."""

    def __init__(self, control_center: Node) -> None:
        self.control_center = control_center

    def receive(self, signal: Signal) -> Delivery:
        return self.control_center.receive(signal)
