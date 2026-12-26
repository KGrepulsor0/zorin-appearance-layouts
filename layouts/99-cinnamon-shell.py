import gi
import zorin_appearance.Layouts.layout as layout
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk, Gio, GLib


class CinnamonShell(layout.Layout, Gtk.Box):

    __metaclass__ = layout.LayoutBox

    environment = 'zorin:GNOME'

    def __init__(self):
        Gtk.Box.__init__(self)

        self.enabled_extensions = [
            'zorin-tiling-shell@zorinos.com',
            'zorin-menu@zorinos.com',
            'zorin-taskbar@zorinos.com',
            'zorin-appindicator@zorinos.com']
        self.disabled_extensions = [
            'zorin-dash@zorinos.com',
            'zorin-hide-activities-move-clock@zorinos.com']
        self.settings = [
            ('org.gnome.desktop.wm.preferences', 'button-layout',
             GLib.Variant('s', ':minimize,maximize,close')),
            ('org.gnome.desktop.interface', 'enable-hot-corners',
             GLib.Variant('b', False)),
            ('org.gnome.shell.extensions.zorin-menu', 'layout',
             GLib.Variant('s', 'MINT')),
            ('org.gnome.shell.extensions.zorin-taskbar', 'group-apps',
             GLib.Variant('b', True)),
            ('org.gnome.shell.extensions.zorin-taskbar', 'group-apps-label-max-width',
             GLib.Variant('i', 150)),
            ('org.gnome.shell.extensions.zorin-taskbar', 'stockgs-keep-top-panel',
             GLib.Variant('b', False)),
            ('org.gnome.shell.extensions.zorin-taskbar', 'panel-positions',
             GLib.Variant('s', '{}')),
            ('org.gnome.shell.extensions.zorin-taskbar', 'panel-lengths',
             GLib.Variant('s', '{}')),
            ('org.gnome.shell.extensions.zorin-taskbar', 'panel-sizes',
             GLib.Variant('s', '{"0":40,"1":40,"2":40}')),
            ('org.gnome.shell.extensions.zorin-taskbar', 'panel-element-positions',
             GLib.Variant('s', '{"0":['
                          '{"element":"leftBox","visible":true,"position":"stackedTL"},'
                          '{"element":"showAppsButton","visible":false,"position":"stackedTL"},'
                          '{"element":"taskbar","visible":true,"position":"stackedTL"},'
                          '{"element":"centerBox","visible":true,"position":"stackedBR"},'
                          '{"element":"activitiesButton","visible":false,"position":"stackedBR"},'
                          '{"element":"rightBox","visible":true,"position":"stackedBR"},'
                          '{"element":"systemMenu","visible":true,"position":"stackedBR"},'
                          '{"element":"dateMenu","visible":true,"position":"stackedBR"}]}'))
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

        # Panel
        cr.move_to(2, height - 12)
        cr.line_to(width - 2, height - 12)
        cr.stroke()

        # Menu button
        cr.rectangle(5, height - 9, 6, 6)
        cr.fill()

        # Window list
        cr.rectangle(15, height - 9, 22, 5)
        cr.rectangle(41, height - 9, 22, 5)
        cr.stroke()

        # Indicators and clock
        cr.rectangle(width - 34, height - 7, 16, 2)
        cr.rectangle(width - 14, height - 7, 10, 2)
        cr.fill()

        # Open menu (Linux Mint style)
        menu_w, menu_h = round(width * 0.55), round(height * 0.6)
        menu_x, menu_y = 4, height - 15 - menu_h
        cr.rectangle(menu_x, menu_y, menu_w, menu_h)
        cr.stroke()

        # Sidebar with favorites
        side = menu_x + 14
        cr.move_to(side, menu_y)
        cr.line_to(side, menu_y + menu_h)
        cr.stroke()
        step = (menu_h - 6) / 5
        for i in range(5):
            cr.rectangle(menu_x + 4, menu_y + 5 + i * step, 6, 6)
        cr.fill()

        # Search box
        cr.rectangle(side + 4, menu_y + 5, menu_w - 22, 6)
        cr.stroke()

        # Categories (left column) and applications (right column)
        column = (menu_w - 14) / 2
        row = (menu_h - 18) / 4
        for i in range(4):
            y = menu_y + 16 + i * row
            for x in (side + 5, side + 3 + column):
                cr.rectangle(x, y, 4, 4)
                cr.rectangle(x + 7, y + 1, column - 16, 2)
        cr.fill()
