import gi
import zorin_appearance.Layouts.layout as layout
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk, Gio, GLib


class UbuntuShell(layout.Layout, Gtk.Box):

    __metaclass__ = layout.LayoutBox

    environment = 'zorin:GNOME'

    def __init__(self):
        Gtk.Box.__init__(self)

        self.enabled_extensions = [
            'zorin-tiling-shell@zorinos.com',
            'zorin-appindicator@zorinos.com',
            'zorin-dash@zorinos.com']
        self.disabled_extensions = [
            'zorin-menu@zorinos.com',
            'zorin-taskbar@zorinos.com',
            'zorin-hide-activities-move-clock@zorinos.com']
        self.settings = [
            ('org.gnome.desktop.wm.preferences', 'button-layout', GLib.Variant('s', 'close,minimize,maximize:')),
            ('org.gnome.desktop.interface', 'enable-hot-corners', GLib.Variant('b', False)),
            ('org.gnome.shell.extensions.zorin-dash', 'dock-position', GLib.Variant('s', 'LEFT')),
            ('org.gnome.shell.extensions.zorin-dash', 'extend-height', GLib.Variant('b', True)),
            ('org.gnome.shell.extensions.zorin-dash', 'dock-fixed', GLib.Variant('b', True)),
            ('org.gnome.shell.extensions.zorin-dash', 'dash-max-icon-size', GLib.Variant('i', 48)),
            ('org.gnome.shell.extensions.zorin-dash', 'autohide', GLib.Variant('b', False)),
            ('org.gnome.shell.extensions.zorin-dash', 'show-trash', GLib.Variant('b', True)),
            ('org.gnome.shell.extensions.zorin-dash', 'show-show-apps-button', GLib.Variant('b', True)),
            ('org.gnome.shell.extensions.zorin-dash', 'show-apps-at-top', GLib.Variant('b', False))
            ]

        preview = Gtk.DrawingArea()
        preview.connect('draw', self.draw_layout_preview)
        preview.set_size_request(layout.LAYOUT_PREVIEW_WIDTH, layout.LAYOUT_PREVIEW_HEIGHT)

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

        # Activities, clock and indicators
        cr.rectangle(4, 4, 8, 2)
        cr.rectangle(width / 2 - 5, 4, 10, 2)
        cr.rectangle(width - 34, 4, 30, 2)
        cr.fill()

        # Left dock, full height
        cr.move_to(19, 9)
        cr.line_to(19, height - 2)
        cr.stroke()

        # Dock icons, as many as fit above the app grid button
        y = 14
        while y + 8 <= height - 19:
            cr.rectangle(6, y, 8, 8)
            y += 13
        cr.fill()

        # App grid button, at the bottom of the dock
        for x in (6, 11):
            for offset in (13, 8):
                cr.rectangle(x, height - offset, 3, 3)
        cr.fill()
