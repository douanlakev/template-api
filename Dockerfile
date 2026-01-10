FROM python:3.12-slim-bookworm

# ----------------------------------
# System dependencies
# ----------------------------------
RUN apt-get update && apt-get install --no-install-recommends -y \
    curl \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# ----------------------------------
# Install uv
# ----------------------------------
ADD https://astral.sh/uv/install.sh /install.sh
RUN sh /install.sh && rm /install.sh

ENV PATH="/root/.local/bin:${PATH}"

# ----------------------------------
# Workdir
# ----------------------------------
WORKDIR /app

# ----------------------------------
# Dependencies (cached layer)
# ----------------------------------
COPY pyproject.toml uv.lock ./
RUN uv sync --no-dev

# ----------------------------------
# Application code
# ----------------------------------
COPY bourse_api ./bourse_api

# ----------------------------------
# Runtime env
# ----------------------------------
ENV PATH="/app/.venv/bin:${PATH}"

EXPOSE 8000

CMD ["uvicorn", "bourse_api.main:app", "--host", "0.0.0.0", "--port", "8000"]
