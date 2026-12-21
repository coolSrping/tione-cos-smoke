# TI-ONE COS smoke test

A small Linux/amd64 CPU image. It fits a straight line to synthetic data in 100 steps.
It includes Python 3.11, Bash, OpenSSH server (installed, not started), mount and unshare.
There is no CUDA or PyTorch dependency.

## Run

```sh
docker run --rm ghcr.io/coolsrping/tione-cos-smoke:v1
```

Select **CUSTOM** in TI-ONE and enter `ghcr.io/coolsrping/tione-cos-smoke:v1`.
Mount a test directory read-only at `/data` and use this start command:

```sh
python3 /opt/smoke.py --input /data --output /opt/ml/output
```

The script checks that the directory can be listed without printing any names
or opening its files. The optional output directory receives one uniquely named
JSON metrics file. To keep results, enable output collection for that directory.
Look for `INPUT_LIST_OK`, `OUTPUT_WRITE_OK`, and `TRAINING_SMOKE_OK` in the logs.
A missing input path or a failed training check returns a nonzero exit status.

## Build locally

```sh
docker build --platform linux/amd64 -t tione-cos-smoke .
docker run --rm tione-cos-smoke
```
