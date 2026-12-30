#!/usr/bin/env bash
choice=$(printf "Reiniciar\nDesligar\nSuspender\nBloquear\nSair do i3" | rofi -dmenu -i -p "Energia")

case "$choice" in
  "Reiniciar")  systemctl reboot ;;
  "Desligar")   systemctl poweroff ;;
  "Suspender")  systemctl suspend ;;
  "Bloquear")   i3lock -c 000000 2>/dev/null || loginctl lock-session ;;
  "Sair do i3") i3-msg exit ;;
esac
