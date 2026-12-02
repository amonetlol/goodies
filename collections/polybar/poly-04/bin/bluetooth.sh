#!/bin/sh
# Número de dispositivos Bluetooth conectados
bluetoothctl devices Connected 2>/dev/null | grep -c '^Device'
