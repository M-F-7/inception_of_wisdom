FROM python:3.12-slim

ARG HOST_UID=1000
ARG HOST_GID=1000
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1

RUN (groupadd -g ${HOST_GID} app || true) && useradd -m -u ${HOST_UID} -g ${HOST_GID} app
COPY requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt

# Le code est monté par docker compose sur /srv/app : un restart suffit à prendre un patch
WORKDIR /srv/app
USER app
CMD ["python", "app.py"]
