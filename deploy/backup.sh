#!/bin/sh
# Har kecha 02:30 (TZ) da pg_dump; 14 kundan eskilarini o'chiradi.
apk add --no-cache tzdata >/dev/null 2>&1 || true
while true; do
  now=$(date +%s)
  target=$(date -d "$(date +%Y-%m-%d) 02:30" +%s 2>/dev/null || echo 0)
  if [ "$target" -le "$now" ]; then
    target=$((target + 86400))
  fi
  sleep $((target - now))
  file="/backups/db-$(date +%Y%m%d-%H%M).sql.gz"
  if pg_dump --no-owner | gzip > "$file"; then
    echo "$(date) zaxira olindi: $file"
  else
    echo "$(date) ZAXIRA XATOSI" >&2
    rm -f "$file"
  fi
  find /backups -name 'db-*.sql.gz' -mtime +14 -delete
done
