#!/bin/sh
# Serverni main branchidagi oxirgi versiyaga yangilaydi. GitHub Actions'ning deploy kaliti faqat shu skriptni ishga
# tushira oladi (deploy/setup_autodeploy.sh). Faqat english_app konteynerlariga tegadi, boshqa loyihalarga emas.
set -eu
DIR=$(cd "$(dirname "$0")/.." && pwd)
LOG=/tmp/english_deploy.log
SERVICES="web worker analysis beat"

run() {
  cd "$DIR"
  exec 9>/tmp/english_deploy.lock
  flock 9  # qo'lda va avtomatik yangilash bir vaqtga tushib qolmasin
  old=$(docker image inspect -f '{{.Id}}' english_app_backend:latest 2>/dev/null || true)

  # Serverda qo'lda qilingan o'zgarish bo'lsa ustidan yozilmaydi: xato bilan to'xtaydi
  GIT_TERMINAL_PROMPT=0 git pull --ff-only origin main
  echo "== Versiya: $(git log -1 --format='%h %s')"

  # Yig'ish xato bilan tugasa eski konteynerlar ishlayveradi
  docker compose --progress plain build web
  # shellcheck disable=SC2086
  if ! docker compose up -d --wait --wait-timeout 600 $SERVICES; then
    echo "== XATO: konteynerlar ishga tushmadi"
    docker compose ps -a
    # Loglar serverda qoladi: repo ochiq, Actions jurnalini hamma o'qiy oladi
    echo "Serverda ko'ring: cd $DIR && docker compose logs --tail 100 web"
    exit 1
  fi

  new=$(docker image inspect -f '{{.Id}}' english_app_backend:latest)
  if [ -n "$old" ] && [ "$old" != "$new" ]; then
    docker image rm "$old" >/dev/null 2>&1 || true  # faqat shu loyihaning eski image'i
  fi
  echo "== TAYYOR"
}

# Butun fayl o'qib bo'lingach ishlaydi: git pull skriptning o'zini almashtirsa ham xavfsiz
if [ "${1:-}" = run ]; then
  run
  exit
fi

# SSH uzilsa ham yangilash davom etsin
nohup sh "$DIR/deploy/autodeploy.sh" run >"$LOG" 2>&1 </dev/null &
pid=$!
tail -n +1 -f --pid="$pid" "$LOG"
wait "$pid"
exit
