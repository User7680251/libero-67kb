# libero-67kb

A [67 KB Python controller](policy/) for a simulated robot arm in [LIBERO](https://github.com/Lifelong-Robot-Learning/LIBERO). It uses two cameras and gripper feedback to retry a missed grasp and follow a moving basket.

![The arm misses the cheese, picks it up on the second try and follows the basket as it moves.](example/cheese.gif)

## Try it

```sh
uv run demo.py
```

The [demo](demo.py) recomputes each action from lossless camera images and robot readings, then checks the result against the original run. No GPU or simulator needed.

[Use pip](benchmark/README.md#demo-with-pip) · [Run in simulation](benchmark/README.md#simulation)

## Results

| Test | Success rate |
| --- | ---: |
| LIBERO · 40 tasks | **99.80%** (1,996/2,000) |
| LIBERO-Plus · all variants | **92.25%** (9,253/10,030) |
| Move the basket after pickup | **100%** (260/260) |
| Move the item, then the basket | **94.23%** (245/260) |

We ran the full tests before shortening the source code and spot-checked the 67 KB release. [Evaluation details](benchmark/README.md#scoring)

[MIT license](LICENSE) · [Credits](NOTICE.md)
