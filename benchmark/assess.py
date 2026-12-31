"""Evaluator-only force protocol for the thirteen existing basket tasks."""

import numpy as np
from .shove import Hand
from .protocol import Protocol


def names(e):
    return [x for x in e.obj_of_interest if x != "basket_1"]


def contact_fn(e):
    # Read both fingers from the actual collision contacts, not aperture alone.
    m, d = e.sim.model._model, e.sim.data._data
    geoms = e.robots[0].gripper.important_geoms
    side = {
        m.geom(name).id: bit
        for bit, f in [(1, "left_finger"), (2, "right_finger")]
        for name in geoms[f]
    }

    def read():
        out = {}
        for con in d.contact:
            a, b = con.geom
            if b in side:
                a, b = b, a
            if a in side:
                u = int(m.geom_bodyid[b])
                out[u] = out.get(u, 0) | side[a]
        return out

    return read


class Assessment:
    def __init__(self, e, lang, mode, seed, budget):
        self.e = e
        self.m = e.sim.model._model
        self.d = e.sim.data._data
        items = sorted(names(e), key=lambda key: lang.index(key[:-2].replace("_", " ")))
        self.keys = items + ["basket_1"]
        self.us = [
            int(self.m.body(e.env.objects_dict[key].root_body).id) for key in self.keys
        ]
        self.withdrawal = 0.195
        self.support = 0.4368 if len(items) == 2 else 0.0
        self.ref = self.d.xpos[self.us].copy()
        self.arm = Hand(e)
        self.read = contact_fn(e)
        self.protocol = Protocol(
            self.arm, self.us, self.ref, self.support, mode, seed, budget
        )
        self.grabbed = np.zeros(len(items), bool)
        self.lifted = self.grabbed.copy()
        self.calms = []
        self.entered = False
        self.history = []

    def before(self, t, x, controlled):
        self.arm.frame = t
        self.x = x
        self.controlled = controlled
        if controlled:
            self.protocol.before(t, x)

    def after(self, t, goal):
        q = self.read()
        xyz = self.d.xpos[self.us].copy()
        assert np.isfinite(xyz).all()
        contacts = [q.get(i, 0) for i in self.us]
        self.history.append(np.r_[xyz.ravel(), contacts])
        self.entered |= bool(goal and self.controlled)
        for a, i in enumerate(self.us[:-1]):
            if contacts[a] == 3:
                self.grabbed[a] = True
            if self.grabbed[a] and contacts[a] and xyz[a, 2] - self.ref[a, 2] > 0.075:
                self.lifted[a] = True
        self.protocol.after(t, q)
        self.calms.append(
            bool(goal and not any(contacts) and self.x[7] - self.x[8] > 0.058)
        )

    def report(self, z):
        calm = all(self.calms[-10:])
        retreat = bool(z - self.support > self.withdrawal)
        held = bool(self.entered and calm and retreat and self.lifted.all())
        valid = bool(self.protocol.valid())
        return dict(
            strict=held and valid,
            held=held,
            valid=valid,
            retreat=retreat,
            calm=calm,
            lifted=self.lifted.tolist(),
            grabbed=self.grabbed.tolist(),
            hit=self.entered,
            forces=self.arm.events,
            keys=self.keys,
            ref=self.ref.tolist(),
        )

    def close(self):
        self.arm.detach()
