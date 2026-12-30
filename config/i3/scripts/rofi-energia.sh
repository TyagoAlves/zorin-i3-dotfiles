#!/usr/bin/env bash
case "${1:-}" in
  "Reiniciar")  exec systemctl reboot >/dev/null 2>&1 ;;
  "Desligar")   exec systemctl poweroff >/dev/null 2>&1 ;;
  "Suspender")  exec systemctl suspend >/dev/null 2>&1 ;;
  "Bloquear")   exec sh -c 'i3lock -c 000000 2>/dev/null || loginctl lock-session' >/dev/null 2>&1 ;;
  "Sair do i3") exec i3-msg exit >/dev/null 2>&1 ;;
esac

printf "Reiniciar\0icon\x1fsystem-reboot\n"
printf "Desligar\0icon\x1fsystem-shutdown\n"
printf "Suspender\0icon\x1fsystem-suspend\n"
printf "Bloquear\0icon\x1fsystem-lock-screen\n"
printf "Sair do i3\0icon\x1fsystem-log-out\n"
