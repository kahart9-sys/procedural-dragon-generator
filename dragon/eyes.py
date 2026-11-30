import bpy, bmesh
from .utils.mode import ensure_edit_mode, ensure_object_mode
from .utils.verts import deselect_all_verts, extrude_vert, set_use_root
from .utils.mesh import create_object
from .utils.modifiers import add_skin_modifier, add_subsurf_modifier, add_mirror_modifier, add_solidify_modifier

def create_dragon_eyes():
    ensure_object_mode()
    bpy.ops.object.select_all(action='DESELECT')

    eye_center = (0.7, 1.75, 10.7)

    eye_mesh, eye_obj = create_object('DragonEyeMesh', 'DragonEyes')

    bpy.context.view_layer.objects.active = eye_obj
    eye_obj.select_set(True)

    ensure_edit_mode()

    bpy.ops.mesh.primitive_ico_sphere_add(
        enter_editmode=False,
        align='WORLD',
        location=eye_center,
        scale=(0.175, 0.175, 0.175)
    )
    sub1_mod = add_subsurf_modifier(levels=5)
    mirr_mod = add_mirror_modifier()

    eyelid_mesh, eyelid_obj = create_object('DragonEyelidMesh', 'DragonEyelids')

    ensure_object_mode()
    bpy.ops.object.select_all(action='DESELECT')
    bpy.context.view_layer.objects.active = eyelid_obj
    eyelid_obj.select_set(True)

    solid_mod = add_solidify_modifier(thickness=0.01, offset=0)
    mirr_mod = add_mirror_modifier()

    ensure_edit_mode()
    elme = eyelid_obj.data
    elbm = bmesh.from_edit_mesh(elme)

    eyelid_indices = []

    eyelid_coords = [
    # close to eyeball
        (0.51485, 1.7416, 10.711),
        (0.59243, 1.6666, 10.803),
        (0.66112, 1.6368, 10.82),
        (0.72724, 1.6227, 10.816),
        (0.8291, 1.6491, 10.774),
        (0.86308, 1.7066, 10.699),
        (0.86559, 1.7673, 10.617),
    # further from eyeball
        (0.8255, 1.9424, 10.946),
        (0.76099, 1.9685, 11.02),
        (0.65792, 1.9233, 10.974),
    ]

    eyelid_faces = [
        [0, 1, 9],
        [1, 2, 9],
        [2, 3, 8, 9],
        [3, 4, 7, 8],
        [4, 5, 7],
        [5, 6, 7]
    ]

    
    for co in eyelid_coords:
        v = elbm.verts.new(co)
        elbm.verts.index_update()
        eyelid_indices.append(v.index)
        
    for fi in eyelid_faces:
        deselect_all_verts(elbm)
        for vi in fi:
            elbm.verts[vi].select = True
        bmesh.update_edit_mesh(elme, loop_triangles=False, destructive=False)
        bpy.ops.mesh.edge_face_add()

    deselect_all_verts(elbm)
    bmesh.update_edit_mesh(elme, loop_triangles=False, destructive=False)
    
    ensure_object_mode()
    eyelid_obj.data.update()
    bpy.context.view_layer.update()
    eyelid_obj.select_set(False)
#    bpy.context.view_layer.objects.active = None