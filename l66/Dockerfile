FROM python:3.15-slim
RUN pip install --no-cache-dir --root-user-action=ignore uv==0.14.0
WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project
COPY src ./src
RUN uv sync --frozen --no-dev
ARG APP_VERSION=dev
ENV APP_VERSION=$APP_VERSION PATH=/app/.venv/bin:$PATH
USER nobody
CMD ["uvicorn", "shop.api:app", "--host", "0.0.0.0", "--port", "8000"]
