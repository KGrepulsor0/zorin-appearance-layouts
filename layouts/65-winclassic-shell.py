import gi
import zorin_appearance.Layouts.layout as layout
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk, Gio, GLib


class WindowsClassicShell(layout.Layout, Gtk.Box):

    __metaclass__ = layout.LayoutBox

    environment = 'zorin:GNOME'

    def __init__(self):
        Gtk.Box.__init__(self)

        self.enabled_extensions = [
            'zorin-menu@zorinos.com',
            'zorin-taskbar@zorinos.com',
            'zorin-appindicator@zorinos.com']
        self.disabled_extensions = [
            'add-to-desktop@tommimon.github.com',
            'apps-menu@gnome-shell-extensions.gcampax.github.com',
            'places-menu@gnome-shell-extensions.gcampax.github.com',
            'zorin-dash@zorinos.com',
            'zorin-hide-activities-move-clock@zorinos.com']
        self.settings = [
            ('org.gnome.desktop.wm.preferences', 'button-layout',
             GLib.Variant('s', 'appmenu:minimize,maximize,close')),
            ('org.gnome.desktop.interface', 'enable-hot-corners',
             GLib.Variant('b', False)),
            ('org.gnome.desktop.interface', 'zorin-display-overview-on-startup',
             GLib.Variant('b', False)),
            ('org.gnome.shell.extensions.zorin-menu', 'layout',
             GLib.Variant('s', 'APPS_ONLY')),
            ('org.gnome.shell.extensions.zorin-taskbar', 'stockgs-keep-top-panel',
             GLib.Variant('b', False)),
            ('org.gnome.shell.extensions.zorin-taskbar', 'panel-positions',
             GLib.Variant('s', '{"0":"BOTTOM"}')),
            ('org.gnome.shell.extensions.zorin-taskbar', 'panel-lengths',
             GLib.Variant('s', '{}')),
            ('org.gnome.shell.extensions.zorin-taskbar', 'panel-sizes',
             GLib.Variant('s', '{"0":40,"1":40,"2":40}')),
            ('org.gnome.shell.extensions.zorin-taskbar', 'panel-element-positions',
             GLib.Variant('s', '{"0":['
                          '{"element":"leftBox","visible":true,"position":"stackedTL"},'
                          '{"element":"showAppsButton","visible":false,"position":"stackedTL"},'
                          '{"element":"activitiesButton","visible":false,"position":"stackedTL"},'
                          '{"element":"taskbar","visible":true,"position":"stackedTL"},'
                          '{"element":"centerBox","visible":true,"position":"stackedBR"},'
                          '{"element":"rightBox","visible":true,"position":"stackedBR"},'
                          '{"element":"systemMenu","visible":true,"position":"stackedBR"},'
                          '{"element":"dateMenu","visible":true,"position":"stackedBR"}]}')),
            ('org.gnome.shell.extensions.zorin-taskbar', 'intellihide',
             GLib.Variant('b', False)),

            # One button per window, with its title, plus separate pinned icons
            ('org.gnome.shell.extensions.zorin-taskbar', 'group-apps',
             GLib.Variant('b', False)),
            ('org.gnome.shell.extensions.zorin-taskbar', 'group-apps-use-launchers',
             GLib.Variant('b', True)),
            ('org.gnome.shell.extensions.zorin-taskbar', 'show-favorites',
             GLib.Variant('b', True)),
            ('org.gnome.shell.extensions.zorin-taskbar', 'show-running-apps',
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

        # Taskbar
        cr.rectangle(4, height - 15, width - 8, 11)
        cr.stroke()

        # Menu button and pinned apps
        for x in (7, 17, 26, 35):
            cr.rectangle(x, height - 12, 5, 5)
        cr.fill()

        # Open windows: icon and title
        for x in (46, 84):
            cr.rectangle(x, height - 12, 5, 5)
            cr.rectangle(x + 8, height - 10.5, 24, 2)
        cr.fill()

        # Indicators, date and time
        cr.rectangle(width - 34, height - 10.5, 10, 2)
        cr.rectangle(width - 20, height - 10.5, 13, 2)
        cr.fill()

        # Open menu
        menu_w = round(width * 0.36)
        menu_h = round(height * 0.55)
        menu_x, menu_y = 4, height - 18 - menu_h
        cr.rectangle(menu_x, menu_y, menu_w, menu_h)
        cr.stroke()

        # Categories with arrows
        step = (menu_h - 22) / 4
        for i in range(4):
            y = menu_y + 4 + i * step
            cr.rectangle(menu_x + 5, y, 4, 4)
            cr.rectangle(menu_x + 13, y + 1, menu_w * 0.4, 2)
            cr.rectangle(menu_x + menu_w - 9, y + 1, 4, 2)
        cr.fill()

        # "All Apps" button
        cr.rectangle(menu_x + 5, menu_y + menu_h - 18, 4, 4)
        cr.rectangle(menu_x + 13, menu_y + menu_h - 17, menu_w * 0.3, 2)
        cr.fill()

        # Search box
        cr.rectangle(menu_x + 4, menu_y + menu_h - 10, menu_w - 8, 6)
        cr.stroke()
