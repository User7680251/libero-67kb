# Running libero-67kb

Run commands from the repository root.

## Demo with pip

Use Python 3.11. The [demo](../demo.py) checks 217 actions, including the missed grasp and the retry. The [recording](../example/observations.xz) contains the original RGB frames, camera requests and full-precision robot readings. It contains no actions.

```sh
python -m pip install -r requirements.txt
python demo.py
```

The original Linux x86-64 run used OpenCV with Intel IPP. The demo reports an exact match only if all 217 actions match byte for byte. OpenCV without IPP rounds some resized pixels differently. For that case the demo checks the same camera requests, phases and gripper commands, then compares arm values to three decimal places against a separate CPU replay with IPP disabled. On Apple Silicon the largest absolute difference from the original simulation was about 0.00493 per control component. To change the scene, run the simulation below.

## Simulation

Use Linux, Python 3.11 and an NVIDIA driver with EGL. The controller runs on CPU. MuJoCo uses the GPU to render images.

```sh
# Ubuntu or Debian
sudo apt-get install -y git curl unzip build-essential linux-libc-dev libegl1 libgl1 libglib2.0-0 libmagickwand-dev
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -U pip
python -m pip install torch==2.6.0 --index-url https://download.pytorch.org/whl/cpu
python -m pip install -r benchmark/requirements.txt

git clone https://github.com/Lifelong-Robot-Learning/LIBERO.git ../LIBERO
git -C ../LIBERO checkout --detach 8f1084e3132a39270c3a13ebe37270a43ece2a01
python run.py disturb --video runs/cheese.mp4
```

Open `runs/cheese.mp4` to see the simulator move the cheese before pickup and the basket during transport. Use `--push item` or `--push basket` to try one change at a time. Vary the push with `--seed`.

For an existing checkout, pass `--root /path/to/LIBERO`. Set `MUJOCO_EGL_DEVICE_ID` to select a GPU.

## LIBERO-Plus

Only Plus needs this separate checkout and [6.4 GB of assets](https://huggingface.co/datasets/Sylvest/LIBERO-plus/tree/main).

```sh
git clone https://github.com/sylvestf/LIBERO-plus.git ../LIBERO-plus
git -C ../LIBERO-plus checkout --detach 4976dc30028e805ff8094b55501d532c48fec182
curl -fL --retry 3 -C - -o ../assets.zip https://huggingface.co/datasets/Sylvest/LIBERO-plus/resolve/main/assets.zip
unzip -nq ../assets.zip -d ../LIBERO-plus/libero/libero/
test -d ../LIBERO-plus/libero/libero/assets/new_objects
python run.py plus
```

## Evaluation

Omit `--all` to run one episode. Add `--plan` to count episodes without running them. Use a new filename for each run.

```sh
python run.py standard --all --out runs/standard.csv
python run.py plus --all --out runs/plus.csv
python run.py disturb --all --push basket --out runs/basket.csv
python run.py disturb --all --out runs/both.csv
```

## Scoring

**LIBERO and LIBERO-Plus.** Success means reaching the task goal within the action limit. Spatial, Object, Goal and Long allow 220, 280, 300 and 520 actions respectively. LIBERO uses 50 starts per task. Plus uses the first start of each variant, with many repeats.

**Recovery.** Each of 13 basket tasks has 20 starts. Each requested [push](protocol.py) must move its target at least 6 cm for the item or 9 cm for the basket. The [scorer](assess.py) checks that the robot lifts every target, leaves it in the basket and withdraws. The goal must hold with the gripper open and out of contact for the last half second. If a required push never occurs, the trial fails.

[Compare live and frozen cameras](../example/basket.mp4). Freezing both cameras changed the LIBERO score from 99.80% to 99.65%. When the basket moved after pickup, success fell from 260/260 to 0/260. Add `--freeze` to repeat this comparison.

## What fits in 67 KB?

The [controller](../policy/) totals 67,430 bytes including lookup tables and compressed visual templates. It stores no action sequences. It relies on familiar objects, camera calibration and typical LIBERO layouts. All tests used simulation.

The full results come from the source before it was shortened. We checked the smaller program on recorded inputs and selected simulations.
