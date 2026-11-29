"""Provide global variables and functions.

Copyright (c) 2024-2026 Peter Triesberger
For further information see https://github.com/peter88213/novelibre
License: GNU GPLv3 (https://www.gnu.org/licenses/gpl-3.0.en.html)
"""
from nvlib.novx_globals import HOME_DIR
from nvlib.nv_locale import _

# Dictionaries to be populated by novelibre.py
# after reading the configuration file
prefs = {}
# preferences (settings and options as specified in the main module)
launchers = {}
# launchers for opening linked non-standard filetypes.
# key: extension, value: path to application
colorPalettes = {}
# Color palette definitions.
# key: palette name, value: list of hex color values.

HOME_URL = _('https://peter88213.github.io/novelibre-en/')
NEWS_URL = 'https://github.com/peter88213/novelibre/discussions/1?sort=new'
REPO_URL = 'https://github.com/peter88213/novelibre/'

INSTALL_DIR = f'{HOME_DIR}/.novx'
USER_STYLES_DIR = f'{INSTALL_DIR}/styles'
USER_STYLES_XML = f'{USER_STYLES_DIR}/styles.xml'

NOT_ASSIGNED = ''


def to_string(text):
    """Return text, converted to a string."""
    return str(text or '')

