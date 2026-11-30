# scene.py

import bpy, bmesh, math
from .utils.mode import ensure_edit_mode, ensure_object_mode, ensure_pose_mode
from .utils.verts import deselect_all_verts, extrude_vert, set_use_root
from .utils.mesh import create_object
from .utils.modifiers import add_skin_modifier, add_subsurf_modifier, add_mirror_modifier, add_solidify_modifier, apply_modifiers
from .utils.materials import add_color, create_scales, create_feathers
from .utils.armature import rotate_bone
from mathutils import Vector

# separate files for different body parts
from .body import create_dragon_body
from .legs import create_dragon_legs
from .wings import create_dragon_wings
from .wings import create_wing_armature, sync_wings_to_armature
from .horns import create_dragon_horns
from .splines import create_dragon_splines
from .utils.mode import ensure_object_mode
from .eyes import create_dragon_eyes
from .claws import create_dragon_claws, add_claw
#from .nostrils import create_dragon_nostrils

def build_dragon():
    ensure_object_mode()
    create_dragon_body()
    create_dragon_legs()
    create_dragon_wings()
    create_wing_armature()
    create_dragon_horns()
    create_dragon_splines()
    create_dragon_eyes()
    create_dragon_claws()
#    create_dragon_nostrils()
    add_dragon_colors()
    add_dragon_scales()
    add_dragon_feathers()
    add_animation()
#    create_dragon_ears()


def add_dragon_colors():
    
    # ORANGE
    wf_obj = bpy.data.objects.get('DragonWingFlaps')
    eyelid_obj = bpy.data.objects.get('DragonEyelids')
    orange_mat = add_color('OrangeColor', 1.0, 0.35, 0.0, 1.0)
    wf_obj.data.materials.append(orange_mat)
    eyelid_obj.data.materials.append(orange_mat)
    
    # RED
    horn_obj = bpy.data.objects.get('DragonHorns')
    claw_obj = bpy.data.objects.get('DragonClaws')
    eye_obj = bpy.data.objects.get('DragonEyes')
    spline_obj = bpy.data.objects.get('DragonSplines')
    red_mat = add_color('RedColor', 0.75, 0.05, 0.05, 1.0)
    horn_obj.data.materials.append(red_mat)
    claw_obj.data.materials.append(red_mat)
    spline_obj.data.materials.append(red_mat)
    eye_obj.data.materials.append(red_mat)
    
    # YELLOW
    body_obj = bpy.data.objects.get('DragonBody')
    leg_obj = bpy.data.objects.get('DragonLegs')
    wb_obj = bpy.data.objects.get('DragonWingBones')
    yellow_mat = add_color('YellowColor', 1.0, 0.85, 0.25, 1.0)
    body_obj.data.materials.append(yellow_mat)
    wb_obj.data.materials.append(yellow_mat)
    leg_obj.data.materials.append(yellow_mat)

def add_dragon_scales():
    mat = create_scales(name='DragonBodyScales', scale=(2.7, 13, 13))
    body_obj = apply_modifiers('DragonBody')
    body_obj.data.materials.clear()
    body_obj.data.materials.append(mat)
    
    leg_mat = create_scales(name='DragonLegScales', scale=(2.7, 8, 8))
    leg_obj = apply_modifiers('DragonLegs')
    leg_obj.data.materials.clear()
    leg_obj.data.materials.append(leg_mat)

    wb_mat = create_scales(name='DragonWingBonesScales', scale=(3, 13, 13))
    #wb_obj = apply_modifiers('DragonWingBones')
    wb_obj = bpy.data.objects.get('DragonWingBones')
    wb_obj.data.materials.clear()
    wb_obj.data.materials.append(wb_mat)
    
def add_dragon_feathers():
    mat = create_feathers(name='DragonWingFeathers', feather=(70, 10, 10))

    wing_obj = bpy.data.objects.get('DragonWingFlaps')
    if wing_obj is None:
        print("DragonWingFlaps not found.")
        return

    wing_obj.data.materials.clear()
    wing_obj.data.materials.append(mat)
    
def add_animation():
    create_wing_animation()

def create_wing_animation():
    ensure_object_mode()

    arm = bpy.data.objects.get('WingArmature')
    if arm is None:
        print("WingArmature not found.")
        return

    bpy.ops.object.select_all(action='DESELECT')
    arm.select_set(True)
    bpy.context.view_layer.objects.active = arm
    ensure_pose_mode()

    def make_pose(frame, pose_values):
        bpy.context.scene.frame_set(frame)

        for bone_name, rotation in pose_values.items():
            rotate_bone(arm, bone_name, rotation[0], rotation[1], rotation[2])

        sync_wings_to_armature()

        for bone in arm.pose.bones:
            bone.keyframe_insert(data_path="rotation_euler", frame=frame)

    # Pose 1: original wing position
    make_pose(1, {
        'wing_root.R': (0, 0, 0),
        'wing_upper.R': (0, 0, 0),
        'finger_1_mid.R': (0, 0, 0),
        'finger_2_mid.R': (0, 0, 0),
        'finger_3_mid.R': (0, 0, 0),
        'finger_1_tip.R': (0, 0, 0),
        'finger_2_tip.R': (0, 0, 0),
        'finger_3_tip.R': (0, 0, 0),
    })
    
    # Pose 2: wings folded
    make_pose(15, {
        'wing_root.R': (19.78, 1.3628, 5.8229),
        'wing_upper.R': (0.57819, 42.858, 50.947),
        'finger_1_mid.R': (-102.5, -1.5735, 7.8605),
        'finger_2_mid.R': (-103.72, -20.491, -0.29873),
        'finger_3_mid.R': (-87.404, -33.385, -18.089),
        'finger_1_tip.R': (-0.045, 0.127, -0.245),
        'finger_2_tip.R': (-12.059, 3.2879, 14.239),
        'finger_3_tip.R': (-70.848, -8.5393, 43.862),
    })
    
    # Pose 3: wings back
    make_pose(30, {
        'wing_root.R': (19.78, 1.3628, 5.8229),
        'wing_upper.R': (0.57819, 42.858, 50.947),
        'finger_1_mid.R': (7.1931, 43.605, 33.896),
        'finger_2_mid.R': (1.6391, -5.5909, 27.171),
        'finger_3_mid.R': (177.78, -21.967, -153.75),
        'finger_1_tip.R': (-133.58, -5.0921, 160.3),
        'finger_2_tip.R': (-2.7038, 15.11, 19.384),
        'finger_3_tip.R': (111.57, -7.7086, 58.084),
    })

    # Pose 4: wings out
    make_pose(45, {
        'wing_root.R': (0, 0, 0),
        'wing_upper.R': (18.394, -37.587, -0.73956),
        'finger_1_mid.R': (0, 0, 0),
        'finger_2_mid.R': (0, 0, 0),
        'finger_3_mid.R': (0, 0, 0),
        'finger_1_tip.R': (0, 0, 0),
        'finger_2_tip.R': (0, 0, 0),
        'finger_3_tip.R': (0, 0, 0),
    })
    
    # Pose 5: return to first pose
    make_pose(60, {
        'wing_root.R': (0, 0, 0),
        'wing_upper.R': (0, 0, 0),
        'finger_1_mid.R': (0, 0, 0),
        'finger_2_mid.R': (0, 0, 0),
        'finger_3_mid.R': (0, 0, 0),
        'finger_1_tip.R': (0, 0, 0),
        'finger_2_tip.R': (0, 0, 0),
        'finger_3_tip.R': (0, 0, 0),
    })
    
    bpy.context.scene.frame_start = 1
    bpy.context.scene.frame_end = 60
    
def update_wings_on_frame(scene):
    sync_wings_to_armature()

# remove old copies so it does not stack up
for handler in bpy.app.handlers.frame_change_post:
    if handler.__name__ == "update_wings_on_frame":
        bpy.app.handlers.frame_change_post.remove(handler)

# register the function so it runs every frame
bpy.app.handlers.frame_change_post.append(update_wings_on_frame)