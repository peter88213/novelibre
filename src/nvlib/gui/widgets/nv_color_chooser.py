"""Provide a class to choose a color.

Copyright (c) 2026 Peter Triesberger
For further information see https://github.com/peter88213/novelibre
License: GNU GPLv3 (https://www.gnu.org/licenses/gpl-3.0.en.html)
"""
from nvlib.gui.pop_up.color_palette_dialog import ColorPaletteDialog
from nvlib.gui.set_icon_tk import set_icon


class NvColorChooser:

    def __init__(self, ui, controller):
        self._ui = ui
        self._ctrl = controller
        self.color = None

    def choose_color(self, title='', initialcolor=None):
        palette = ColorPaletteDialog(
            self,
            self._ui,
            self._ctrl,
            title,
            initialcolor,
        )
        set_icon(palette, icon='colors', default=False)
        palette.wait_window(palette)

        return self.color
