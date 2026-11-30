import bpy, bmesh
from .utils.mode import ensure_edit_mode, ensure_object_mode
from .utils.verts import deselect_all_verts, extrude_vert
from .utils.mesh import create_object
from .utils.modifiers import add_skin_modifier, add_subsurf_modifier, add_mirror_modifier

def create_dragon_body():
    ensure_object_mode()
    bpy.ops.object.select_all(action='DESELECT')
    # list of indexes
    body_vert_indices = []

    # create object
    body_mesh, body_obj = create_object('DragonBodyMesh', 'DragonBody')
    bpy.context.view_layer.objects.active = body_obj
    body_obj.select_set(True)

    # make sure in edit mode
    ensure_edit_mode()

    # create bmesh object from body_mesh
    bm = bmesh.from_edit_mesh(body_mesh)

    # create initial vertex
    v0 = bm.verts.new((0, 0, 9))
    bm.verts.index_update()
    body_vert_indices.append(v0.index)

    translate_coords = [
        (0, 1.5, 1.0),
        (0, 1.5, 1.0), # top of head
        (0, 1.0, -1.0), # neck?
        (0, -1.5, -4.5), # chest
        (0, -0.5, -3.5), # chest furthest forward
        (0, 1.5, -2.5), # chest ?wings?
        (0, 2.0, -1.5), # chest
        (0, 3.2, 0.1), # bum
        (0, 3.1, 3.5), # back up
        (0, 1.5, 1.3),
        (0, 0.7, 0.3),
        (0, 1.0, 0.0),
        (0, 1.0, -0.5),
        (0, 1.9, -2.0),
        (0, 1.0, -0.2),
        (0, 0.5, 0.0),
        (0, 0.5, 0.5),
        (0, 2.0, 1.5),
        (0, 0.7, 0.3),
        (0, 0.3, 0.0),
        (0, 0.8, -0.3),
        (0, 0.7, -1.0),
        (0, 0.6, 0.0),
        (0, 0.5, 0.7),
        (0, 0.4, 1.0),
    ]

    deselect_all_verts(bm)
    cv = v0
    for tc in translate_coords:
        v = extrude_vert(bm, cv, tc)
        if v:
            body_vert_indices.append(v.index)
            cv = v

    bmesh.update_edit_mesh(body_mesh, loop_triangles=False, destructive=False)
    body_obj.data.update()

    # do any final edit-mode cleanup BEFORE leaving edit mode
    deselect_all_verts(bm)
    bmesh.update_edit_mesh(body_mesh, loop_triangles=False, destructive=False)

    # now switch to object mode
    ensure_object_mode()

    # make sure only the body is active/selected while adding modifiers
    bpy.ops.object.select_all(action='DESELECT')
    bpy.context.view_layer.objects.active = body_obj
    body_obj.select_set(True)

    mirr_mod = add_mirror_modifier()
    skin_mod = add_skin_modifier()
    sub1_mod = add_subsurf_modifier(levels=2)
    sub2_mod = add_subsurf_modifier(levels=3)

    radii = [
        # (w,    h)
        (0.55, 0.45), # nose
        (0.75, 0.65),
        (2.00, 1.50), # top of head
        (0.50, 0.50), # neck?
        (0.85, 0.85), 
        (1.50, 1.50), # chest
        (1.50, 1.50), # chest
        (1.50, 1.50), # chest
        (1.30, 1.30), # bum
        (0.80, 0.80), # start of tail
        (0.80, 0.80),
        (0.75, 0.75),
        (0.70, 0.70),
        (0.65, 0.65),
        (0.66, 0.66),
        (0.60, 0.60),
        (0.54, 0.54),
        (0.48, 0.48),
        (0.42, 0.42),
        (0.36, 0.36),
        (0.30, 0.30),
        (0.25, 0.25),
        (0.21, 0.21),
        (0.18, 0.18),
        (0.14, 0.14),
        (0.10, 0.10),
        (0.06, 0.06),
    ]

    skin_layer = body_obj.data.skin_vertices[0].data
    for i, r in zip(body_vert_indices, radii):
        skin_layer[i].radius = r

    body_obj.data.update()
    bpy.context.view_layer.update()

    # deselect body 
    ensure_object_mode()
    body_obj.data.update()
    bpy.context.view_layer.update()
    body_obj.select_set(False)
    bpy.context.view_layer.objects.active = None
