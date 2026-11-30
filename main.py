# main.py

import bpy
import bmesh
import sys
import importlib
from pathlib import Path

# Locate the project directory
script_path = bpy.context.space_data.text.filepath
project_dir = str(Path(bpy.path.abspath(script_path)).resolve().parent)

if project_dir not in sys.path:
    sys.path.insert(0, project_dir)

print("Project directory:", project_dir)

import dragon

def deep_reload(pkg):
    name = pkg.__name__
    modules = list(sys.modules.items())

    for modname, mod in modules:
        if modname == name or modname.startswith(name + '.'):
            importlib.reload(mod)

deep_reload(dragon)

dragon.utils.clear_scene()
dragon.build_dragon()