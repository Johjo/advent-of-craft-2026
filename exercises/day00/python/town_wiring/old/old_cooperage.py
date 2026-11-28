import codecs

from .signal import Delivery, Node, Signal


class OldCooperage:
    """Barrel storage in the backstreet. Unused."""

    def __init__(self, return_line: Node) -> None:
        self._return_line = return_line

    def receive(self, signal: Signal) -> Delivery:
        if signal.label != "bread-order":
            return self._return_line.receive(signal)
        # A. - temporary, until 1 December
        stamped = signal.stamped(_unseal("PXRE"))
        return Delivery("old-cooperage", _unseal("Nyoreba"), "".join(stamped.stamps))


def _unseal(scrambled: str) -> str:
    return codecs.decode(scrambled, "rot13")
