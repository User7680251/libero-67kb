"""Adapt the two LIBERO cameras and validate each robot command."""

from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def load():
    from policy import agent

    bank = agent.unpack((ROOT / "policy/perception.xz").read_bytes())
    return lambda instruction, first: agent.Policy(instruction, first.copy(), bank)


def requests(controller):
    """Camera mask with bit 0 for the front view and bit 1 for the wrist."""
    if not controller.want_rgb():
        return 0
    return 3 if controller.want_wrist() else 1


def act(controller, pose, front, wrist, camera_pose):
    for frame in (front, wrist):
        if frame is not None:
            if frame.shape != (256, 256, 3) or frame.dtype != np.uint8:
                raise ValueError("Expected 256x256 RGB uint8")
            frame.setflags(write=False)
    action = controller.action(front, pose.copy(), wrist, camera_pose.copy())
    if action is None:
        return None
    y = np.asarray(action, dtype="<f8")
    if y.shape != (7,) or not np.isfinite(y).all() or np.abs(y).max() > 1.00000001:
        raise ValueError(f"Invalid command: {y}")
    return y
