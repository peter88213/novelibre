"""Provide a command stack for the novelibre controller.

Copyright (c) 2025-2026 Peter Triesberger
For further information see https://github.com/peter88213/novelibre
License: GNU GPLv3 (https://www.gnu.org/licenses/gpl-3.0.en.html)
"""


class CmdHistory(list):

    def __init__(self, model, controller):
        super().__init__()
        self._mdl = model
        self._ctrl = controller

    def execute(self, command, event=None):
        try:
            result = command.execute()
        except:
            result = None
            print('nothing changed')
        else:
            self.append(command)
            print('changed model')
        return result

    def undo(self, event=None):

        if self:
            self.pop().undo()
            print('change undone')
            if not self:
                # All changes undone; reset the modification flag.
                self._mdl.isModified = False
                self._ctrl.update_status()
        else:
            print('nothing undone')

