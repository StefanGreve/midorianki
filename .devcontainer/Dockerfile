FROM mcr.microsoft.com/devcontainers/base:2-noble

COPY --from=ghcr.io/astral-sh/uv:0.13.3 /uv /uvx /usr/local/bin/

# .venv is a volume, so uv cannot hardlink from its cache.
ENV UV_LINK_MODE=copy

# Newest version in the CI matrix.
ENV UV_PYTHON=3.14
