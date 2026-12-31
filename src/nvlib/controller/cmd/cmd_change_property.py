"""Provide a command class for adding a new stage to the project tree.

Copyright (c) 2026 Peter Triesberger
For further information see https://github.com/peter88213/novelibre
License: GNU GPLv3 (https://www.gnu.org/licenses/gpl-3.0.en.html)
"""
from nvlib.controller.cmd.cmd import Cmd


class CmdChangeProperty(Cmd):

    def __init__(self, change_value, newVal):
        self._change_value = change_value
        self._newVal = newVal

    def execute(self,):
        self._oldVal = self._change_value(self._newVal)
        if self._oldVal == self._newVal:

            # Prevent appending the command to the history.
            raise RuntimeError

    def undo(self):
        self._change_value(self._oldVal)
