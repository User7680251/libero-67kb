# /// script
# requires-python = ">=3.11,<3.12"
# dependencies = ["numpy==1.26.4", "opencv-python==4.10.0.84"]
# ///
"""Recompute the cheese pickup from the exact inputs seen in simulation."""

from hashlib import sha256
from io import BytesIO
import lzma
from pathlib import Path

import cv2
import numpy as np

from policy import agent

ROOT = Path(__file__).resolve().parent
TASK = "pick up the cream cheese and place it in the basket"
# Digests are for verification only. The recording contains no commands.
INPUTS = "b7bf6d9c48fa80b9c0c122a4b89421dd3e122377ea99a08ac0ba8ae5e9d15ce1"
TIMING = "6866e32c1f9ac7b1be6c38f58cbae460e8795cc8000bcfd186d2c03201857198"
ACTIONS = "2a2e37eaa248a73b1b7ddf1c7e959f1c8957ecbeec197a859aba9dba78e73d50"
NO_IPP = "e8a4ac0098d2c5df92908c68e46672fbd993826de4086bf27dbb78df29ddca4c"


def verify(actions, phases):
    commands = np.asarray(actions, dtype="<f8")
    if commands.shape != (217, 7) or not np.isfinite(commands).all():
        raise RuntimeError("Invalid action sequence")
    grip = commands[:, 6]
    timing = " ".join(phases).encode() + grip.astype("i1").tobytes()
    if not np.all(np.abs(grip) == 1) or sha256(timing).hexdigest() != TIMING:
        raise RuntimeError("Motion phases or gripper timing differ from the simulation")
    if sha256(commands.tobytes()).hexdigest() == ACTIONS:
        print("All 217 actions match the simulation byte for byte.")
        return
    # OpenCV without Intel IPP rounds some resized pixels differently.
    # Compare to a separate CPU replay with IPP disabled, at three decimals.
    rounded = np.rint(commands * 1000).astype("<i8")
    if sha256(rounded.tobytes()).hexdigest() != NO_IPP:
        raise RuntimeError("Computed actions differ from both reference runs")
    print("217 actions. Camera requests, motion phases and gripper commands match exactly.")
    print("Arm values differ slightly from simulation and match the non-IPP replay to three decimals.")


def main():
    cv2.setNumThreads(1)
    data = (ROOT / "example/observations.xz").read_bytes()
    if sha256(data).hexdigest() != INPUTS:
        raise RuntimeError("The observation file has changed")
    with np.load(BytesIO(lzma.decompress(data)), allow_pickle=False) as recording:
        poses = recording["pose"]
        requests = recording["requests"]
        frames = iter(recording["rgb"])

    templates = agent.unpack((ROOT / "policy/perception.xz").read_bytes())
    robot = agent.Policy(TASK, poses[0].copy(), templates)
    actions = []
    phases = []
    print(TASK)
    for step, (pose, expected) in enumerate(zip(poses, requests, strict=True)):
        # Check the controller's own requests before consuming any frames.
        front = robot.want_rgb()
        wrist = front and robot.want_wrist()
        if int(front) + 2 * int(wrist) != expected:
            raise RuntimeError(f"Camera requests differ at step {step}")
        image = next(frames) if front else None
        hand = next(frames) if wrist else None
        action = robot.action(image, pose.copy(), hand, pose.copy())

        phase = robot.b
        if not phases or phase != phases[-1]:
            print(f"{step / 20:5.2f}s  {phase}")
        phases.append(phase)
        if action is None:
            if step != len(poses) - 1 or next(frames, None) is not None:
                raise RuntimeError(f"Unexpected stop at step {step}")
            break
        actions.append(action)
    else:
        raise RuntimeError("The controller did not stop at the end of the recording")

    verify(actions, phases)


if __name__ == "__main__":
    main()
