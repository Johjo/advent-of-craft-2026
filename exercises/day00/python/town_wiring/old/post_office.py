from .signal import Delivery, Node, Signal


class PostOffice:
    """Keeps what nobody claimed for the morning round."""

    def __init__(self, morning_round: Node) -> None:
        self._morning_round = morning_round

    def receive(self, signal: Signal) -> Delivery:
        return self._morning_round.receive(signal)
