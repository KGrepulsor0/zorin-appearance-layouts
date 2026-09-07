import gi
import zorin_appearance.Layouts.layout as layout
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk, Gio, GLib

class ElementaryShell(layout.Layout, Gtk.Box):
    __metaclass__ = layout.LayoutBox
    environment = "zorin:GNOME"

    def __init__(self):
        Gtk.Box.__init__(self)
        self.enabled_extensions = [
            'zorin-tiling-shell@zorinos.com',
            "zorin-menu@zorinos.com",
            "zorin-appindicator@zorinos.com",
            "zorin-dash@zorinos.com"
        ]
        self.disabled_extensions = [
            "zorin-taskbar@zorinos.com",
            "zorin-hide-activities-move-clock@zorinos.com"
        ]
        self.settings = [
            ("org.gnome.desktop.wm.preferences", "button-layout", GLib.Variant("s", "close:maximize")),
            ("org.gnome.desktop.interface", "enable-hot-corners", GLib.Variant("b", False)),
            ("org.gnome.shell.extensions.zorin-menu", "layout", GLib.Variant("s", "APP_GRID")),
            ("org.gnome.shell.extensions.zorin-dash", "dock-position", GLib.Variant("s", "BOTTOM")),
            ("org.gnome.shell.extensions.zorin-dash", "extend-height", GLib.Variant("b", False)),
            ("org.gnome.shell.extensions.zorin-dash", "dock-fixed", GLib.Variant("b", False)),
            ("org.gnome.shell.extensions.zorin-dash", "custom-theme-shrink", GLib.Variant("b", True)),
            ("org.gnome.shell.extensions.zorin-dash", "dash-max-icon-size", GLib.Variant("i", 48)),
            ("org.gnome.shell.extensions.zorin-dash", "autohide", GLib.Variant("b", True)),
            ("org.gnome.shell.extensions.zorin-dash", "show-trash", GLib.Variant("b", False))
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
        cr.rectangle(2, 2, layout.LAYOUT_PREVIEW_WIDTH - 4, 10)
        cr.stroke()
        dock_w = 90
        dock_x = (layout.LAYOUT_PREVIEW_WIDTH - dock_w) / 2
        cr.rectangle(dock_x, layout.LAYOUT_PREVIEW_HEIGHT - 20, dock_w, 15)
        cr.stroke()
