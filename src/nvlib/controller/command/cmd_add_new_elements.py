"""Provide a base command class for adding new elements to the project tree.

Copyright (c) 2026 Peter Triesberger
For further information see https://github.com/peter88213/novelibre
License: GNU GPLv3 (https://www.gnu.org/licenses/gpl-3.0.en.html)
"""
from nvlib.controller.command.command import Command


class CmdAddNewElements(Command):

    def __init__(self, elementMgr, elemIds=None):
        self._elementMgr = elementMgr
        self._elemIds = elemIds

    def execute(self):
        return self._elemIds

    def undo(self):
        self._elementMgr.delete_elements(
            elements=self._elemIds,
            ask=False,
        )
