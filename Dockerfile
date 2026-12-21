FROM python:3.11-slim-bookworm
LABEL org.opencontainers.image.source="https://github.com/coolSrping/tione-cos-smoke" \
      org.opencontainers.image.description="TI-ONE CPU smoke test with optional read-only input and JSON metrics"
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
    bash coreutils mount util-linux openssh-server ca-certificates \
    && mkdir -p /run/sshd && rm -f /etc/ssh/ssh_host_* && rm -rf /var/lib/apt/lists/*
COPY smoke.py /opt/smoke.py
CMD ["python3", "/opt/smoke.py"]
