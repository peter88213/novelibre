"""Provide a base class for novelibre element representation.

Copyright (c) 2024-2026 Peter Triesberger
For further information see https://github.com/peter88213/novelibre
License: GNU GPLv3 (https://www.gnu.org/licenses/gpl-3.0.en.html)
"""


class BasicElement:
    """Basic data model element representation.

    Public instance variables:
        on_element_change -- Points to a callback routine for element changes
        
    The on_element_change method is called when the value of 
    any property changes.
    This method can be overridden at runtime for each individual 
    element instance.
    """

    def __init__(
        self,
        on_element_change=None,
        title=None,
        desc=None,
        links=None,
        fields=None,
        color=None,
    ):
        """Set the initial values.

        If on_element_change is None, the do_nothing method will be 
        assigned to it.
            
        General note:
        When merging files, only new elements that are not None will override 
        existing elements. This allows you to easily update a novelibre
        project from a document that contains only a subset of the data model.
        Keep this in mind when setting the initial values.
        """
        self.on_element_change = on_element_change or self.do_nothing
        self._title = title
        self._desc = desc
        self._color = color
        self._links = links or {}
        self._fields = fields or {}

    @property
    def title(self):
        return self._title

    def change_title(self, newVal):
        oldVal = self.title
        self.title = newVal
        return oldVal

    @title.setter
    def title(self, newVal):
        if newVal is not None:
            assert type(newVal) is str
        if self._title != newVal:
            self._title = newVal
            self.on_element_change()

    @property
    def desc(self):
        return self._desc

    def change_desc(self, newVal):
        oldVal = self.desc
        self.desc = newVal
        return oldVal

    @desc.setter
    def desc(self, newVal):
        if newVal is not None:
            assert type(newVal) is str
        if self._desc != newVal:
            self._desc = newVal
            self.on_element_change()

    @property
    def color(self):
        return self._color

    def change_color(self, newVal):
        oldVal = self.color
        self.color = newVal
        return oldVal

    @color.setter
    def color(self, newVal):
        if newVal is not None:
            assert type(newVal) is str
        if self._color != newVal:
            self._color = newVal
            self.on_element_change()

    @property
    def links(self):
        # dict: (Key:str -- relative path, value:str -- full path)
        try:
            return self._links.copy()
        except AttributeError:
            return None

    def change_links(self, newVal):
        oldVal = self.links
        self.links = newVal
        return oldVal

    @links.setter
    def links(self, newVal):
        if newVal is not None:
            for elem in newVal:
                val = newVal[elem]
                if val is not None:
                    assert type(val) is str
        if self._links != newVal:
            self._links = newVal
            self.on_element_change()

    @property
    def fields(self):
        return self._fields.copy()

    def change_fields(self, newVal):
        oldVal = self.fields
        self.fields = newVal
        return oldVal

    @fields.setter
    def fields(self, newVal):
        if self._fields != newVal:
            self._fields = newVal
            self.on_element_change()

    def do_nothing(self):
        """Standard callback routine for element changes."""
        pass

