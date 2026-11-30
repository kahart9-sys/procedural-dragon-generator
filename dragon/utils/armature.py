# armature.py

import bpy
from math import radians

def rotate_bone(arm_obj, bone_name, x_deg=0, y_deg=0, z_deg=0):
    bone = arm_obj.pose.bones.get(bone_name)

    if bone is None:
        print(f"Bone not found: {bone_name}")
        return

    bone.rotation_mode = 'XYZ'
    bone.rotation_euler[0] = radians(x_deg)
    bone.rotation_euler[1] = radians(y_deg)
    bone.rotation_euler[2] = radians(z_deg)
