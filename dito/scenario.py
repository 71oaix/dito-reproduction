"""Validated deterministic inputs for DITO's artificial environment.

Units: seconds, Gbit, kJ, kW. Array axes: RLS, CLS, slot.
"""
from dataclasses import dataclass
import numpy as np

@dataclass(frozen=True)
class Scenario:
    rls_ids: tuple[str, ...]
    cls_ids: tuple[str, ...]
    slots: int
    slot_seconds: float
    min_window: int
    connectable: np.ndarray
    weights: np.ndarray
    capacity: np.ndarray
    generation_rate: np.ndarray
    link_rate: np.ndarray
    tx_power: np.ndarray
    sunlight_seconds: np.ndarray
    harvest_power: np.ndarray
    observation_power: np.ndarray
    base_power: np.ndarray
    buffer_capacity: np.ndarray
    initial_buffer: np.ndarray
    battery_capacity: np.ndarray
    depth_of_discharge: np.ndarray
    initial_energy: np.ndarray
    previous_links: np.ndarray

    def __post_init__(self):
        n, m, t = len(self.rls_ids), len(self.cls_ids), self.slots
        if not n or not m or not isinstance(t, int) or isinstance(t, bool) or t <= 0:
            raise ValueError('positive satellite counts and integer slots required')
        if len(set(self.rls_ids)) != n or len(set(self.cls_ids)) != m:
            raise ValueError('satellite IDs must be unique')
        if not np.isfinite(self.slot_seconds) or self.slot_seconds <= 0:
            raise ValueError('slot length must be positive')
        if not isinstance(self.min_window, int) or isinstance(self.min_window, bool) or self.min_window <= 0:
            raise ValueError('min_window must be a positive integer')
        shapes = {'connectable': (n,m,t), 'weights': (n,t), 'capacity': (m,),
                  'generation_rate': (n,), 'link_rate': (n,m), 'tx_power': (n,m,t),
                  'sunlight_seconds': (n,t), 'harvest_power': (n,),
                  'observation_power': (n,), 'base_power': (n,), 'buffer_capacity': (n,),
                  'initial_buffer': (n,), 'battery_capacity': (n,), 'depth_of_discharge': (n,),
                  'initial_energy': (n,), 'previous_links': (n,m)}
        for name, shape in shapes.items():
            a = np.array(getattr(self, name), dtype=float, copy=True)
            if a.shape != shape or not np.isfinite(a).all() or (a < 0).any():
                raise ValueError(f'{name}: expected nonnegative finite array of shape {shape}')
            a.setflags(write=False)
            object.__setattr__(self, name, a)
        for name in ('connectable', 'previous_links'):
            if not np.isin(getattr(self, name), [0, 1]).all():
                raise ValueError(f'{name} must be binary')
        if (self.previous_links.sum(axis=1) > 1).any():
            raise ValueError('previous links exceed RLS capacity')
        if (self.capacity != np.floor(self.capacity)).any():
            raise ValueError('capacity must be integer')
        if (self.sunlight_seconds > self.slot_seconds).any():
            raise ValueError('sunlight exceeds slot length')
        if (self.depth_of_discharge > 1).any():
            raise ValueError('depth of discharge exceeds 1')
        if (self.initial_buffer > self.buffer_capacity).any():
            raise ValueError('initial buffer exceeds capacity')
        if ((self.initial_energy > self.battery_capacity) | (self.initial_energy < self.battery_capacity * (1-self.depth_of_discharge))).any():
            raise ValueError('initial energy outside battery limits')
        if ((self.link_rate <= 0) & self.connectable.any(axis=2)).any():
            raise ValueError('connectable links require positive rate')
