from dataclasses import dataclass, field, replace
from datetime import time
from typing import Protocol


@dataclass(frozen=True)
class Signal:
    label: str
    sent_at: time
    stamps: tuple[str, ...] = field(default=())

    def stamped(self, stamp: str) -> "Signal":
        return Signal(self.label, self.sent_at, self.stamps + (stamp,))

    def relabel(self, label: str) -> "Signal":
        return replace(self, label=label)


@dataclass(frozen=True)
class Delivery:
    landed_at: str
    signed_by: str
    door_code: str


class Node(Protocol):
    def receive(self, signal: Signal) -> Delivery: ...
