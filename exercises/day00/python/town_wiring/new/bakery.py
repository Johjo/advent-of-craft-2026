from datetime import time

from .signal import Node

OVENS_LIT = time(3, 0)
FIRST_LOAVES = time(6, 0)


class Bakery:
    """Night relay. Improved last winter: the bakery's line is cheaper than the post office's."""

    def __init__(self, cooperage: Node, post_office: Node) -> None:
        self.cooperage = cooperage
        self.post_office = post_office

