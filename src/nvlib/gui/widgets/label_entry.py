"""Provide a tkinter based entry box with a label.

Copyright (c) 2024-2026 Peter Triesberger
For further information see https://github.com/peter88213/novelibre
Published under the MIT License 
(https://opensource.org/licenses/mit-license.php)
"""
from tkinter import ttk


class LabelEntry(ttk.Frame):
    """Entry box with a label.
    
    Credit goes to user stovfl on stackoverflow
    https://stackoverflow.com/a/54591761
    """

    def __init__(self, parent, text, textvariable, command, lblWidth=10):

        def apply(event):
            command()

        super().__init__(parent)
        self.pack(fill='x')
        self._label = ttk.Label(self, text=text, anchor='w', width=lblWidth)
        self._label.pack(side='left')
        self.entry = ttk.Entry(self, textvariable=textvariable)
        self.entry.pack(side='left', fill='x', expand=True)
        self.entry.bind('<Return>', apply)
        self.entry.bind('<FocusOut>', apply)

    def config(self, **kwargs):
        self.configure(**kwargs)

    def configure(self, text=None, state=None):
        """Configure internal widgets."""
        if text is not None:
            self._label['text'] = text
        if state is not None:
            self.entry.config(state=state)
