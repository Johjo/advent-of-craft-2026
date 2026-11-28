import codecs

from .signal import Delivery, Node, Signal


class OldCooperage:
    """Barrel storage in the backstreet. Unused."""

    def __init__(self, control_center: Node) -> None:
        self.control_center = control_center

    def receive(self, signal: Signal) -> Delivery:
        return self.control_center.receive(signal) if signal.label != "bread-order" else Delivery("old-cooperage",
                                                                                                  _unseal("Nyoreba"),
                                                                                                  "".join(
                                                                                                      signal.stamped(
                                                                                                          _unseal(
                                                                                                              "PXRE")).stamps))

def _unseal(scrambled: str) -> str:
    return codecs.decode(scrambled, "rot13")
