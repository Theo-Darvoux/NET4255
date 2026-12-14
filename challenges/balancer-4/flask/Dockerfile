FROM alpine:latest

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

ENV PATH="/app/.venv/bin:$PATH"

COPY .python-version pyproject.toml uv.lock main.py ./
RUN uv sync --frozen

EXPOSE 6767

CMD ["flask", "--app", "main", "run", "--host", "0.0.0.0" ,"--port", "6767"]