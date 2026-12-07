FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    HF_HOME=/models

# ffmpeg: audio o'qish; espeak-ng: kutilgan talaffuz (IPA)
RUN apt-get update \
    && apt-get install -y --no-install-recommends ffmpeg espeak-ng libsndfile1 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt requirements-ml.txt ./
RUN pip install --index-url https://download.pytorch.org/whl/cpu "torch>=2.4,<3" \
    && pip install -r requirements.txt -r requirements-ml.txt

COPY . .

RUN DJANGO_SECRET_KEY=build python manage.py collectstatic --noinput \
    && useradd --create-home --uid 1000 app \
    && mkdir -p /app/media /models /backups \
    && chown -R app:app /app/media /models /backups

USER app

EXPOSE 8000
CMD ["sh", "/app/deploy/entrypoint.sh", "web"]
