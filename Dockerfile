FROM python:3.12-slim

# UID/GID de l'hôte : sinon git refuse le repo de la cible et la cible ne lit plus ses sources
ARG HOST_UID=1000
ARG HOST_GID=1000

ENV PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app \
    GIT_AUTHOR_NAME=iow-agent GIT_AUTHOR_EMAIL=iow@localhost \
    GIT_COMMITTER_NAME=iow-agent GIT_COMMITTER_EMAIL=iow@localhost

RUN apt-get update && apt-get install -y --no-install-recommends git \
 && rm -rf /var/lib/apt/lists/* \
 && git config --system --add safe.directory /target \
 && (groupadd -g ${HOST_GID} app || true) \
 && useradd -m -u ${HOST_UID} -g ${HOST_GID} app \
 && mkdir -p /data/chroma /home/app/.cache \
 && chown -R ${HOST_UID}:${HOST_GID} /data /home/app/.cache

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY agent agent
COPY p1 p1
COPY p2 p2
COPY p3 p3
COPY dashboard dashboard

USER app
EXPOSE 8000
CMD ["uvicorn", "agent.api:app", "--host", "0.0.0.0", "--port", "8000"]
