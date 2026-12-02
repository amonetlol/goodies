#!/bin/sh
# Indicador de ditado por voz (voxtype): vermelho quando gravando, apagado quando ocioso
if pgrep -x voxtype >/dev/null 2>&1; then
  printf '{"text":"󰍬","class":"recording","tooltip":"Gravando"}\n'
else
  printf '{"text":"󰍬","class":"idle","tooltip":"Voxtype parado"}\n'
fi
