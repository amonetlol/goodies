#!/bin/sh
# Clima via wttr.in: "☀️ 72°" (troque LOC pela sua cidade; &u = Fahrenheit, &m = Celsius)
LOC="${WEATHER_LOC:-}"
out=$(curl -fsm 5 "https://wttr.in/${LOC}?format=%c+%t&u" 2>/dev/null) || { echo "--°"; exit 0; }
echo "$out" | sed -e 's/+//' -e 's/F$//' -e 's/  */ /g' -e 's/\xef\xb8\x8f//g'
