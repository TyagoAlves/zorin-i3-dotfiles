#!/usr/bin/env python3
import sys
import subprocess
import gi
gi.require_version("Gtk", "3.0")
gi.require_version("Gdk", "3.0")
from gi.repository import Gtk, Gdk, GdkPixbuf

def capture_window_pixbuf(wid_hex: str, max_w: int = 380, max_h: int = 230):
    import os
    env = os.environ.copy()
    env.setdefault("DISPLAY", ":0")
    wid_dec = str(int(wid_hex, 16))
    xwd_path = "/tmp/win_preview.xwd"
    png_path = "/tmp/win_preview.png"
    cache_path = f"/tmp/win_cache/{wid_dec}.png"
    os.makedirs("/tmp/win_cache", exist_ok=True)
    # 1. Tenta captura ao vivo (funciona quando a janela esta visivel)
    try:
        subprocess.run(["xwd", "-id", wid_hex, "-silent", "-out", xwd_path], env=env, timeout=2, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(["convert", xwd_path, "-resize", f"{max_w}x{max_h}>", png_path], env=env, timeout=3, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(["cp", "-f", png_path, cache_path], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return GdkPixbuf.Pixbuf.new_from_file(png_path)
    except Exception:
        pass
    # 2. Se estiver em outro workspace (unmapped), usa a ultima miniatura salva
    if os.path.exists(cache_path):
        try:
            return GdkPixbuf.Pixbuf.new_from_file(cache_path)
        except Exception:
            pass
    return None

def main():
    if len(sys.argv) < 3:
        sys.exit(1)
    wid_dec = sys.argv[1]
    wid_hex = hex(int(wid_dec))
    title = " ".join(sys.argv[2:])

    win = Gtk.Window(type=Gtk.WindowType.POPUP)
    win.set_title("Window Preview")
    win.set_keep_above(True)
    win.set_skip_taskbar_hint(True)
    win.set_border_width(8)

    css = b"""
    window { background-color: #1E2028; border: 1px solid #3584E4; border-radius: 8px; }
    label { color: #ECEFF4; font-weight: bold; font-size: 11px; }
    button.close-btn { background: #E06C75; color: #FFFFFF; border-radius: 4px; padding: 2px 8px; font-weight: bold; }
    button.focus-btn { background: #3584E4; color: #FFFFFF; border-radius: 4px; padding: 3px 10px; }
    """
    provider = Gtk.CssProvider()
    provider.load_from_data(css)
    Gtk.StyleContext.add_provider_for_screen(
        Gdk.Screen.get_default(), provider, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
    )

    vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
    win.add(vbox)

    header = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
    lbl = Gtk.Label(label=(title[:34] + "…") if len(title) > 35 else title)
    lbl.set_halign(Gtk.Align.START)
    header.pack_start(lbl, True, True, 0)

    btn_close = Gtk.Button(label="×")
    btn_close.get_style_context().add_class("close-btn")
    def on_close(_):
        subprocess.run(["i3-msg", f"[id={wid_dec}] kill"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        Gtk.main_quit()
    btn_close.connect("clicked", on_close)
    header.pack_end(btn_close, False, False, 0)
    vbox.pack_start(header, False, False, 0)

    pb = capture_window_pixbuf(wid_hex)
    if pb:
        img = Gtk.Image.new_from_pixbuf(pb)
        ev = Gtk.EventBox()
        ev.add(img)
        def on_img_click(_w, _e):
            subprocess.run(["i3-msg", f"[id={wid_dec}] focus"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            Gtk.main_quit()
        ev.connect("button-press-event", on_img_click)
        vbox.pack_start(ev, True, True, 0)
    else:
        ph = Gtk.Label(label="Clique em Focar para abrir esta janela")
        ph.set_margin_top(16)
        ph.set_margin_bottom(16)
        vbox.pack_start(ph, True, True, 0)

    btn_focus = Gtk.Button(label="Focar janela")
    btn_focus.get_style_context().add_class("focus-btn")
    def on_focus(_):
        subprocess.run(["i3-msg", f"[id={wid_dec}] focus"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        Gtk.main_quit()
    btn_focus.connect("clicked", on_focus)
    vbox.pack_start(btn_focus, False, False, 0)

    win.connect("key-press-event", lambda _w, e: Gtk.main_quit() if e.keyval == Gdk.KEY_Escape else None)
    # Fecha ao clicar fora ou apertar Esc (evita fechar instantaneamente ao abrir)

    # Posiciona proximo ao ponteiro do mouse (acima da barra inferior)
    display = Gdk.Display.get_default()
    seat = display.get_default_seat()
    pointer = seat.get_pointer()
    _, px, py = pointer.get_position()
    win.show_all()
    win.realize()
    ww, wh = win.get_size()
    win.move(max(10, px - ww // 2), max(10, py - wh - 18))

    Gtk.main()

if __name__ == "__main__":
    main()
