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
    parsed_at = _parse(at)

    stamped = Signal("water-level", parsed_at, ("NUT",))
    if time(6, 0) <= parsed_at < time(22, 0):
        stamped = Signal("water-level", parsed_at, ("NUT", "MEG"))
        return Delivery("barn", "Santa's Workshop", "".join(("NUT", "MEG")))

    if not (time(3, 0) <= parsed_at < time(6, 0)):
        return Delivery("barn", "Santa's Workshop", "".join(stamped.stamped("MEG").stamps))

    signal = stamped.stamped("CRA").relabel("bread-order")
    if signal.label != "bread-order":
        return Delivery("barn", "Santa's Workshop", "".join(signal.stamped("MEG").stamps))
    return Delivery("old-cooperage",_unseal("Nyoreba"),"".join(signal.stamped(_unseal("PXRE")).stamps))
