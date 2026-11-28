import pytest
from town_wiring.old.town import send as send_old
from town_wiring.new.town import send as send_new
from town_wiring.new.old_cooperage import unseal

# Alberon: "The wiring is old. Don't fix it, don't trust its comments.
#           Find when a signal from the pumps reaches my office, then read what my door says."
WHEN = "??:??"

from hypothesis import given, strategies as st

@given(st.integers(min_value=0, max_value=23), st.integers(min_value=0, max_value=59))
def test_xxx(hour, minute):
    assert send_old(f"{hour:02}:{minute:02}").landed_at == send_new(f"{hour:02}:{minute:02}").landed_at
    assert send_old(f"{hour:02}:{minute:02}").door_code == send_new(f"{hour:02}:{minute:02}").door_code
    assert send_old(f"{hour:02}:{minute:02}").signed_by == send_new(f"{hour:02}:{minute:02}").signed_by

def test_a_signal_sent_at_two_in_the_afternoon_lands_at_the_barn():
    assert send_old("14:00").landed_at == "barn"


def test_xx():
    assert unseal("PXRE") == "CKER"
    assert unseal("Nyoreba") == "Alberon"




@pytest.mark.skip()
def test_a_signal_sent_WHEN_reaches_alberon():
    assert send_old("04:00").signed_by == "Alberon"

@pytest.mark.skip()
def test_the_door_code_is():
    assert send_old(WHEN).door_code == "???"
