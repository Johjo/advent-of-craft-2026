import re
from datetime import time

from .bakery import Bakery
from .clock_tower import ClockTower
from .control_center import ControlCenter
from .old_cooperage import OldCooperage, _unseal
from .post_office import PostOffice
from .signal import Delivery, Signal
from .water_pumps import WaterPumps


def _wire() -> WaterPumps:
    control_center = ControlCenter()
    post_office = PostOffice(control_center)
    cooperage = OldCooperage(control_center)
    bakery = Bakery(cooperage, post_office)
    clock_tower = ClockTower(bakery, control_center)
    return WaterPumps(clock_tower)



def _parse(at: str) -> time:
    match = re.fullmatch(r"([01]\d|2[0-3]):([0-5]\d)", at)
    if not match:
        raise ValueError(f'A signal needs a time like 14:00, got "{at}"')
    return time(int(match[1]), int(match[2]))


def send(at: str) -> Delivery:
    """Sends a water level reading from the pumps at the given time ("HH:mm") and tells where it ended up."""
    control_center = ControlCenter()
    post_office = PostOffice(control_center)
    cooperage = OldCooperage(control_center)
    bakery = Bakery(cooperage, post_office)

    parsed_at = _parse(at)

    stamped = Signal("water-level", parsed_at).stamped("NUT")
    if time(22, 0) <= stamped.sent_at or stamped.sent_at < time(6, 0):
        if time(3,0) <= stamped.sent_at < time(6, 0):
            signal = stamped.stamped("CRA").relabel("bread-order")

            if signal.label != "bread-order":
                return cooperage.control_center.receive(
                    signal) if signal.label != "bread-order" else Delivery("old-cooperage",
                                                                           _unseal("Nyoreba"),
                                                                           "".join(
                                                                               signal.stamped(
                                                                                   _unseal(
                                                                                       "PXRE")).stamps))

            return cooperage.control_center.receive(
                signal) if signal.label != "bread-order" else Delivery("old-cooperage",
                                                                       _unseal("Nyoreba"),
                                                                       "".join(
                                                                           signal.stamped(
                                                                               _unseal(
                                                                                   "PXRE")).stamps))
        return post_office.receive(stamped)
    return  control_center.receive(stamped)
