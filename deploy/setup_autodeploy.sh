#!/bin/sh
# Bir marta, serverda ishga tushiriladi: GitHub Actions uchun alohida SSH kalit yaratadi va uni chiqaradi.
# Kalit faqat deploy/autodeploy.sh ni ishga tushira oladi (terminal, boshqa buyruq, port uzatish yopiq).
# Qayta ishga tushirilsa eski kalit bekor bo'ladi va yangisi beriladi.
set -eu
DIR=$(cd "$(dirname "$0")/.." && pwd)
MARK=english-app-autodeploy
AUTH="$HOME/.ssh/authorized_keys"

umask 077
mkdir -p "$HOME/.ssh"
touch "$AUTH"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
ssh-keygen -q -t ed25519 -N "" -C "$MARK" -f "$tmp/key"

cp "$AUTH" "$AUTH.bak-$MARK"
grep -v " $MARK\$" "$AUTH.bak-$MARK" >"$tmp/auth" || true
[ -z "$(tail -c1 "$tmp/auth")" ] || echo >>"$tmp/auth"
echo "restrict,command=\"sh $DIR/deploy/autodeploy.sh\" $(cat "$tmp/key.pub")" >>"$tmp/auth"
cat "$tmp/auth" >"$AUTH"

echo "Pastdagi hamma qatorni (hostkey'dan END ... KEY gacha) DEPLOY_KEY secret'iga joylang:" >&2
echo >&2
echo "hostkey $(cut -d' ' -f1,2 /etc/ssh/ssh_host_ed25519_key.pub)"
cat "$tmp/key"
