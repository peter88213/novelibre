"""Provide a dialog to choose a color.

Copyright (c) 2026 Peter Triesberger
For further information see https://github.com/peter88213/novelibre
License: GNU GPLv3 (https://www.gnu.org/licenses/gpl-3.0.en.html)
"""
from tkinter import colorchooser
from tkinter import ttk

from nvlib.gui.color_palettes import PALETTES
from nvlib.gui.platform.platform_settings import KEYS
from nvlib.gui.widgets.modal_dialog import ModalDialog
from nvlib.gui.widgets.my_string_var import MyStringVar
from nvlib.model.hex_color import HexColor
from nvlib.nv_globals import colorPalettes
from nvlib.nv_globals import prefs
from nvlib.nv_locale import _
import tkinter as tk


class ColorPaletteDialog(ModalDialog):
    _HELP_PAGE = 'color_palette.html'

    COLORS_PER_ROW = 12
    COLOR_FIELD_WIDTH = 2

    def __init__(self, chooser, ui, controller, title, initialcolor, **kw):

        def cancel():
            self.destroy()

        def change_predefined_palette(event=None):
            paletteName = predefinedPaletteVar.get()
            paletteIndex = paletteNames.index(paletteName)
            prefs['palette_index'] = paletteIndex
            draw_color_palette(
                predefinedPaletteArea,
                PALETTES[paletteName]
            )

        def choose_color():
            self._system_chooser_is_active = True
            color = colorchooser.askcolor(
                parent=mainWindow,
                title=title,
                color=self._selectedColor,
            )[1]
            self._system_chooser_is_active = False
            if color is not None:
                set_color_selection(color)

        def config_modify_custom_palette_button():
            modifyCustomPaletteButton['text'] = (
                _('Remove selected color')
                if self._selectedColor in colorPalettes['custom_palette']
                else _('Add selected color')
            )

        def draw_color_palette(paletteArea, palette):

            # Clear the palette area.
            for child in paletteArea.winfo_children():
                child.destroy()
            paletteView = ttk.Frame(paletteArea)
            paletteView.pack(fill='both', expand=True)

            # Populate the palette area with the color fields.
            for i, color in enumerate(palette):
                tk.Button(
                    paletteView,
                    relief='flat',
                    overrelief='raised',
                    bg=color,
                    width=self.COLOR_FIELD_WIDTH,
                    command=lambda c=color: set_color_selection(c),
                ).grid(
                    row=i // self.COLORS_PER_ROW,
                    column=i % self.COLORS_PER_ROW,
                    padx=5,
                    pady=5,
                )

        def get_color_entry(event=None):
            color = colorEntryVar.get()
            if HexColor.is_hex_color(color):
                set_color_selection(color)
            else:
                colorEntryVar.set(self._selectedColor)

        def open_help_page(event=None):
            controller.open_help(
                page=self._HELP_PAGE,
            )

        def modify_custom_palette(event=None):
            if self._selectedColor in colorPalettes['custom_palette']:
                colorPalettes['custom_palette'].remove(self._selectedColor)
            else:

                colorPalettes['custom_palette'].append(self._selectedColor)
            draw_color_palette(
                customPaletteArea,
                colorPalettes['custom_palette'],
            )
            config_modify_custom_palette_button()

        def return_selected_color():
            chooser.color = self._selectedColor
            self.destroy()

        def set_color_selection(color):

            def contrast_color(c):
                contrastCol = '#ffffff' if HexColor.is_dark(c) else '#000000'
                return contrastCol

            self._selectedColor = color
            selectedColorBgPreview['bg'] = color
            selectedColorBgPreview['fg'] = contrast_color(color)
            selectedColorFgPreview['fg'] = color
            colorEntryVar.set(color)
            config_modify_custom_palette_button()

        super().__init__(ui, **kw)

        self.title(title)
        self.protocol("WM_DELETE_WINDOW", self.on_close)

        self._system_chooser_is_active = False
        # semaphore (necessary for Linux)

        chooser.color = None
        self._selectedColor = initialcolor

        mainPrefs = controller.get_preferences()
        initialcolor = initialcolor or mainPrefs['color_text_fg']

        mainWindow = ttk.Frame(self)
        mainWindow.pack(fill='both', expand=True)
        #--- Predefined palette area.
        paletteNames = list(PALETTES)
        predefinedPaletteVar = tk.StringVar()
        ttk.OptionMenu(
            mainWindow,
            predefinedPaletteVar,
            paletteNames[int(prefs['palette_index'])],
            *paletteNames,
            command=change_predefined_palette,
        ).pack(anchor='w')

        predefinedPaletteArea = ttk.Frame(mainWindow)
        predefinedPaletteArea.pack(
            padx=5,
            pady=5,
            fill='both',
            expand=True,
        )

        ttk.Separator(
            mainWindow,
            orient='horizontal',
        ).pack(fill='x')

        #--- Custom palette area.

        # Header.
        customPaletteHeader = ttk.Frame(mainWindow)
        customPaletteHeader.pack(
            fill='both',
            expand=False,
        )
        ttk.Label(
            customPaletteHeader,
            text=_('Custom palette'),
        ).pack(
            side='left',
            padx=5,
            pady=5,
        )

        # Button to add/remove the current color.
        modifyCustomPaletteButton = ttk.Button(
            customPaletteHeader,
            command=modify_custom_palette,
        )
        modifyCustomPaletteButton.pack(
            side='right',
            padx=5,
            pady=5,
            fill='x',
            expand=True,
        )
        customPaletteArea = ttk.Frame(mainWindow)
        customPaletteArea.pack(
            padx=5,
            pady=5,
            fill='both',
            expand=True,
        )

        ttk.Separator(
            mainWindow,
            orient='horizontal',
        ).pack(fill='x')

        #--- User-defined color setting.
        colorEntryWindow = ttk.Frame(mainWindow)
        colorEntryWindow.pack(
            fill='x',
            expand=False,
        )

        # Hex color entry
        colorEntryVar = MyStringVar(value=initialcolor)
        colorEntry = ttk.Entry(
            colorEntryWindow,
            textvariable=colorEntryVar,
        )
        colorEntry.bind('<Return>', get_color_entry)
        colorEntry.pack(
            padx=5,
            pady=5,
            side='left',
        )

        # System color chooser.
        ttk.Button(
            colorEntryWindow,
            text=_('Color chooser'),
            command=choose_color,
        ).pack(
            padx=5,
            pady=5,
            side='right',
            fill='x',
            expand=True,
        )

        ttk.Separator(
            mainWindow,
            orient='horizontal',
        ).pack(fill='x')

        #--- Current color selection preview.
        previewWindow = ttk.Frame(mainWindow)
        previewWindow.pack(
            padx=5,
            pady=5,
            fill='both',
            expand=False,
        )

        selectedColorBgPreview = tk.Label(
            previewWindow,
            text=_('Background'),
        )
        selectedColorBgPreview.pack(side='right', fill='x', expand=True)

        selectedColorFgPreview = tk.Label(
            previewWindow,
            text=_('Foreground'),
            bg=mainPrefs['color_text_bg'],
        )
        selectedColorFgPreview.pack(side='left', fill='x', expand=True)

        ttk.Separator(
            mainWindow,
            orient='horizontal',
        ).pack(fill='x')

        #--- Footer bar with buttons.
        footer = tk.Frame(self)
        footer.pack(
            fill='both',
            expand=False,
        )

        # "Cancel" button.
        ttk.Button(
            footer,
            text=_('Cancel'),
            command=cancel,
        ).pack(padx=5, pady=5, side='right')

        # "Help" button.
        ttk.Button(
            footer,
            text=_('Help'),
            command=open_help_page,
        ).pack(padx=5, pady=5, side='right')

        # "Apply" button.
        self._applyButton = ttk.Button(
            footer,
            text=_('Apply'),
            command=return_selected_color,
        )
        self._applyButton.pack(padx=5, pady=5, side='right')

        #--- Set key bindings.
        self.bind(KEYS.OPEN_HELP[0], open_help_page)
        self.bind(KEYS.QUIT_PROGRAM[0], self.on_close)

        #--- Set data.
        draw_color_palette(
            predefinedPaletteArea,
            PALETTES[paletteNames[int(prefs['palette_index'])]]
        )
        draw_color_palette(
            customPaletteArea,
            colorPalettes['custom_palette'],
        )
        set_color_selection(initialcolor)
        config_modify_custom_palette_button()

    def on_close(self, event=None):
        self._applyButton.config(state='disabled')
        if self._system_chooser_is_active:
            return 'break'

        self.destroy()
