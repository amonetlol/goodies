#!/bin/sh
# rofi-03 — powermenu horizontal (bloquear, suspender, sair, hibernar, reiniciar, desligar)
# Ajuste os comandos abaixo para o seu sistema/compositor.
DIR="$(dirname "$(readlink -f "$0")")"

lock=""; suspend=""; logout=""
hibernate=""; reboot=""; shutdown=""

LOCK_CMD="${LOCK_CMD:-swaylock -f -c 3b4252}"
LOGOUT_CMD="${LOGOUT_CMD:-loginctl terminate-user $USER}"
# Void/runit: use "loginctl"/"zzz"; systemd: "systemctl ..."
SUSPEND_CMD="${SUSPEND_CMD:-loginctl suspend}"
HIBERNATE_CMD="${HIBERNATE_CMD:-loginctl hibernate}"
REBOOT_CMD="${REBOOT_CMD:-loginctl reboot}"
SHUTDOWN_CMD="${SHUTDOWN_CMD:-loginctl poweroff}"

choice=$(printf '%s\n' "$lock" "$suspend" "$logout" "$hibernate" "$reboot" "$shutdown" |
    rofi -dmenu -p "" -no-custom -selected-row 0 -theme "$DIR/powermenu.rasi")

case "$choice" in
    "$lock")      $LOCK_CMD ;;
    "$suspend")   $LOCK_CMD & sleep 1; $SUSPEND_CMD ;;
    "$logout")    $LOGOUT_CMD ;;
    "$hibernate") $HIBERNATE_CMD ;;
    "$reboot")    $REBOOT_CMD ;;
    "$shutdown")  $SHUTDOWN_CMD ;;
esac
