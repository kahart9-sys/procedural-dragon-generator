# mesh.py

import bpy

def create_object(mesh_name, obj_name):
    mesh = bpy.data.meshes.new(mesh_name)
    obj = bpy.data.objects.new(obj_name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    return mesh, obj
    