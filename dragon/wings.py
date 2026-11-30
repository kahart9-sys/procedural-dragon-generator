import bpy, bmesh
from .utils.mode import ensure_edit_mode, ensure_object_mode
from .utils.verts import deselect_all_verts, extrude_vert, set_use_root
from .utils.mesh import create_object
from .utils.modifiers import add_skin_modifier, add_subsurf_modifier, add_mirror_modifier, add_solidify_modifier
from mathutils import Vector


wf_indices = []

def create_dragon_wings():
    
    global wf_indices
    
    wb_indices = []

    # create the object and mesh for the wing bones
    wb_mesh, wb_obj = create_object('DragonWingBoneMesh', 'DragonWingBones')

    ensure_object_mode()
    bpy.ops.object.select_all(action='DESELECT')
    bpy.context.view_layer.objects.active = wb_obj
    wb_obj.select_set(True)

    mirr_mod = add_mirror_modifier()
    skin_mod = add_skin_modifier()
    sub1_mod = add_subsurf_modifier(levels=2)
    sub2_mod = add_subsurf_modifier(levels=3)

    ensure_edit_mode()

    # create initial vertex for wing bones
    wbme = wb_obj.data
    wbbm = bmesh.from_edit_mesh(wbme)
    v0 = wbbm.verts.new((0.9, 2.7, 3.2))
    wbbm.verts.index_update()
    deselect_all_verts(wbbm)

    v0.select = True
    wb_indices.append([[v0.index]])
    cv = v0

    wb_translate_coords = [
        [
            [
                (1, 4, 5)
            ]
        ],
        [
            [
                (7, 2, 5)
            ]
        ],
        [
            [
                (10, -0.5, -4),
                (2, -0.5, -6)
            ],
            [
                (12, -1, -2),
                (4, -1, -7)
            ],
            [
                (15, -2, 0),
                (15, -3, -8)
            ]
        ]
    ]

    for wbc in wb_translate_coords:
        branch_indices = []
        v = extrude_vert(wbbm, cv, wbc[0][0])
        if v:
            b_indices = [v.index]
            if len(wbc[0]) > 1:
                for i in range(1, len(wbc[0])):
                    bv = extrude_vert(wbbm, v, wbc[0][i])
                    if bv:
                        b_indices.append(bv.index)
            # this line below            
            branch_indices.append(b_indices)
            if len(wbc) > 1:
                for i in range(1, len(wbc)):
                    bv = extrude_vert(wbbm, cv, wbc[i][0])
                    if bv:
                        b_indices = [bv.index]
                        if len(wbc[i]) > 1:
                            for j in range(1, len(wbc[i])):
                                dv = extrude_vert(wbbm, bv, wbc[i][j])
                                if dv:
                                    b_indices.append(dv.index)
                                    
                        branch_indices.append(b_indices)

            cv = v
            wb_indices.append(branch_indices)
            bmesh.update_edit_mesh(wbme, loop_triangles=False, destructive=False)
    
    wb_radii = [
        [
            [
                (0.22, 0.22),
                (0.12, 0.12)
            ]
        ],
        [
            [
                (0.20, 0.20),
                (0.10, 0.10)
            ]
        ],
        [
            [
                (0.2, 0.2),
                (0.10, 0.10)
            ]
        ],
        [
            [
                (0.14, 0.14),
                (0.08, 0.08)
            ],
            [
                (0.14, 0.14),
                (0.08, 0.08)
            ],
            [
                (0.14, 0.14),
                (0.08, 0.08)
            ]
        ]
    ]
    
    set_use_root(v0.index, wbbm)
    bmesh.update_edit_mesh(wbme, loop_triangles=False, destructive=False)

    # apply radii to the wing-bone skin vertices
    bmesh.update_edit_mesh(wbme, loop_triangles=False, destructive=False)
    
    bpy.ops.object.mode_set(mode='OBJECT')

    skin_data = wb_obj.data.skin_vertices[''].data

    for i in range(len(wb_indices)):
        for j in range(len(wb_indices[i])):
            for k in range(len(wb_indices[i][j])):
                idx = wb_indices[i][j][k]
                radius = wb_radii[i][j][k]
                skin_data[idx].radius = radius

    bpy.ops.object.mode_set(mode='EDIT')
    wbme = wb_obj.data
    wbbm = bmesh.from_edit_mesh(wbme)
    wbbm.verts.ensure_lookup_table()

    # wing mesh
    wbme = wb_obj.data
    wbbm = bmesh.from_edit_mesh(wbme)
    wbbm.verts.ensure_lookup_table()

    # key wing-bone points
    root = wbbm.verts[0].co.copy()
    shoulder = wbbm.verts[1].co.copy()
    elbow = wbbm.verts[2].co.copy()
    
    # new back connection point (extends into the body)
    back = root + (shoulder - root) * 0.3
    back.z += 0.5   # lift slightly so it doesn't clip

    finger1_mid = wbbm.verts[3].co.copy()
    finger1_tip = wbbm.verts[4].co.copy()

    finger2_mid = wbbm.verts[5].co.copy()
    finger2_tip = wbbm.verts[6].co.copy()

    finger3_mid = wbbm.verts[7].co.copy()
    finger3_tip = wbbm.verts[8].co.copy()

    # create the flap object
    wf_mesh, wf_obj = create_object('DragonWingFlapMesh', 'DragonWingFlaps')

    ensure_object_mode()
    bpy.ops.object.select_all(action='DESELECT')
    bpy.context.view_layer.objects.active = wf_obj
    wf_obj.select_set(True)

    mirr_mod = add_mirror_modifier()
    mirr_mod.use_axis[0] = True
    mirr_mod.use_axis[1] = False
    mirr_mod.use_axis[2] = False

    solid_mod = add_solidify_modifier(thickness=0.03, offset=0)

    ensure_edit_mode()
    wfme = wf_obj.data
    wfbm = bmesh.from_edit_mesh(wfme)

    def get_or_create_vert(bm, coord):
        bm.verts.ensure_lookup_table()
        for v in bm.verts:
            if (v.co - coord).length < 0.0001:
                return v
        v = bm.verts.new(coord)
        bm.verts.index_update()
        return v

    def make_face(bm, coords):
        verts = [get_or_create_vert(bm, c) for c in coords]
        try:
            bm.faces.new(verts)
        except ValueError:
            pass

    # flap control points
    # keep the wing bones from code, but define the membrane shape explicitly

    flap_root = root.copy()
    flap_shoulder = shoulder.copy()
    flap_elbow = elbow.copy()

    # this is the extra wide connection area near the back/body
    # replace these numbers with the exact coordinates from your manual edit
    flap_back_top = wfbm.verts.new((0.41, 5.24, -0.82)).co.copy()
    flap_back_bottom = wfbm.verts.new((0.95, 4.55, -1.80)).co.copy()

    # inner connection near body
    make_face(wfbm, [flap_root, flap_back_top, flap_shoulder])
    make_face(wfbm, [flap_root, flap_back_bottom, flap_elbow])
    make_face(wfbm, [flap_back_top, flap_shoulder, flap_elbow])
    make_face(wfbm, [flap_back_bottom, flap_back_top, flap_elbow, finger1_mid ])

    # main wing membranes
    make_face(wfbm, [flap_shoulder, flap_elbow, finger1_mid])
    make_face(wfbm, [flap_elbow, finger1_mid, finger2_mid])
    make_face(wfbm, [flap_elbow, finger2_mid, finger3_mid])

    # outer membrane triangles
    make_face(wfbm, [finger1_mid, finger1_tip, finger2_mid])
    make_face(wfbm, [finger2_mid, finger2_tip, finger3_mid])
    make_face(wfbm, [finger3_mid, finger2_tip, finger3_tip])
    
    # fixing weirdness?
    make_face(wfbm, [flap_shoulder, flap_elbow, finger1_mid, finger1_tip])
    make_face(wfbm, [finger1_tip, finger2_mid, finger2_tip]) 

    bmesh.update_edit_mesh(wfme, loop_triangles=False, destructive=False)
    wf_obj.data.update()
    bpy.context.view_layer.update()
   
def create_wing_armature():
    ensure_object_mode()

    wb_obj = bpy.data.objects.get('DragonWingBones')
    wf_obj = bpy.data.objects.get('DragonWingFlaps')

    if wb_obj is None or wf_obj is None:
        print("Wing objects not found.")
        return

    # Get wing bone mesh vertex locations
    wbme = wb_obj.data
    verts = [wb_obj.matrix_world @ v.co for v in wbme.vertices]

    # wing bone points
    root = verts[0]
    shoulder = verts[1]
    elbow = verts[2]
    finger1_mid = verts[3]
    finger1_tip = verts[4]
    finger2_mid = verts[5]
    finger2_tip = verts[6]
    finger3_mid = verts[7]
    finger3_tip = verts[8]

    # Create armature at wing root
    bpy.ops.object.armature_add(location=root)
    arm_obj = bpy.context.object
    arm_obj.name = "WingArmature"
    arm_obj.data.name = "WingArmatureData"
    
    # make armature less visually bulky
    arm_obj.data.display_type = 'WIRE'
    arm_obj.show_in_front = True
    arm_obj.hide_render = True

    bpy.context.view_layer.objects.active = arm_obj
    bpy.ops.object.mode_set(mode='EDIT')

    edit_bones = arm_obj.data.edit_bones

    # Remove default bone
    if "Bone" in edit_bones:
        edit_bones.remove(edit_bones["Bone"])

    def add_bone(name, head, tail, parent=None):
        bone = edit_bones.new(name)
        bone.head = arm_obj.matrix_world.inverted() @ head
        bone.tail = arm_obj.matrix_world.inverted() @ tail
        if parent:
            bone.parent = parent
            bone.use_connect = True
        return bone

    # Main wing chain
    b1 = add_bone("wing_root.R", root, shoulder)
    b2 = add_bone("wing_upper.R", shoulder, elbow, b1)

    # Wing fingers
    f1a = add_bone("finger_1_mid.R", elbow, finger1_mid, b2)
    f1b = add_bone("finger_1_tip.R", finger1_mid, finger1_tip, f1a)

    f2a = add_bone("finger_2_mid.R", elbow, finger2_mid, b2)
    f2b = add_bone("finger_2_tip.R", finger2_mid, finger2_tip, f2a)

    f3a = add_bone("finger_3_mid.R", elbow, finger3_mid, b2)
    f3b = add_bone("finger_3_tip.R", finger3_mid, finger3_tip, f3a)
  
    bpy.ops.object.mode_set(mode='OBJECT')

    # Parent wing objects to armature without automatic weights
    bpy.ops.object.select_all(action='DESELECT')
    wb_obj.select_set(True)
    wf_obj.select_set(True)
    arm_obj.select_set(True)
    bpy.context.view_layer.objects.active = arm_obj

    bpy.ops.object.parent_set(type='OBJECT')

    bpy.context.view_layer.update()
    
def sync_wings_to_armature():
    ensure_object_mode()

    arm = bpy.data.objects.get("WingArmature")
    wb_obj = bpy.data.objects.get("DragonWingBones")
    wf_obj = bpy.data.objects.get("DragonWingFlaps")

    if arm is None or wb_obj is None or wf_obj is None:
        print("Missing armature or wing objects.")
        return

    def bone_tail_world(name):
        bone = arm.pose.bones.get(name)
        if bone is None:
            print("Missing bone:", name)
            return None
        return arm.matrix_world @ bone.tail

    # Get posed armature points
    posed_points = {
        0: arm.matrix_world @ arm.pose.bones["wing_root.R"].head,
        1: bone_tail_world("wing_root.R"),
        2: bone_tail_world("wing_upper.R"),
        3: bone_tail_world("finger_1_mid.R"),
        4: bone_tail_world("finger_1_tip.R"),
        5: bone_tail_world("finger_2_mid.R"),
        6: bone_tail_world("finger_2_tip.R"),
        7: bone_tail_world("finger_3_mid.R"),
        8: bone_tail_world("finger_3_tip.R"),
    }

    # Move the visible wing-bone control vertices
    inv_wb = wb_obj.matrix_world.inverted()
    for index, world_pos in posed_points.items():
        if world_pos is not None and index < len(wb_obj.data.vertices):
            wb_obj.data.vertices[index].co = inv_wb @ world_pos

    wb_obj.data.update()

        # Rebuild wing flaps from the posed wing-bone points
    wf_mesh = wf_obj.data
    wf_mesh.clear_geometry()

    inv_wf = wf_obj.matrix_world.inverted()

    p = {i: inv_wf @ posed_points[i] for i in posed_points}

    root = p[0]
    shoulder = p[1]
    elbow = p[2]
    finger1_mid = p[3]
    finger1_tip = p[4]
    finger2_mid = p[5]
    finger2_tip = p[6]
    finger3_mid = p[7]
    finger3_tip = p[8]

    flap_back_top = Vector((0.41, 5.24, -0.82))
    flap_back_bottom = Vector((0.95, 4.55, -1.80))

    verts = [
        root, shoulder, elbow,
        finger1_mid, finger1_tip,
        finger2_mid, finger2_tip,
        finger3_mid, finger3_tip,
        flap_back_top, flap_back_bottom
    ]

    faces = [
        [0, 9, 1],
        [0, 10, 2],
        [9, 1, 2],
        [10, 9, 2, 3],
        [1, 2, 3],
        [2, 3, 5],
        [2, 5, 7],
        [3, 4, 5],
        [5, 6, 7],
        [7, 6, 8],
        [1, 2, 3, 4],
        [4, 5, 6],
    ]

    wf_mesh.from_pydata(verts, [], faces)
    wf_mesh.update()

    bpy.context.view_layer.update()