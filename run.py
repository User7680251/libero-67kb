"""Run one live simulation, or a specified set with --all."""

import argparse
import csv
from contextlib import ExitStack
from itertools import groupby
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from benchmark.cases import SUITES, cases, push_seed


def parse():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("test", choices=("standard", "plus", "disturb"))
    cli.add_argument("--suite", choices=SUITES)
    cli.add_argument("--task", type=int, help="zero-based index in the suite")
    cli.add_argument("--init", type=int, help="zero-based initial state")
    cli.add_argument("--push", choices=("both", "item", "basket"), help="disturb only")
    cli.add_argument("--seed", type=int, help="override one episode's push seed")
    cli.add_argument("--freeze", action="store_true", help="hold both cameras at frame one")
    cli.add_argument("--all", action="store_true", help="run every matching initial state")
    cli.add_argument("--out", type=Path, help="new CSV file for the results")
    cli.add_argument("--video", type=Path, help="new MP4 of one live episode")
    cli.add_argument("--plan", action="store_true", help="list the scope without starting LIBERO")
    cli.add_argument("--root", type=Path, help="upstream LIBERO or LIBERO-plus checkout")
    args = cli.parse_args()
    dynamic = args.test == "disturb"
    if not dynamic and (args.push or args.seed is not None):
        cli.error("--push and --seed require disturb")
    if args.seed is not None and (args.seed < 0 or args.all):
        cli.error("--seed needs a nonnegative integer and a single episode")
    if args.all and args.video:
        cli.error("--video is for one episode")
    if args.video and args.video.suffix.lower() != ".mp4":
        cli.error("--video requires an .mp4 path")
    if args.video and args.out and args.video.resolve() == args.out.resolve():
        cli.error("use separate paths for --out and --video")
    for p in (args.out, args.video):
        if p and p.exists():
            cli.error(f"refusing to overwrite {p}")
    if not args.all:
        args.suite = args.suite or ("object" if dynamic else "spatial")
        if args.task is None:
            args.task = 1 if dynamic and args.suite == "object" else 0
        if args.init is None:
            args.init = 48 if dynamic else 0
    selected = [(a, b, j) for a, b, j in cases(args.test)
                if (args.suite is None or args.suite == SUITES[a])
                and (args.task is None or args.task == b)
                and (args.init is None or args.init == j)]
    if dynamic and not args.all and args.init in range(50):
        from benchmark.cases import BASKET
        a = SUITES.index(args.suite)
        if (a, args.task) in BASKET:
            selected = [(a, args.task, args.init)]
    if not selected:
        cli.error("no matching case (Plus uses init 0, disturb uses object 0-9 or long 0/1/7)")
    if not args.all and len(selected) != 1:
        cli.error("use --all for more than one case")
    args.push = (args.push or "both") if dynamic else "none"
    return args, selected


def main():
    args, jobs = parse()
    plus = args.test == "plus"
    vision = "frozen" if args.freeze else "live"
    names = {"standard": "LIBERO", "plus": "LIBERO-Plus", "disturb": "Recovery test"}
    camera = "first frame only" if args.freeze else "live cameras"
    push = {"none": "", "item": ", move the item", "basket": ", move the basket",
            "both": ", move the item and then the basket"}[args.push]
    print(f"{names[args.test]} · {len(jobs)} {'episode' if len(jobs) == 1 else 'episodes'} · {camera}{push}", flush=True)
    if args.plan:
        return
    if sys.flags.optimize:
        raise SystemExit("Run without -O so physical checks stay enabled")
    if not sys.platform.startswith("linux"):
        raise SystemExit("Live simulation requires Linux. For offline replay use python demo.py")
    if os.environ.get("PYTHONHASHSEED") != "8271":
        os.environ["PYTHONHASHSEED"] = "8271"
        os.execv(sys.executable, [sys.executable, "-B", *sys.argv])

    name = "LIBERO-plus" if plus else "LIBERO"
    root = (args.root or Path(__file__).resolve().parent.parent / name).resolve()
    folder = root / "libero/libero"
    if not all((folder / k).is_dir() for k in ("assets", "bddl_files", "init_files", "envs")):
        raise SystemExit(f"Missing {name} code or assets at {folder}. See benchmark/README.md or set --root.")
    if plus and not (folder / "assets/new_objects").is_dir():
        raise SystemExit(f"Missing Plus assets under {folder / 'assets'}. See benchmark/README.md.")
    with ExitStack() as stack:
        config = stack.enter_context(TemporaryDirectory())
        setup(root, folder, config)
        from benchmark import simulation as sim
        from benchmark.controller import load
        factory = load()
        benches = sim.suites(plus)
        writer = None
        if args.out:
            args.out.parent.mkdir(parents=True, exist_ok=True)
            stream = stack.enter_context(args.out.open("x", newline=""))
        wins = 0
        for (a, b), group in groupby(jobs, key=lambda case: case[:2]):
            env, states, language = sim.problem(benches[a], a, b)
            try:
                for _, _, j in group:
                    salt = args.seed if args.seed is not None else push_seed(a, b, j)
                    result = sim.episode(env, states[j], language, factory, a, b, j,
                                         args.push, salt, args.freeze, args.video)
                    wins += result["success"]
                    row = dict(test=args.test, suite=SUITES[a], task=b, init=j,
                               vision=vision, push=args.push, **result)
                    label = language if len(jobs) == 1 else f"{SUITES[a]} task {b}, start {j}"
                    status = "Success" if result["success"] else "Failed"
                    print(f"{label} — {status} after {result['steps']} actions", flush=True)
                    if args.test == "disturb":
                        for target in ("item", "basket"):
                            if args.push in (target, "both"):
                                print(f"  {target.capitalize()} moved {result[target + '_cm']:.1f} cm")
                    if args.out:
                        if writer is None:
                            writer = csv.DictWriter(stream, fieldnames=list(row))
                            writer.writeheader()
                        writer.writerow(row)
                        stream.flush()
            finally:
                env.close()
        if len(jobs) > 1:
            print(f"Passed {wins}/{len(jobs)} ({wins/len(jobs):.2%})")


def setup(root, folder, config):
    import json
    sys.path.insert(0, str(root))
    os.environ.update(LIBERO_CONFIG_PATH=config, MUJOCO_GL="egl", PYOPENGL_PLATFORM="egl",
                      OMP_NUM_THREADS="1", MKL_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1",
                      NUMBA_NUM_THREADS="1", MAGICK_THREAD_LIMIT="1")
    os.environ.setdefault("MUJOCO_EGL_DEVICE_ID", "0")
    paths = dict(benchmark_root=str(folder), assets=str(folder / "assets"),
                 datasets=str(folder), bddl_files=str(folder / "bddl_files"),
                 init_states=str(folder / "init_files"))
    Path(config, "config.yaml").write_text(json.dumps(paths))


if __name__ == "__main__":
    main()
