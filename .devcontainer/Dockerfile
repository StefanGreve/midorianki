FROM mcr.microsoft.com/devcontainers/base:2-noble

SHELL ["/bin/bash", "-o", "pipefail", "-c"]

RUN apt-get update \
    && apt-get install --yes --no-install-recommends make \
    && rm -rf /var/lib/apt/lists/*

COPY --from=ghcr.io/astral-sh/uv:0.13.3 /uv /uvx /usr/local/bin/

# .venv is a volume, so uv cannot hardlink from its cache.
ENV UV_LINK_MODE=copy

# Newest version in the CI matrix.
ENV UV_PYTHON=3.14

# .venv outlives the container, so its interpreter must as well.
ENV UV_PYTHON_INSTALL_DIR=/opt/uv/python
RUN uv python install
