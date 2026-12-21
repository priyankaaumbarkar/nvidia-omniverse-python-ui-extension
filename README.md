NVIDIA Omniverse Python UI Extension (my_company.my_python_ui_extension)

A custom, modular Python UI Extension built for NVIDIA Omniverse Kit (USD Explorer) that demonstrates programmatic 3D scene manipulation and OpenUSD asset spawning via an interactive user interface.

📌 Project Overview

Developed as part of NVIDIA's "Creating an Omniverse Extension With Python" curriculum, this project showcases how to extend Omniverse Kit applications using Python. Instead of manually dragging and dropping 3D models into a scene, this extension integrates directly into the application's menu bar and provides a custom floating/dockable UI panel to dynamically spawn industrial OpenUSD assets onto the stage.

🏗️ Architecture & Key Technical Concepts

1. Extension Lifecycle (omni.ext.IExt):
	• Implements on_startup() and on_shutdown() hooks to cleanly initialize and teardown UI state and menu bindings without memory leaks.
2. Editor Menu Integration (omni.kit.ui):
	• Dynamically registers a toggleable menu item under Window > My Company Window using omni.kit.ui.get_editor_menu(), synchronizing window visibility states via _visibility_changed_fn().
3. Declarative UI Layout (omni.ui):
	• Constructs a responsive, dockable window (ui.Window) structured with vertical (ui.VStack) and horizontal (ui.HStack) layout containers.
4. Modular Event Handling & Asset Spawning (omni.kit.commands & pxr.Sdf):
	• Refactored callback logic (on_click) to accept parameterized asset_name and asset_path arguments.
	• Executes CreatePayloadCommand against the active USD context (omni.usd.get_context()) using Sdf.Path to non-destructively reference external .usd payloads onto /World.

📂 Repository Structure

Show Code

🚀 Setup & Installation


Prerequisites

• OS: Windows 10/11 or Linux
• Tools: Git, Visual Studio Code
• Framework: NVIDIA Omniverse Kit SDK (Kit 107.3+ / kit-app-template)

Steps to Run

1. Clone the NVIDIA Kit App Template:bash
git clone https://github.com/NVIDIA-Omniverse/kit-app-template.git
cd kit-app-template
Use code with caution.
2. Create & Build a USD Explorer Application:bash
./repo.bat template new   # Select Application -> USD Explorer
./repo.bat build
Use code with caution.
3. Add This Extension:
	• Copy the my_company.my_python_ui_extension folder into source/extensions/.
	• Register the extension in your application's .kit file (source/apps/*.kit) under the [dependencies] section:toml
[dependencies]
"my_company.my_python_ui_extension" = {}
Use code with caution.
4. Launch the Application:bash
./repo.bat build
./repo.bat launch
Use code with caution.
5. Open the Custom UI:
	• Navigate to the top menu bar and click Window > My Company Window, then click Add Cardbox or Add Pallets to spawn assets into the USD Stage.

🛠️ Tech Stack

• Language: Python 3
• APIs & Libraries: omni.ext, omni.ui, omni.kit.ui, omni.kit.commands, omni.usd, pxr (OpenUSD Sdf)
• Environment: NVIDIA Omniverse Kit SDK, VS Code, Git
