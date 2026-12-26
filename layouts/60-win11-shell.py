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
            'zorin-tiling-shell@zorinos.com',
            'zorin-menu@zorinos.com',
            'zorin-taskbar@zorinos.com']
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
             GLib.Variant('s', 'APP_GRID')),
            ('org.gnome.shell.extensions.zorin-taskbar', 'stockgs-keep-top-panel',
             GLib.Variant('b', False)),
            ('org.gnome.shell.extensions.zorin-taskbar', 'panel-positions',
             GLib.Variant('s', '{"0":"BOTTOM"}')),
            ('org.gnome.shell.extensions.zorin-taskbar', 'panel-lengths',
             GLib.Variant('s', '{}')),
            ('org.gnome.shell.extensions.zorin-taskbar', 'panel-element-positions',
             GLib.Variant('s', '{"0":['
                          '{"element":"leftBox","visible":true,"position":"centerMonitor"},'
                          '{"element":"taskbar","visible":true,"position":"centerMonitor"},'
                          '{"element":"showAppsButton","visible":false,"position":"centerMonitor"},'
                          '{"element":"centerBox","visible":true,"position":"stackedBR"},'
                          '{"element":"rightBox","visible":true,"position":"stackedBR"},'
                          '{"element":"systemMenu","visible":true,"position":"stackedBR"},'
                          '{"element":"dateMenu","visible":true,"position":"stackedBR"}]}')),
            ('org.gnome.shell.extensions.zorin-taskbar', 'intellihide',
             GLib.Variant('b', False)),

            # Group all windows of an app under a single icon
            ('org.gnome.shell.extensions.zorin-taskbar', 'group-apps',
             GLib.Variant('b', True)),
            ('org.gnome.shell.extensions.zorin-taskbar', 'group-apps-use-launchers',
             GLib.Variant('b', False)),
            ('org.gnome.shell.extensions.zorin-taskbar', 'show-favorites',
             GLib.Variant('b', True)),
            ('org.gnome.shell.extensions.zorin-taskbar', 'show-running-apps',
             GLib.Variant('b', True)),
            ('org.gnome.shell.extensions.zorin-taskbar', 'show-window-previews',
             GLib.Variant('b', True)),
            ('org.gnome.shell.extensions.zorin-taskbar', 'click-action',
             GLib.Variant('s', 'CYCLE-MIN')),
            ('org.gnome.shell.extensions.zorin-taskbar', 'dot-style-focused',
             GLib.Variant('s', 'CILIORA')),
            ('org.gnome.shell.extensions.zorin-taskbar', 'dot-style-unfocused',
             GLib.Variant('s', 'DOTS'))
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
        cr.move_to(2, height - 16)
        cr.line_to(width - 2, height - 16)
        cr.stroke()

        # Start menu (open, centered above the taskbar)
        menu_w, menu_h = round(width * 0.42), round(height * 0.6)
        menu_x = round((width - menu_w) / 2)
        menu_y = height - 20 - menu_h
        cr.rectangle(menu_x, menu_y, menu_w, menu_h)
        cr.stroke()

        # Search box
        cr.rectangle(menu_x + 5, menu_y + 5, menu_w - 10, 6)
        cr.stroke()

        # App grid
        step_x = (menu_w - 8) / 4
        step_y = (menu_h - 18) / 3
        for row in range(3):
            for col in range(4):
                cr.rectangle(menu_x + 4 + col * step_x + (step_x - 6) / 2,
                             menu_y + 16 + row * step_y, 6, 6)
                cr.fill()

        # Start button
        start_x = width / 2 - 35
        cr.rectangle(start_x, height - 13, 10, 10)
        cr.stroke()

        # Grouped app icons (the edge on the right shows stacked windows)
        for offset in (16, 30, 44, 58):
            cr.rectangle(start_x + offset, height - 12, 8, 8)
            cr.rectangle(start_x + offset + 9, height - 11, 2, 6)
        cr.fill()

        # Indicators and clock
        cr.rectangle(width - 30, height - 10, 24, 4)
        cr.fill()
