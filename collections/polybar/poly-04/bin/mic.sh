#!/bin/sh
# Volume do microfone padrão (PipeWire/PulseAudio)
pactl get-source-mute @DEFAULT_SOURCE@ | grep -q yes && { echo "muted"; exit 0; }
pactl get-source-volume @DEFAULT_SOURCE@ | grep -o '[0-9]*%' | head -1
