#!/bin/sh
WID_DEC="$1"
TITLE=$(xprop -id "$WID_DEC" _NET_WM_NAME WM_NAME 2>/dev/null | sed -n 's/.*= "\(.*\)"/\1/p' | head -n1)
[ -z "$TITLE" ] && TITLE="Janela"
pkill -f "window-preview.py" 2>/dev/null || true
nohup python3 $HOME/.config/polybar/scripts/window-preview.py "$WID_DEC" "$TITLE" </dev/null >/tmp/window-preview.log 2>&1 &
