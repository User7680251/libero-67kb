"""Live rollouts. Only language, requested RGB and measured robot pose cross into policy."""

from contextlib import redirect_stdout
import hashlib
from io import StringIO
import os
import random

import cv2
import numpy as np
import torch
from libero.libero.benchmark import get_benchmark
from libero.libero.envs import OffScreenRenderEnv

from .assess import Assessment
from .cases import HORIZON, PLUS, seed
from .controller import act, requests

cv2.setNumThreads(1)
torch.set_num_threads(1)
OPEN = [0.0] * 6 + [-1.0]
CAMERAS = ("agentview", "robot0_eye_in_hand")


def suites(plus):
    names = ("libero_spatial", "libero_object", "libero_goal", "libero_10")
    # Plus prints the full ordering of over ten thousand tasks on construction.
    with redirect_stdout(StringIO()):
        benches = [get_benchmark(k)() for k in names]
    counts = tuple(b.get_num_tasks() for b in benches)
    if counts != (PLUS if plus else (10,) * 4):
        raise RuntimeError(f"Wrong upstream installation. Found suite sizes {counts}")
    return benches


def problem(bench, a, b):
    random.seed(seed(a, b, 0))
    np.random.seed(seed(a, b, 0))
    # The pinned upstream states include NumPy arrays serialized by torch.save.
    allowed = [np.core.multiarray._reconstruct, np.ndarray, np.dtype,
               type(np.dtype("float64")), type(np.dtype("float32"))]
    with torch.serialization.safe_globals(allowed):
        states = bench.get_task_init_states(b)
    env = OffScreenRenderEnv(
        bddl_file_name=bench.get_task_bddl_file_path(b),
        camera_widths=256, camera_heights=256, hard_reset=False, ignore_done=True,
        render_gpu_device_id=int(os.environ["MUJOCO_EGL_DEVICE_ID"]),
    )
    return env, states, bench.get_task(b).language


def sensors(env, mask):
    # Suspend whole control periods without resetting the sensor clock.
    for i, name in enumerate(CAMERAS):
        env.env._observables[name + "_image"]._enabled = bool(mask & (1 << i))


def start(env, state, rng):
    random.seed(rng)
    np.random.seed(rng)
    env.seed(rng)
    sensors(env, 3)
    env.reset()
    env.set_init_state(state)
    for _ in range(10):
        obs = env.step(OPEN)[0]
    return obs


def robot(obs):
    return np.r_[obs["robot0_eef_pos"], obs["robot0_eef_quat"], obs["robot0_gripper_qpos"]]


def output_movie(path):
    if path is None:
        return None
    path.parent.mkdir(exist_ok=True, parents=True)
    writer = cv2.VideoWriter(str(path), cv2.VideoWriter_fourcc(*"mp4v"), 20, (256, 256))
    if not writer.isOpened():
        raise RuntimeError(f"Cannot encode {path}")
    return writer


def episode(env, state, language, factory, a, b, j, push, salt, freeze, video):
    rng = seed(a, b, j)
    initial = obs = start(env, state, rng)
    first = robot(obs)
    policy = factory(language, first)
    dynamic = push != "none"
    budget = (380 if a == 1 else 660) if dynamic else HORIZON[a]
    scoring = Assessment(env, language, push, salt, budget) if dynamic else None
    digest = hashlib.sha256()
    goals = []
    n = None
    writer = None
    try:
        writer = output_movie(video)
        for t in range(budget + 20):
            if n is not None and t >= n + 20:
                break
            x = robot(obs)
            cmd = None
            if n is None and t < budget:
                images = initial if freeze else obs
                mask = requests(policy)
                front, wrist = [
                    images[name + "_image"][::-1].copy() if mask & (1 << i) else None
                    for i, name in enumerate(CAMERAS)
                ]
                cmd = act(policy, x, front, wrist, first if freeze else x)
            if cmd is None:
                if n is None:
                    n = t
                action = OPEN
            else:
                digest.update(cmd.tobytes())
                action = cmd.tolist()
            if scoring:
                scoring.before(t, x, n is None)
            # Plus consumes camera noise randomness even on non-visual controls.
            need = requests(policy) if n is None and not freeze and t + 1 < budget else 0
            need |= int(getattr(env, "noise", 0) != 0)
            sensors(env, need)
            obs = (env.step if need else env.env.step)(action)[0]
            hit = bool(env.check_success())
            goals.append(hit)
            if scoring:
                scoring.after(t, hit)
            if writer:
                # Independent observer view. Never sent to the policy.
                image = env.sim.render(width=256, height=256, camera_name="agentview")
                writer.write(np.ascontiguousarray(image[::-1, :, ::-1]))
        if n is None or n < 1 or len(goals) != n + 20:
            raise RuntimeError("Invalid episode length")
        hit = any(goals[:n])
        row = dict(success=hit, hit=hit, kept=hit and all(goals[-5:]), steps=n,
                   seed=rng, actions_sha256=digest.hexdigest())
        if scoring:
            report = scoring.report(robot(obs)[2])
            row.update(success=report["strict"], valid_push=report["valid"],
                       released=report["calm"], withdrew=report["retreat"],
                       lifted=all(report["lifted"]), push_seed=salt)
            for what in ("item", "basket"):
                event = next((e for e in report["forces"] if e["type"] == what), {})
                row[what + "_cm"] = round(100 * event.get("distance", 0.0), 2)
        return row
    finally:
        if scoring:
            scoring.close()
        if writer:
            writer.release()
