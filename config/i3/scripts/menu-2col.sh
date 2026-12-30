#!/usr/bin/env bash
set -euo pipefail

THEME="$HOME/.config/rofi/zorin.rasi"
POWER="$HOME/.config/i3/scripts/power-menu.sh"

# Coluna 1: Seções
sec=$(printf "Apps\nEnergia\n" | rofi -dmenu -i -p "Seção" -theme "$THEME" -mesg "Coluna 1: Seção  |  Coluna 2: Itens")
[ -n "${sec:-}" ] || exit 0

case "$sec" in
  "Energia")
    exec "$POWER"
    ;;
  "Apps")
    exec rofi -show drun -show-icons -icon-theme "ZorinBlue-Light" -theme "$THEME" -p "Apps"
    ;;
esac
