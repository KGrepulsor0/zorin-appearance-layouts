import gi
import zorin_appearance.Layouts.layout as layout
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk, Gio, GLib

class CompactShell(layout.Layout, Gtk.Box):
    __metaclass__ = layout.LayoutBox
    environment = "zorin:GNOME"

    def __init__(self):
        Gtk.Box.__init__(self)
        self.enabled_extensions = [
            'zorin-tiling-shell@zorinos.com',
            "zorin-menu@zorinos.com",
            "zorin-taskbar@zorinos.com",
            "zorin-appindicator@zorinos.com"
        ]
        self.disabled_extensions = [
            "zorin-dash@zorinos.com",
            "zorin-hide-activities-move-clock@zorinos.com"
        ]
        self.settings = [
            ("org.gnome.desktop.wm.preferences", "button-layout", GLib.Variant("s", ":minimize,maximize,close")),
            ("org.gnome.desktop.interface", "enable-hot-corners", GLib.Variant("b", False)),
            ("org.gnome.shell.extensions.zorin-menu", "layout", GLib.Variant("s", "APP_GRID")),
            ("org.gnome.shell.extensions.zorin-taskbar", "group-apps", GLib.Variant("b", True)),
            ("org.gnome.shell.extensions.zorin-taskbar", "group-apps-use-launchers", GLib.Variant("b", False)),
            ("org.gnome.shell.extensions.zorin-taskbar", "stockgs-keep-top-panel", GLib.Variant("b", False)),
            ("org.gnome.shell.extensions.zorin-taskbar", "panel-positions", GLib.Variant("s", '{"0":"BOTTOM"}')),
            ("org.gnome.shell.extensions.zorin-taskbar", "panel-sizes", GLib.Variant("s", '{"0":44,"1":44,"2":44}')),
            ("org.gnome.shell.extensions.zorin-taskbar", "panel-lengths", GLib.Variant("s", '{"0":-1,"1":-1,"2":-1}')),
            ("org.gnome.shell.extensions.zorin-taskbar", "panel-element-positions", GLib.Variant("s", '{"0":[{"element":"showAppsButton","visible":false,"position":"centerMonitor"},{"element":"leftBox","visible":true,"position":"centerMonitor"},{"element":"taskbar","visible":true,"position":"centerMonitor"},{"element":"centerBox","visible":true,"position":"centerMonitor"},{"element":"activitiesButton","visible":false,"position":"centerMonitor"},{"element":"rightBox","visible":true,"position":"centerMonitor"},{"element":"systemMenu","visible":true,"position":"centerMonitor"},{"element":"dateMenu","visible":true,"position":"centerMonitor"}]}'))
        ]

        preview = Gtk.DrawingArea()
        preview.connect("draw", self.draw_layout_preview)
        preview.set_size_request(layout.LAYOUT_PREVIEW_WIDTH, layout.LAYOUT_PREVIEW_HEIGHT)
        self.pack_start(preview, True, False, 0)

    def draw_layout_preview(self, widget, cr):
        style_context = widget.get_style_context()
        color = style_context.get_color(Gtk.StateFlags.NORMAL)
        cr.set_source_rgba(*color)
        cr.set_line_width(2)
        cr.rectangle(1, 1, layout.LAYOUT_PREVIEW_WIDTH - 2, layout.LAYOUT_PREVIEW_HEIGHT - 2)
        cr.stroke()
        island_w = 70
        island_x = (layout.LAYOUT_PREVIEW_WIDTH - island_w) / 2
        cr.rectangle(island_x, layout.LAYOUT_PREVIEW_HEIGHT - 12, island_w, 8)
        cr.stroke()
        cr.rectangle(island_x + 4, layout.LAYOUT_PREVIEW_HEIGHT - 10, 4, 4)
        cr.fill()
        for offset in [12, 18, 24]:
            cr.rectangle(island_x + offset, layout.LAYOUT_PREVIEW_HEIGHT - 10, 4, 4)
            cr.fill()
        cr.rectangle(island_x + 50, layout.LAYOUT_PREVIEW_HEIGHT - 10, 14, 4)
        cr.stroke()
