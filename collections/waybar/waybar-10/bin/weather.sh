#!/bin/sh
# Clima via wttr.in → JSON para a waybar ("󰖕 31°"). Defina WEATHER_LOC (cidade) se quiser.
LOC="${WEATHER_LOC:-}"
t=$(curl -fsm 5 "https://wttr.in/${LOC}?format=%t&m" 2>/dev/null | tr -d '+C') || t=""
[ -z "$t" ] && { echo '{"text":"󰖕 --°","tooltip":"sem rede"}'; exit 0; }
d=$(curl -fsm 5 "https://wttr.in/${LOC}?format=%C" 2>/dev/null)
printf '{"text":"󰖕 %s","tooltip":"%s"}\n' "$t" "$d"
