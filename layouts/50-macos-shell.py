import gi
import zorin_appearance.Layouts.layout as layout
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk, Gio, GLib


class MacOsShell(layout.Layout, Gtk.Box):

    __metaclass__ = layout.LayoutBox

    environment = 'zorin:GNOME'

    def __init__(self):
        Gtk.Box.__init__(self)

        self.enabled_extensions = [
            'zorin-tiling-shell@zorinos.com',
            'zorin-menu@zorinos.com',
            'zorin-hide-activities-move-clock@zorinos.com',
            'zorin-appindicator@zorinos.com',
            'zorin-dash@zorinos.com']
        self.disabled_extensions = [
            'zorin-taskbar@zorinos.com',
            'add-to-desktop@tommimon.github.com',
            'apps-menu@gnome-shell-extensions.gcampax.github.com',
            'places-menu@gnome-shell-extensions.gcampax.github.com']
        self.settings = [
            ('org.gnome.desktop.wm.preferences', 'button-layout',
             GLib.Variant('s', 'close,minimize,maximize:')),
            ('org.gnome.desktop.interface', 'enable-hot-corners',
             GLib.Variant('b', False)),
            ('org.gnome.shell.extensions.zorin-menu', 'logo-icon',
             GLib.Variant('b', True)),
            ('org.gnome.shell.extensions.zorin-menu', 'layout',
             GLib.Variant('s', 'ALL')),
            ('org.gnome.shell.extensions.zorin-dash', 'dock-position',
             GLib.Variant('s', 'BOTTOM')),
            ('org.gnome.shell.extensions.zorin-dash', 'extend-height',
             GLib.Variant('b', False)),
            ('org.gnome.shell.extensions.zorin-dash', 'dock-fixed',
             GLib.Variant('b', False)),
            ('org.gnome.shell.extensions.zorin-dash', 'dash-max-icon-size',
             GLib.Variant('i', 48)),
            ('org.gnome.shell.extensions.zorin-dash', 'autohide',
             GLib.Variant('b', True)),
            ('org.gnome.shell.extensions.zorin-dash', 'intellihide',
             GLib.Variant('b', True)),
            ('org.gnome.shell.extensions.zorin-dash', 'show-trash',
             GLib.Variant('b', False)),
            ('org.gnome.shell.extensions.zorin-dash', 'show-mounts',
             GLib.Variant('b', False)),
            ('org.gnome.shell.extensions.zorin-dash', 'show-show-apps-button',
             GLib.Variant('b', True)),
            ('org.gnome.shell.extensions.zorin-dash', 'show-apps-at-top',
             GLib.Variant('b', True))
            ]

        preview = Gtk.DrawingArea()
        preview.connect('draw', self.draw_layout_preview)
        preview.set_size_request(layout.LAYOUT_PREVIEW_WIDTH,
                                 layout.LAYOUT_PREVIEW_HEIGHT)

        self.pack_start(preview, True, False, 0)

    def draw_layout_preview(self, widget, cr):
        style_context = widget.get_style_context()
        color = style_context.get_color(Gtk.StateFlags.NORMAL)
        cr.set_source_rgba(*color)

        width = layout.LAYOUT_PREVIEW_WIDTH
        height = layout.LAYOUT_PREVIEW_HEIGHT

        # Outline
        cr.set_line_width(2)
        cr.rectangle(1, 1, width - 2, height - 2)
        cr.stroke()

        # Top panel
        cr.move_to(2, 9)
        cr.line_to(width - 2, 9)
        cr.stroke()

        # Menu button
        cr.rectangle(4, 4, 4, 2)
        cr.fill()

        # Indicators and clock (moved to the right)
        cr.rectangle(width - 36, 4, 18, 2)
        cr.rectangle(width - 14, 4, 10, 2)
        cr.fill()

        # Dock
        dock_w = 90
        dock_x = (width - dock_w) / 2
        cr.rectangle(dock_x, height - 19, dock_w, 15)
        cr.stroke()

        # App grid button, first item of the dock
        for x in (7, 12):
            for y in (15, 10):
                cr.rectangle(dock_x + x, height - y, 3, 3)
        cr.fill()

        # Dock icons
        for offset in (22, 35, 48, 61, 74):
            cr.rectangle(dock_x + offset, height - 15, 8, 7)
            cr.fill()
