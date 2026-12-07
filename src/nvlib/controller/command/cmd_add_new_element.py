"""Provide a base command class for adding a new element to the project tree.

Copyright (c) 2026 Peter Triesberger
For further information see https://github.com/peter88213/novelibre
License: GNU GPLv3 (https://www.gnu.org/licenses/gpl-3.0.en.html)
"""
from nvlib.controller.command.cmd_add_new_elements import CmdAddNewElements


class CmdAddNewElement(CmdAddNewElements):

    def __init__(self, elementMgr, **kwargs):
        super().__init__(elementMgr)
        self._kwargs = kwargs

    def execute(self):
        elemId = self._elementMgr.add_new_element()
        self._elemIds = [elemId]
        return elemId
