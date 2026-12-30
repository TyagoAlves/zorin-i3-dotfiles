#!/usr/bin/env python3
import os
import re
import subprocess

env = os.environ.copy()
env.setdefault("DISPLAY", ":0")
os.makedirs("/tmp/win_cache", exist_ok=True)

def run_xprop(args):
    try:
        return subprocess.check_output(["xprop"] + args, env=env, stderr=subprocess.DEVNULL, text=True)
    except Exception:
        return ""

root = run_xprop(["-root", "_NET_CLIENT_LIST", "_NET_ACTIVE_WINDOW"])
ids = re.findall(r"0x[0-9a-fA-F]+", root.splitlines()[0] if root else "")

active_match = re.search(r"_NET_ACTIVE_WINDOW.*?(0x[0-9a-fA-F]+)", root)
active_id = active_match.group(1).lower() if active_match else ""

# Atualiza cache da janela ativa em segundo plano
if active_id:
    wid_dec_active = int(active_id, 16)
    cache_cmd = (
        f"xwd -id {active_id} -silent -out /tmp/win_cache/{wid_dec_active}.xwd 2>/dev/null && "
        f"convert /tmp/win_cache/{wid_dec_active}.xwd -resize 380x230\\> /tmp/win_cache/{wid_dec_active}.png 2>/dev/null && "
        f"rm -f /tmp/win_cache/{wid_dec_active}.xwd"
    )
    subprocess.Popen(["sh", "-c", cache_cmd], env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

items = []
for wid in ids:
    info = run_xprop(["-id", wid, "_NET_WM_NAME", "WM_NAME", "WM_CLASS"])
    name_match = re.search(r'(?:_NET_WM_NAME|WM_NAME).*?=\s*"([^"]+)"', info)
    class_match = re.search(r'WM_CLASS.*?=\s*"([^"]+)"', info)

    title = name_match.group(1).strip() if name_match else ""
    wclass = class_match.group(1).strip() if class_match else ""

    if not title and not wclass:
        continue

    # Se o titulo for muito curto (ex: "~" no kitty), usa o nome da classe
    if wclass.lower() == "kitty" and len(title) <= 3:
        display_title = f"Kitty ({title})" if title else "Kitty"
    else:
        display_title = title or wclass

    short = (display_title[:16] + "…") if len(display_title) > 17 else display_title
    wid_dec = int(wid, 16)

    focus_cmd = f"i3-msg [id={wid_dec}] focus"
    kill_cmd = f"i3-msg [id={wid_dec}] kill"
    preview_cmd = f"$HOME/.config/polybar/scripts/show-preview.sh {wid_dec}"

    label = f"%{{F#F9E2AF}}[{short}]%{{F-}}" if wid.lower() == active_id else short
    title_btn = f"%{{A1:{focus_cmd}:}}%{{A3:{preview_cmd}:}}{label}%{{A}}%{{A}}"
    close_btn = f"%{{A1:{kill_cmd}:}}%{{F#E06C75}}×%{{F-}}%{{A}}"
    items.append(f"{title_btn} {close_btn}")

print("  |  ".join(items) if items else "Sem janelas")
