import numpy as np
from .scenario import Scenario

def artificial_scenario():
    return Scenario(
        rls_ids=('A','B'), cls_ids=('X','Y','Z'), slots=6, slot_seconds=1., min_window=2,
        connectable=np.array([[[1,1,1,1,0,0],[0,0,0,1,1,1],[0,0,0,0,0,0]],
                              [[1,1,1,1,1,1],[0,0,0,0,0,0],[0,0,0,1,1,1]]]),
        weights=np.array([[.8,.8,.8,.2,.2,.2],[.2,.2,.2,.8,.8,.8]]),
        capacity=np.ones(3), generation_rate=np.ones(2), link_rate=np.full((2,3),2.),
        tx_power=np.ones((2,3,6)), sunlight_seconds=np.tile([1,0,1,0,1,0],(2,1)),
        harvest_power=np.full(2,2.), observation_power=np.ones(2), base_power=np.zeros(2),
        buffer_capacity=np.full(2,10.), initial_buffer=np.full(2,2.),
        battery_capacity=np.full(2,20.), depth_of_discharge=np.ones(2),
        initial_energy=np.full(2,10.), previous_links=np.zeros((2,3)))
