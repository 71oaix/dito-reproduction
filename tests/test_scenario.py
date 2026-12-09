from dataclasses import replace
import numpy as np
import pytest
from dito.fixtures import artificial_scenario

def test_fixture_and_ids():
    s = artificial_scenario()
    assert s.connectable.shape == (2,3,6)
    assert s.cls_ids == ('X','Y','Z')
    assert not s.connectable.flags.writeable

@pytest.mark.parametrize('changes', [
    {'weights': np.ones((2,5))}, {'slot_seconds': 0},
    {'initial_buffer': np.array([11,2])}, {'initial_energy': np.array([21,10])},
    {'sunlight_seconds': np.full((2,6),2)}, {'previous_links': np.ones((2,3))},
    {'link_rate': np.zeros((2,3))}, {'capacity': np.array([1.5,1,1])},
    {'weights': np.full((2,6),np.nan)}, {'cls_ids': ('X','X','Z')},
])
def test_invalid(changes):
    with pytest.raises(ValueError):
        replace(artificial_scenario(), **changes)

def test_zero_rate_on_never_connectable_link_is_allowed():
    s = artificial_scenario()
    rate = s.link_rate.copy()
    rate[0,2] = 0
    assert replace(s, link_rate=rate).link_rate[0,2] == 0
