import gi
import zorin_appearance.Layouts.layout as layout
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk, Gio, GLib

class CinnamonShell(layout.Layout, Gtk.Box):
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
            ("org.gnome.shell.extensions.zorin-menu", "layout", GLib.Variant("s", "MINT")),
            ("org.gnome.shell.extensions.zorin-taskbar", "group-apps", GLib.Variant("b", False)),
            ("org.gnome.shell.extensions.zorin-taskbar", "group-apps-label-max-width", GLib.Variant("i", 150)),
            ("org.gnome.shell.extensions.zorin-taskbar", "stockgs-keep-top-panel", GLib.Variant("b", False)),
            ("org.gnome.shell.extensions.zorin-taskbar", "panel-positions", GLib.Variant("s", "{}")),
            ("org.gnome.shell.extensions.zorin-taskbar", "panel-lengths", GLib.Variant("s", "{}")),
            ("org.gnome.shell.extensions.zorin-taskbar", "panel-sizes", GLib.Variant("s", '{"0":40,"1":40,"2":40}')),
            ("org.gnome.shell.extensions.zorin-taskbar", "panel-element-positions", GLib.Variant("s", '{"0":[{"element":"leftBox","visible":true,"position":"stackedTL"},{"element":"showAppsButton","visible":false,"position":"stackedTL"},{"element":"taskbar","visible":true,"position":"stackedTL"},{"element":"centerBox","visible":true,"position":"stackedBR"},{"element":"activitiesButton","visible":false,"position":"stackedBR"},{"element":"rightBox","visible":true,"position":"stackedBR"},{"element":"systemMenu","visible":true,"position":"stackedBR"},{"element":"dateMenu","visible":true,"position":"stackedBR"}]}'))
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
        cr.rectangle(2, layout.LAYOUT_PREVIEW_HEIGHT - 10, layout.LAYOUT_PREVIEW_WIDTH - 4, 8)
        cr.stroke()
        cr.rectangle(5, layout.LAYOUT_PREVIEW_HEIGHT - 9, 6, 6)
        cr.fill()
        cr.rectangle(14, layout.LAYOUT_PREVIEW_HEIGHT - 9, 22, 6)
        cr.stroke()
        cr.rectangle(38, layout.LAYOUT_PREVIEW_HEIGHT - 9, 22, 6)
        cr.stroke()
