"""Provide a command class for adding new chapters.

Copyright (c) 2026 Peter Triesberger
For further information see https://github.com/peter88213/novelibre
License: GNU GPLv3 (https://www.gnu.org/licenses/gpl-3.0.en.html)
"""
from nvlib.controller.command.command import Command


class CmdAddNewElements(Command):

    def __init__(self, elementMgr, elemIds):
        self._elementMgr = elementMgr
        self._elemIds = elemIds

    def execute(self):
        pass

    def undo(self):
        self._elementMgr.delete_elements(
            elements=self._elemIds,
            ask=False,
        )
