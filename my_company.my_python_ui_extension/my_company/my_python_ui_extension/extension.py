# SPDX-FileCopyrightText: Copyright (c) 2024 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: LicenseRef-NvidiaProprietary

import omni.ext
import omni.ui as ui
import omni.kit.ui
import omni.kit.commands
import omni.usd
from pxr import Sdf


class MyExtension(omni.ext.IExt):
    def on_startup(self, ext_id):
        self._count = 0
        self._window = None
        self._menu = None

        editor_menu = omni.kit.ui.get_editor_menu()
        if editor_menu:
            self._menu = editor_menu.add_item("Window/My Company Window", self.show_window, toggle=True, value=False)

    def on_shutdown(self):
        self._window = None
        self._menu = None

    def show_window(self, menu_path: str, visible: bool):
        if visible:
            self._window = ui.Window("My Company Window", width=300, height=300)
            with self._window.frame:
                with ui.VStack():
                    def on_click(asset_name="Cardbox", asset_path="http://amazonaws.com"):
                        omni.kit.commands.execute(
                            'CreatePayloadCommand',
                            usd_context=omni.usd.get_context(),
                            path_to=Sdf.Path(f'/World/{asset_name}'),
                            asset_path=asset_path,
                            instanceable=False
                        )

                    with ui.HStack():
                        ui.Button("Add Cardbox", clicked_fn=on_click)
                        ui.Button("Add Pallets", clicked_fn=lambda name="Pallet", path="": on_click(name, path))

            self._window.set_visibility_changed_fn(self._visibility_changed_fn)
        elif self._window:
            self._window = None
            editor_menu = omni.kit.ui.get_editor_menu()
            if editor_menu:
                editor_menu.set_value("Window/My Company Window", visible)

    def _visibility_changed_fn(self, visible):
        editor_menu = omni.kit.ui.get_editor_menu()
        if editor_menu:
            editor_menu.set_value("Window/My Company Window", visible)