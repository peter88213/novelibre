#!/usr/bin/python3
"""A novel organizer for writers. 

Version @release
Requires Python 3.7+
Copyright (c) 2024-2026 Peter Triesberger
For further information see https://github.com/peter88213/novelibre
License: GNU GPLv3 (https://www.gnu.org/licenses/gpl-3.0.en.html)

This program is free software: you can redistribute it and/or modify \
it under the terms of the GNU General Public License as published by \
the Free Software Foundation, either version 3 of the License, or \
(at your option) any later version.

This program is distributed in the hope that it will be useful, \
but WITHOUT ANY WARRANTY; without even the implied warranty of \
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the \
GNU General Public License for more details.
"""
import os
import sys

from nvlib.configuration.configuration import Configuration
from nvlib.configuration.just_settings import JustSettings
from nvlib.controller.main_controller import MainController
from nvlib.gui.default_colors import DEFAULT_COLORS
from nvlib.nv_globals import INSTALL_DIR
from nvlib.nv_globals import launchers
from nvlib.nv_globals import colorPalettes
from nvlib.nv_globals import prefs
from nvlib.configuration.configuration_json import ConfigurationJson

SETTINGS = dict(
    arcs_width=55,
    backup_dir='',
    coloring_mode='',
    column_order='wc;vp;sy;st;nt;dt;tm;dr;tg;po;ac;pt;ar',
    date_width=70,
    duration_width=55,
    gco_height=4,
    gui_theme='',
    import_mode='0',
    icon_set='icons',
    index_card_height=13,
    last_open='',
    middle_frame_width=400,
    nt_width=20,
    palette_index=1,
    points_width=300,
    prop_win_geometry='299x716+260+260',
    ps_width=50,
    right_frame_width=350,
    root_geometry='1200x800',
    scene_width=40,
    status_width=100,
    tags_width=100,
    time_width=40,
    title_width=400,
    vp_width=100,
    wc_width=50,
)
SETTINGS.update(DEFAULT_COLORS)
OPTIONS = dict(
    ask_doc_open=True,
    color_tree=True,
    detach_prop_win=False,
    enable_backup=False,
    enable_hovertips=True,
    large_icons=False,
    localize_date=True,
    lock_on_export=False,
    show_auto_numbering=False,
    show_ch_links=False,
    show_contents=True,
    show_cr_field_1=True,
    show_cr_field_2=True,
    show_cr_field_3=True,
    show_cr_links=False,
    show_date_time=False,
    show_it_links=False,
    show_language_settings=False,
    show_lc_links=False,
    show_markup=False,
    show_narrative_time=False,
    show_pl_links=False,
    show_plot=False,
    show_plotline_notes=False,
    show_pn_links=False,
    show_pp_links=False,
    show_pr_links=False,
    show_properties=True,
    show_relationships=False,
    show_renamings=False,
    show_sc_links=False,
    show_scene=False,
    show_st_links=False,
    show_writing_progress=False,
    warn_before_reopening=True,
)


def main():
    #--- Check the Python version.
    major = sys.version_info.major
    minor = sys.version_info.minor
    if  major != 3 or minor < 7:
        raise Exception(
            'Wrong Python version installed: {}.{}. ' \
            'Must be 3.7 or newer.'.format(major, minor)
        )

    #--- Set up the directories for configuration and temporary files.
    os.makedirs(INSTALL_DIR, exist_ok=True)
    configDir = f'{INSTALL_DIR}/config'
    os.makedirs(configDir, exist_ok=True)
    tempDir = f'{INSTALL_DIR}/temp'
    os.makedirs(tempDir, exist_ok=True)

    #--- Load configuration.
    configuration = Configuration(
        settings=SETTINGS,
        options=OPTIONS,
        filePath=f'{configDir}/novx.ini',
    )
    try:
        configuration.read()
    except:
        pass
        # skipping the configuraton if faulty
    prefs.update(configuration.settings)
    prefs.update(configuration.options)

    #--- Launchers for opening linked non-standard filetypes.
    launcherConfig = JustSettings(filePath=f'{configDir}/launchers.ini')
    launcherConfig.read()
    launchers.update(launcherConfig.settings)

    #--- Color palettes.
    colorPaletteConfig = ConfigurationJson(
        settings={'custom_palette':[]},
        filePath=f'{configDir}/color_palette.json',
    )
    colorPaletteConfig.read()
    colorPalettes.update(colorPaletteConfig.settings)

    #--- Instantiate the app object.
    app = MainController('novelibre @release', tempDir)
    ui = app.get_view()

    #--- Load a project, if specified.
    try:
        sourcePath = sys.argv[1]
    except:
        sourcePath = ''
    if not sourcePath or not os.path.isfile(sourcePath):
        sourcePath = prefs['last_open']
    if sourcePath and os.path.isfile(sourcePath):
        app.open_project(filePath=sourcePath)

    #--- Run the GUI application.
    ui.start()

    #--- Save project specific configuration
    for keyword in prefs:
        if keyword in configuration.options:
            configuration.options[keyword] = prefs[keyword]
        elif keyword in configuration.settings:
            configuration.settings[keyword] = prefs[keyword]
    configuration.write()

    #--- Save launchers.
    launcherConfig.settings = launchers
    launcherConfig.write()

    #--- Save color palettes.
    colorPaletteConfig.settings = colorPalettes
    colorPaletteConfig.write()

    #--- Delete the temporary files.
    # Note: Do not remove the temp directory itself,
    # because other novelibre instances might be running and using it.
    # However, temporary files of other running instances are deleted
    # if not protected e.g. by a read-only flag.
    for file in os.scandir(tempDir):
        try:
            os.remove(file)
        except:
            pass


if __name__ == '__main__':
    print(
        'novelibre @release\n'
        'To exit the program, please use the controls'
        ' on the graphical user interface.'
    )
    main()
