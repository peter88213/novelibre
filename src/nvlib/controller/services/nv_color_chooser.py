"""Provide a class to choose a color.

Copyright (c) 2026 Peter Triesberger
For further information see https://github.com/peter88213/novelibre
License: GNU GPLv3 (https://www.gnu.org/licenses/gpl-3.0.en.html)
"""
from nvlib.controller.services.service_base import ServiceBase
from nvlib.controller.sub_controller import SubController
from nvlib.gui.pop_up.color_palette_dialog import ColorPaletteDialog


class NvColorChooser(ServiceBase, SubController):

    def __init__(self, model, view, controller):
        self._ui = view
        self._ctrl = controller
        self.color = None
        self.palette = None
        self._ctrl.register_client(self)

    def choose_color(self, title='', initialcolor=None):
        self.palette = ColorPaletteDialog(
            self,
            self._ui,
            self._ctrl,
            title,
            initialcolor,
        )
        self.palette.wait_window(self.palette)

        return self.color

    def ready_to_close(self):
        # This method is needed for Linux desktops
        # where the wait_window() method doesn't
        # block the main application's window close button.
        if self.palette is None:
            return True

        if self.palette.system_chooser_is_active:
            return False

        self.palette.destroy()
        return True

