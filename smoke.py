"""Run a small training loop without reading or logging user data."""
import argparse
import json
import os
from pathlib import Path
from uuid import uuid4


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, help="mounted directory to check")
    parser.add_argument("--output", type=Path, help="optional metrics directory")
    args = parser.parse_args()
    if args.input is not None:
        with os.scandir(args.input) as entries:
            next(entries, None)  # Check list access without printing private paths.
        print("INPUT_LIST_OK", flush=True)

    # Fit y = 3x + 2 using synthetic data on CPU.
    samples = [(x, 3 * x + 2) for x in range(-2, 3)]
    w = b = 0.0
    for step in range(101):
        errors = [w * x + b - y for x, y in samples]
        loss = sum(e * e for e in errors) / len(samples)
        if step == 0:
            initial = loss
        if step == 100:
            break
        w -= 0.2 * sum(e * x for e, (x, _) in zip(errors, samples)) / len(samples)
        b -= 0.2 * sum(errors) / len(samples)
    if not 0 <= loss < 1e-12:
        raise RuntimeError("training did not converge")
    metrics = json.dumps(dict(device="cpu", steps=step, initial_mse=initial, final_mse=loss))
    if args.output is not None:
        args.output.mkdir(parents=True, exist_ok=True)
        target = args.output / f"smoke-{uuid4().hex}.json"
        with target.open("x", encoding="utf-8") as f:
            f.write(metrics + "\n")
        print("OUTPUT_WRITE_OK", flush=True)
    print("TRAINING_SMOKE_OK", metrics, flush=True)


if __name__ == "__main__":
    main()
