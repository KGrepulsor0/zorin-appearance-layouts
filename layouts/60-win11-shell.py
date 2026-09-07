import gi
import zorin_appearance.Layouts.layout as layout
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk, Gio, GLib

class Win11Shell(layout.Layout, Gtk.Box):
    __metaclass__ = layout.LayoutBox
    environment = 'zorin:GNOME'

    def __init__(self):
        Gtk.Box.__init__(self)
        self.enabled_extensions = [
            'zorin-tiling-shell@zorinos.com','zorin-menu@zorinos.com', 'zorin-taskbar@zorinos.com']
        self.disabled_extensions = ['add-to-desktop@tommimon.github.com', 'apps-menu@gnome-shell-extensions.gcampax.github.com', 'places-menu@gnome-shell-extensions.gcampax.github.com']
        self.settings = [
            ('org.gnome.desktop.wm.preferences', 'button-layout', GLib.Variant('s', 'appmenu:minimize,maximize,close')),
            ('org.gnome.desktop.interface', 'enable-hot-corners', GLib.Variant('b', False)),
            ('org.gnome.desktop.interface', 'zorin-display-overview-on-startup', GLib.Variant('b', False)),
            ('org.gnome.shell.extensions.zorin-menu', 'layout', GLib.Variant('s', 'APP_GRID')),
            ('org.gnome.shell.extensions.zorin-taskbar', 'stockgs-keep-top-panel', GLib.Variant('b', False)),
            ('org.gnome.shell.extensions.zorin-taskbar', 'panel-positions', GLib.Variant('s', '{"0":"BOTTOM"}')),
            ('org.gnome.shell.extensions.zorin-taskbar', 'panel-lengths', GLib.Variant('s', '{}')),
            ('org.gnome.shell.extensions.zorin-taskbar', 'panel-element-positions', GLib.Variant('s', '{"0":[{"element":"leftBox","visible":true,"position":"centerMonitor"},{"element":"taskbar","visible":true,"position":"centerMonitor"},{"element":"showAppsButton","visible":false,"position":"centerMonitor"},{"element":"centerBox","visible":true,"position":"stackedBR"},{"element":"rightBox","visible":true,"position":"stackedBR"},{"element":"systemMenu","visible":true,"position":"stackedBR"},{"element":"dateMenu","visible":true,"position":"stackedBR"}]}')),
            ('org.gnome.shell.extensions.zorin-taskbar', 'intellihide', GLib.Variant('b', False))
        ]

        preview = Gtk.DrawingArea()
        preview.connect('draw', self.draw_layout_preview)
        preview.set_size_request(layout.LAYOUT_PREVIEW_WIDTH, layout.LAYOUT_PREVIEW_HEIGHT)
        self.pack_start(preview, True, False, 0)

    def draw_layout_preview(self, widget, cr):
        style_context = widget.get_style_context()
        color = style_context.get_color(Gtk.StateFlags.NORMAL)
        cr.set_source_rgba(*color)
        cr.set_line_width(2)
        cr.rectangle(1, 1, layout.LAYOUT_PREVIEW_WIDTH - 2, layout.LAYOUT_PREVIEW_HEIGHT - 2)
        cr.stroke()
        cr.move_to(2, layout.LAYOUT_PREVIEW_HEIGHT - 16)
        cr.line_to(layout.LAYOUT_PREVIEW_WIDTH - 2, layout.LAYOUT_PREVIEW_HEIGHT - 16)
        cr.stroke()
        center_x = (layout.LAYOUT_PREVIEW_WIDTH / 2) - 35
        cr.rectangle(center_x, layout.LAYOUT_PREVIEW_HEIGHT - 13, 10, 10)
        cr.stroke()
        for offset in [16, 28, 40, 52]:
            cr.rectangle(center_x + offset, layout.LAYOUT_PREVIEW_HEIGHT - 12, 8, 8)
            cr.fill()
        cr.rectangle(layout.LAYOUT_PREVIEW_WIDTH - 30, layout.LAYOUT_PREVIEW_HEIGHT - 11, 24, 6)
        cr.fill()
