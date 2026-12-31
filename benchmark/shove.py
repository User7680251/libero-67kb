"""Evaluation side only. Model a hand dragging the lower edge in the horizontal plane.
The controller never receives this object, any event flags, or simulation state.
"""

import numpy as np
from math import hypot


class Hand:
    def __init__(self, env):
        self.env = env
        self.d = env.sim.data._data
        self.m = env.sim.model._model
        self.dt = self.m.opt.timestep
        self.events = []
        self.active = None
        self.frame = 0
        self.original = env.env._pre_action
        env.env._pre_action = self.update

    def detach(self):
        self.stop()
        self.env.env._pre_action = self.original

    def stop(self):
        if self.active is not None:
            self.d.xfrc_applied[self.u] = 0
            self.active["end"] = self.frame
            self.active["samples"] = self.n
            self.active = None

    def start(self, u, delta, duration=0.5, height=0.007, label="item"):
        assert self.active is None
        self.u = u
        self.origin = self.d.xipos[u].copy()
        self.duration = duration
        self.height = height
        self.delta = np.asarray(delta, dtype=float)
        self.n = 0
        self.active = {
            "body": int(u),
            "type": label,
            "start": self.frame,
            "pos0": self.d.xpos[u].tolist(),
            "delta": self.delta.tolist(),
            "duration": duration,
            "height": height,
            "peak_N": 0.0,
            "mass": float(self.m.body_mass[u]),
            "max_xy": 0.0,
        }
        self.events.append(self.active)

    def update(self, action, policy_step=False):
        self.original(action, policy_step)
        if self.active is None:
            return
        if self.n * self.dt >= self.duration:
            self.stop()
            return
        u = self.u
        d = self.d
        phase = (self.n + 0.5) * self.dt / self.duration
        # Short acceleration and deceleration ramps, proportional velocity servo.
        ramp = 0.19
        speed = min(1, phase / ramp, (1 - phase) / ramp) / (1 - ramp) / self.duration
        velocity = d.qvel[self.m.jnt_dofadr[self.m.body_jntadr[u]] :][:2]
        err = speed * self.delta - velocity
        gain = 255.0
        acc = err * min(gain, 21.0 / max(1.0e-8, hypot(*err)))
        force = self.m.body_mass[u] * acc
        w = d.xfrc_applied[u]
        w[:2] = force
        # A nonzero moment merely offsets the application point vertically.
        arm = self.height - self.origin[2]
        w[3] = -arm * force[1]
        w[4] = arm * force[0]
        self.active["peak_N"] = max(self.active["peak_N"], hypot(*force))
        self.active["max_xy"] = max(self.active["max_xy"], hypot(*(d.xipos[u, :2] - self.origin[:2])))
        self.n += 1
