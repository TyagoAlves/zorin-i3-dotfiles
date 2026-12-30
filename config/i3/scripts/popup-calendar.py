#!/usr/bin/env python3
import gi
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk, Gdk

class CalendarPopup(Gtk.Window):
    def __init__(self):
        super().__init__(type=Gtk.WindowType.TOPLEVEL)
        self.set_title("Calendário")
        self.set_decorated(False)
        self.set_resizable(False)
        self.set_keep_above(True)
        self.set_skip_taskbar_hint(True)
        self.set_skip_pager_hint(True)

        css = Gtk.CssProvider()
        css.load_from_data(b"""
            window {
                background-color: #181a24;
                border: 1px solid rgba(255,255,255,0.14);
                border-radius: 10px;
                color: #e6edf3;
            }
            calendar {
                background-color: #181a24;
                color: #e6edf3;
                border: none;
                padding: 6px;
            }
            calendar:selected {
                background-color: #3584e4;
                color: #ffffff;
                border-radius: 6px;
            }
        """)
        Gtk.StyleContext.add_provider_for_screen(
            Gdk.Screen.get_default(), css, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
        )

        cal = Gtk.Calendar()
        cal.set_margin_top(8)
        cal.set_margin_bottom(8)
        cal.set_margin_start(8)
        cal.set_margin_end(8)
        self.add(cal)

        self.connect("focus-out-event", lambda *_: Gtk.main_quit())
        self.connect("key-press-event", self.on_key)
        self.show_all()

        # Posiciona no canto inferior direito, acima da Polybar
        disp = Gdk.Display.get_default()
        mon = disp.get_primary_monitor() or disp.get_monitor(0)
        geom = mon.get_geometry()
        alloc = self.get_allocation()
        x = geom.x + geom.width - alloc.width - 12
        y = geom.y + geom.height - alloc.height - 46
        self.move(x, y)

    def on_key(self, _widget, event):
        if event.keyval == Gdk.KEY_Escape:
            Gtk.main_quit()

if __name__ == "__main__":
    app = CalendarPopup()
    Gtk.main()
