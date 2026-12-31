"""Provide a mixin class for the controller's event bindings.

Copyright (c) 2026 Peter Triesberger
For further information see https://github.com/peter88213/
License: GNU GPLv3 (https://www.gnu.org/licenses/gpl-3.0.en.html)
"""
from nvlib.gui.platform.platform_settings import KEYS
from nvlib.gui.platform.platform_settings import MOUSE
from nvlib.gui.platform.platform_settings import PLATFORM


class EventBindings:

    def bind_events(self):

        #--- Root bindings.
        eventCallbacks = {
            KEYS.ADD_CHILD[0]: self.add_new_child,
            KEYS.ADD_ELEMENT[0]: self.add_new_element,
            KEYS.ADD_PARENT[0]: self.add_new_parent,
            KEYS.CHAPTER_LEVEL[0]: self._ui.tv.show_chapter_level,
            KEYS.DETACH_PROPERTIES[0]: self._ui.toggle_properties_window,
            KEYS.FOLDER[0]: self.open_project_folder,
            KEYS.LOCK_PROJECT[0]: self.lock,
            KEYS.OPEN_HELP[0]: self.open_help,
            KEYS.OPEN_PROJECT[0]: self.open_project,
            KEYS.REFRESH_TREE[0]: self.refresh_tree,
            KEYS.RELOAD_PROJECT[0]: self.reload_project,
            KEYS.RESTORE_BACKUP[0]: self.restore_backup,
            KEYS.RESTORE_STATUS[0]: self._ui.restore_status,
            KEYS.SAVE_AS[0]: self.save_as,
            KEYS.SAVE_PROJECT[0]: self.save_project,
            KEYS.TOGGLE_PROPERTIES[0]: self._ui.toggle_properties_view,
            KEYS.TOGGLE_VIEWER[0]: self._ui.toggle_contents_view,
            KEYS.UNDO[0]: self.cmdHistory.undo,
            KEYS.UNLOCK_PROJECT[0]: self.unlock,
            KEYS.QUIT_PROGRAM[0]: self.on_quit,
        }
        if PLATFORM == 'win':
            eventCallbacks.update({
                MOUSE.BACK_CLICK: self._ui.tv.go_back,
                MOUSE.FORWARD_CLICK: self._ui.tv.go_forward,
            })
        for sequence, callback in eventCallbacks.items():
            self._ui.root.bind(sequence, callback)

        #--- Tree view bindings.
        eventCallbacks = {
            '<<TreeviewClose>>': self._ui.tv.on_close_branch,
            '<<TreeviewOpen>>': self._ui.tv.on_open_branch,
            '<<TreeviewSelect>>': self._ui.tv.on_select_node,
            KEYS.BACK[0]: self._ui.tv.go_back,
            KEYS.COPY[0]: self.copy_element,
            KEYS.CUT[0]: self.cut_element,
            KEYS.DELETE[0]: self.delete_elements,
            KEYS.FORWARD[0]: self._ui.tv.go_forward,
            KEYS.NEXT[0]: self._ui.tv.load_next,
            KEYS.PASTE[0]: self.paste_element,
            KEYS.PREVIOUS[0]: self._ui.tv.load_prev,
            # KEYS.UNDO[0]: self.revert_move,
            MOUSE.MOVE_NODE: self.move_node,
            MOUSE.RIGHT_CLICK: self._ui.contextMenu.open,
        }
        for sequence, callback in eventCallbacks.items():
            self._ui.tv.tree.bind(sequence, callback)

