#!/usr/bin/env python3
import re
import subprocess
import gi
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk, Gdk

def get_volume():
    try:
        out = subprocess.check_output(["pactl", "get-sink-volume", "@DEFAULT_SINK@"], text=True)
        m = re.search(r"(\d+)%", out)
        return int(m.group(1)) if m else 50
    except Exception:
        return 50

def is_muted():
    try:
        out = subprocess.check_output(["pactl", "get-sink-mute", "@DEFAULT_SINK@"], text=True)
        return "yes" in out.lower()
    except Exception:
        return False

class VolumePopup(Gtk.Window):
    def __init__(self):
        super().__init__(type=Gtk.WindowType.TOPLEVEL)
        self.set_title("Volume")
        self.set_decorated(False)
        self.set_resizable(False)
        self.set_keep_above(True)
        self.set_skip_taskbar_hint(True)
        self.set_skip_pager_hint(True)
        self.set_default_size(240, 100)

        css = Gtk.CssProvider()
        css.load_from_data(b"""
            window {
                background-color: #181a24;
                border: 1px solid rgba(255,255,255,0.14);
                border-radius: 10px;
                color: #e6edf3;
            }
            button {
                background: rgba(255,255,255,0.08);
                color: #e6edf3;
                border: 1px solid rgba(255,255,255,0.12);
                border-radius: 6px;
                padding: 4px 10px;
            }
            button:hover {
                background: rgba(255,255,255,0.16);
            }
        """)
        Gtk.StyleContext.add_provider_for_screen(
            Gdk.Screen.get_default(), css, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
        )

        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        box.set_margin_top(12)
        box.set_margin_bottom(12)
        box.set_margin_start(14)
        box.set_margin_end(14)
        self.add(box)

        vol = get_volume()
        self.lbl = Gtk.Label(label=f"Volume: {vol}%", xalign=0)
        box.pack_start(self.lbl, False, False, 0)

        self.scale = Gtk.Scale.new_with_range(Gtk.Orientation.HORIZONTAL, 0, 150, 2)
        self.scale.set_draw_value(False)
        self.scale.set_value(vol)
        self.scale.connect("value-changed", self.on_change)
        box.pack_start(self.scale, False, False, 0)

        self.btn_mute = Gtk.Button(label="Desmutar" if is_muted() else "Silenciar")
        self.btn_mute.connect("clicked", self.on_mute)
        box.pack_start(self.btn_mute, False, False, 0)

        self.connect("focus-out-event", lambda *_: Gtk.main_quit())
        self.connect("key-press-event", self.on_key)
        self.show_all()

        disp = Gdk.Display.get_default()
        mon = disp.get_primary_monitor() or disp.get_monitor(0)
        geom = mon.get_geometry()
        alloc = self.get_allocation()
        x = geom.x + geom.width - alloc.width - 140
        y = geom.y + geom.height - alloc.height - 46
        self.move(x, y)

    def on_change(self, scale):
        v = int(scale.get_value())
        self.lbl.set_text(f"Volume: {v}%")
        subprocess.Popen(["pactl", "set-sink-volume", "@DEFAULT_SINK@", f"{v}%"],
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    def on_mute(self, *_):
        subprocess.run(["pactl", "set-sink-mute", "@DEFAULT_SINK@", "toggle"],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        self.btn_mute.set_label("Desmutar" if is_muted() else "Silenciar")

    def on_key(self, _widget, event):
        if event.keyval == Gdk.KEY_Escape:
            Gtk.main_quit()

if __name__ == "__main__":
    app = VolumePopup()
    Gtk.main()
