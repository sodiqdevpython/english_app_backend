#!/bin/sh
set -e

case "$1" in
  web)
    python manage.py migrate --noinput
    python manage.py seed_topics
    python manage.py seed_learning
    python manage.py seed_shadowing
    python manage.py seed_vocab
    exec gunicorn config.wsgi:application \
      --bind 0.0.0.0:8000 \
      --workers "${GUNICORN_WORKERS:-3}" \
      --worker-class gthread --threads "${GUNICORN_THREADS:-8}" \
      --timeout 120 --graceful-timeout 30 \
      --access-logfile - --error-logfile -
    ;;
  worker)
    exec celery -A config worker -Q celery -n default@%h --concurrency "${CELERY_CONCURRENCY:-2}" --loglevel INFO
    ;;
  analysis)
    exec celery -A config worker -Q analysis -n analysis@%h --concurrency 1 --max-tasks-per-child 50 --loglevel INFO
    ;;
  live_agent)
    # B rejim: LiveKit agent ishchisi (Kokoro/Silero modellari /models'ga keshlanadi, birinchi ishga tushishda yuklanadi)
    exec python -m speaking.live.agent start
    ;;
  beat)
    exec celery -A config beat --loglevel INFO --schedule /tmp/celerybeat-schedule
    ;;
  *)
    exec "$@"
    ;;
esac
