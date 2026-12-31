"""Disturbances depend only on physical events. All distances are in metres."""

from math import hypot
import numpy as np


def draws(seed):
    rng = np.random.default_rng(seed)

    def throw(a, b, w):
        t = rng.uniform(-w, w) + rng.integers(2) * np.pi
        return np.array([np.cos(t), np.sin(t)]) * rng.uniform(a, b)

    return dict(
        item=throw(0.099, 0.142, 0.58),
        basket=throw(0.140, 0.185, 0.27),
        cut=rng.uniform(0.046, 0.085),
        travel=rng.uniform(0.035, 0.095),
    )


def schedule(mode):
    return {
        "item": [(0, "item")],
        "basket": [(0, "basket")],
        "both": [(0, "item"), (0, "basket")],
    }[mode]


class Protocol:
    def __init__(self, arm, us, ref, support, mode, seed, budget):
        self.arm = arm
        self.us = us
        self.ref = ref
        self.support = support
        self.budget = budget
        self.todo = schedule(mode)
        self.rnd = [draws(seed + 1000000 * i) for i in range(len(us) - 1)]
        self.pickup = [None] * (len(us) - 1)
        self.contacts = {}
        self.required = len(self.todo)

    def before(self, t, x):
        if not self.todo or self.arm.active is not None:
            return
        idx, what = self.todo[0]
        u = self.us[idx]
        rnd = self.rnd[idx]
        pos = self.arm.d.xpos[u]
        gap = x[7] - x[8]
        xy = hypot(*(x[:2] - pos[:2]))
        h = self.ref[idx, 2]
        touched = self.contacts.get(u, 0)
        if idx and (self.pickup[0] is None or self.contacts.get(self.us[0], 0) > 0):
            return
        if what == "item":
            if (
                self.pickup[idx] is not None
                or t < 5
                or t >= self.budget - 14
                or gap <= 0.052
                or xy >= 0.044
                or touched
            ):
                return
            if x[2] - h >= h - self.support + rnd["cut"]:
                return
            self.arm.start(u, rnd[what], 0.50, self.support + 0.005, what)
        else:
            if (
                self.pickup[idx] is None
                or t >= self.budget - 17
                or gap <= 0.008
                or touched != 3
                or pos[2] - h <= 0.082
            ):
                return
            if hypot(*(pos[:2] - self.pickup[idx])) <= rnd["travel"]:
                return
            self.arm.start(self.us[-1], rnd[what], 0.65, self.support + 0.012, what)
        ev = self.arm.active
        ev.update(
            index=idx,
            hand=x[:3].tolist(),
            grip=float(gap),
            touch=int(touched),
            held_z=float(pos[2] - h),
            travel=float(hypot(*(pos[:2] - self.pickup[idx]))) if self.pickup[idx] is not None else 0.0,
        )
        self.todo.pop(0)

    def after(self, t, q):
        self.contacts = q
        arm = self.arm
        for a, i in enumerate(self.us[:-1]):
            if self.pickup[a] is None and q.get(i, 0) == 3:
                self.pickup[a] = arm.d.xpos[i, :2].copy()
        if arm.active is not None and arm.n * arm.dt >= arm.duration:
            arm.frame = t + 1
            arm.stop()
        for ev in arm.events:
            if "end" in ev and "after" not in ev:
                ev["after"] = arm.d.xpos[ev["body"]].tolist()
                ev["distance"] = hypot(*(np.array(ev["after"])[:2] - ev["pos0"][:2]))
                ev["end_touch"] = int(q.get(self.us[ev["index"]], 0))

    def valid(self):
        return len(self.arm.events) == self.required and all(
            ev.get("distance", 0) >= (0.060 if ev["type"] == "item" else 0.090)
            for ev in self.arm.events
        )
