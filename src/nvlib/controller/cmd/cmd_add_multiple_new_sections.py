"""Provide a command class for adding multiple new sections to the project tree.

Copyright (c) 2026 Peter Triesberger
For further information see https://github.com/peter88213/novelibre
License: GNU GPLv3 (https://www.gnu.org/licenses/gpl-3.0.en.html)
"""
from nvlib.controller.cmd.cmd_add_new_elements import CmdAddNewElements


class CmdAddMultipleNewSections(CmdAddNewElements):

    def execute(self):
        self._elemIds = self._elementMgr.add_multiple_new_sections()
        return self._elemIds

