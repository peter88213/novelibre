"""Provide a command class for cloning a section.

Copyright (c) 2026 Peter Triesberger
For further information see https://github.com/peter88213/novelibre
License: GNU GPLv3 (https://www.gnu.org/licenses/gpl-3.0.en.html)
"""
from nvlib.controller.cmd.cmd_add_new_element import CmdAddNewElement


class CmdCloneSection(CmdAddNewElement):

    def execute(self):
        elemId = self._elementMgr.clone_section(self._kwargs['scId'])
        self._elemIds = [elemId]
        return elemId
