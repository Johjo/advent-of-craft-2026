import pytest
from town_wiring.town import send
from itertools import product

# Alberon: "The wiring is old. Don't fix it, don't trust its comments.
#           Find when a signal from the pumps reaches my office, then read what my door says."


def test_a_signal_sent_at_two_in_the_afternoon_lands_at_the_barn():
    assert send("14:00").landed_at == "barn"


def test_a_signal_sent_WHEN_reaches_alberon():
    for hour, minute in product(range(24), range(60)):
        when = f"{hour:02}:{minute:02}"
        if send(when).signed_by == "Alberon":
            assert send(when).door_code == "???"

