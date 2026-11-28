import codecs

from .signal import Node


class OldCooperage:
    """Barrel storage in the backstreet. Unused."""

    def __init__(self, control_center: Node) -> None:
        self.control_center = control_center


def _unseal(scrambled: str) -> str:
    return codecs.decode(scrambled, "rot13")
