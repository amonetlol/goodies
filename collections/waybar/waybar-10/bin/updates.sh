#!/bin/sh
# Número de atualizações (Void: xbps; Arch: checkupdates) → JSON
if command -v xbps-install >/dev/null; then
  n=$(xbps-install -Mun 2>/dev/null | wc -l)
elif command -v checkupdates >/dev/null; then
  n=$(checkupdates 2>/dev/null | wc -l)
else n=0; fi
[ "$n" -eq 0 ] && { echo '{"text":"","class":"none"}'; exit 0; }
printf '{"text":"%s 󰆧","tooltip":"%s atualização(ões)","class":"pending"}\n' "$n" "$n"
