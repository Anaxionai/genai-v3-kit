FROM python:3.12-slim
COPY --from=ghcr.io/astral-sh/uv:0.13.10 /uv /uvx /bin/
WORKDIR /app
ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy UV_PYTHON_DOWNLOADS=never UV_HTTP_TIMEOUT=300 \
    HF_HOME=/app/.cache/huggingface

# 1. The libraries, without the dev and index groups (no pytest, no docling)
COPY pyproject.toml uv.lock .python-version ./
RUN uv sync --frozen --no-dev --no-group index

# 2. The re-ranker, downloaded once now, so the service never downloads it
ARG RERANK_MODEL
RUN test -n "$RERANK_MODEL" && \
    uv run --no-sync python -c "import os; from sentence_transformers import CrossEncoder; CrossEncoder(os.environ['RERANK_MODEL'], device='cpu')"

# 3. Your code
COPY . .
ENV PATH="/app/.venv/bin:$PATH" HF_HUB_OFFLINE=1 RERANK_MODEL=$RERANK_MODEL
CMD ["sh", "-c", "exec fastapi run api.py --host 0.0.0.0 --port ${PORT:-8080}"]
