FROM python:3.12-slim
LABEL org.opencontainers.image.title="Simullus Runtime"
LABEL org.opencontainers.image.vendor="Simullus, Inc."
LABEL org.opencontainers.image.url="https://www.simullus.com"
LABEL org.opencontainers.image.source="https://github.com/Simullus/simullus"
WORKDIR /app
COPY pyproject.toml README.md setup.py ./
COPY src ./src
RUN pip install --no-cache-dir .
ENTRYPOINT ["simullus"]
