"""Provide a command class for adding a new plot point to the project tree.

Copyright (c) 2026 Peter Triesberger
For further information see https://github.com/peter88213/novelibre
License: GNU GPLv3 (https://www.gnu.org/licenses/gpl-3.0.en.html)
"""
from nvlib.controller.cmd.cmd_add_new_element import CmdAddNewElement


class CmdAddNewPlotPoint(CmdAddNewElement):

    def execute(self):
        elemId = self._elementMgr.add_new_plot_point(**self._kwargs)
        self._elemIds = [elemId]
        return elemId
