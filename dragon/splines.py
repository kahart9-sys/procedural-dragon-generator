import bpy, bmesh

from .utils.mode import ensure_edit_mode, ensure_object_mode
from .utils.verts import deselect_all_verts, extrude_vert, set_use_root
from .utils.mesh import create_object
from .utils.modifiers import add_skin_modifier, add_subsurf_modifier, add_mirror_modifier, add_solidify_modifier

def create_dragon_splines():
    ensure_object_mode()
    bpy.ops.object.select_all(action='DESELECT')
    spline_indices = []

    spline_coords = [
        [
            (0.9, 3.65, 10.7),
            (0.9, 4.05, 10.6),
            (0.7, 3.65, 10.5)
        ],
        [
            (0.7, 3.85, 10.5),
            (0.6, 4.25, 10.4),
            (0.5, 3.85, 10.3),
        ],
        [
            (0.5, 3.95, 10.3),
            (0.5, 4.35, 10.2),
            (0.4, 3.95, 10.1),
        ],
        [
            (0.4, 4.0, 10.1),
            (0.4, 4.45, 10.0),
            (0.4, 3.95, 9.9),
        ],
        [
            (0.4, 4.0, 9.9),
            (0.4, 4.45, 9.8),
            (0.35, 3.95, 9.7),
        ],
        [
            (0.35, 4.0, 9.7),
            (0.35, 4.45, 9.6),
            (0.3, 3.95, 9.5),
        ],
        [
            (0.3, 4.0, 9.5),
            (0.3, 4.45, 9.4),
            (0.3, 3.95, 9.3),
        ],
        [
            (0.3, 4.0, 9.3),
            (0.3, 4.45, 9.2),
            (0.3, 3.95, 9.1),
        ],
        [
            (0.3, 3.95, 9.1),
            (0.3, 4.35, 9.0),
            (0.3, 3.75, 8.9),
        ],
        [
            (0.3, 3.75, 8.9),
            (0.3, 4.35, 8.8),
            (0.3, 3.75, 8.7),
        ],
        [
            (0.3, 3.75, 8.7),
            (0.3, 4.35, 8.6),
            (0.3, 3.75, 8.5),
        ],
        [
            (0.3, 3.70, 8.5),
            (0.3, 4.35, 8.4),
            (0.3, 3.70, 8.3),
        ],
        [
            (0.3, 3.65, 8.3),
            (0.3, 4.35, 8.2),
            (0.3, 3.65, 8.1),
        ],
        [
            (0.3, 3.60, 8.1),
            (0.3, 4.30, 8.0),
            (0.3, 3.60, 7.9),
        ],
        [
            (0.3, 3.60, 7.9),
            (0.3, 4.30, 7.8),
            (0.3, 3.60, 7.7),
        ],
        [
            (0.3, 3.60, 7.7),
            (0.3, 4.30, 7.6),
            (0.25, 3.60, 7.5),
        ],
        [
            (0.25, 2.7, 7.5),
            (0.25, 4.2, 7.4),
            (0.25, 2.7, 7.3),
        ],
        [
            (0.25, 2.7, 7.3),
            (0.25, 4.1, 7.2),
            (0.25, 2.7, 7.1),
        ],
        [
            (0.25, 2.7, 7.0),
            (0.25, 4.0, 6.9),
            (0.25, 2.7, 6.8),
        ],
        [
            (0.25, 2.7, 6.7),
            (0.25, 3.9, 6.6),
            (0.25, 2.7, 6.5),
        ],
        [
            (0.25, 2.7, 6.5),
            (0.25, 3.8, 6.4),
            (0.25, 2.7, 6.3),
        ],
        [
            (0.25, 2.7, 6.1),
            (0.25, 3.7, 6.0),
            (0.25, 2.7, 5.9),
        ],
        [
            (0.25, 2.7, 5.9),
            (0.26, 3.6, 5.8),
            (0.27, 2.7, 5.7),
        ],
        ###
        [
            (0.27, 2.7, 5.7),
            (0.29, 3.5, 5.6),
            (0.31, 2.7, 5.5),
        ],
        [
            (0.31, 2.7, 5.5),
            (0.33, 3.5, 5.4),
            (0.35, 2.7, 5.3),
        ],
        [
            (0.36, 2.7, 5.3),
            (0.37, 3.5, 5.2),
            (0.38, 2.7, 5.1),
        ],
        [
            (0.4, 2.7, 5.1),
            (0.42, 3.5, 5.0),
            (0.44, 2.7, 4.9),
        ],
        [
            (0.46, 2.7, 4.9),
            (0.48, 3.5, 4.8),
            (0.51, 2.7, 4.7),
        ],
        [
            (0.52, 2.7, 4.7),
            (0.54, 3.5, 4.6),
            (0.56, 2.7, 4.5),
        ],
        [
            (0.57, 2.7, 4.5),
            (0.60, 3.5, 4.4),
            (0.63, 2.7, 4.3),
        ],
        [
            (0.64, 2.7, 4.3),
            (0.67, 3.5, 4.2),
            (0.70, 2.7, 4.1),
        ],
        [
            (0.71, 2.70, 4.1),
            (0.74, 3.50, 4.0),
            (0.77, 2.70, 3.9),
        ],
        [
            (0.8, 2.70, 3.9),
            (0.84, 3.50, 3.8),
            (0.88, 2.70, 3.7),
        ],
        
        # TAIL
        [
            (0.05, 25.9, 3.1),
            (0, 26.1, 4.2),
            (-0.05, 25.9, 3.1),
        ],
        [
            (0, 25.9, 3.1),
            (0.5, 26.1, 3.8),
            (0, 25.9, 3.0),
        ],
        [
            (0, 25.9, 3.1),
            (1, 25.85, 3.6),
            (0, 25.8, 2.9),
        ]
    ]
    
    spline_mesh, spline_obj = create_object('DragonSplineMesh', 'DragonSplines')

    bpy.ops.object.select_all(action='DESELECT')
    bpy.context.view_layer.objects.active = spline_obj
    spline_obj.select_set(True)

    solid_mod = add_solidify_modifier(thickness=0.05, offset=0)
    mirr_mod = add_mirror_modifier()

    ensure_edit_mode()
    splme = spline_obj.data
    splbm = bmesh.from_edit_mesh(splme)

    for splco in spline_coords:
        spli = []
        for i in range(len(splco)):
            splv = splbm.verts.new(splco[i])
            splbm.verts.index_update()
            spli.append(splv.index)
        spline_indices.append(spli)
            
    deselect_all_verts(splbm)

    for spl in spline_indices:
        for i in spl:
            splbm.verts[i].select = True
        bpy.ops.mesh.edge_face_add()
        deselect_all_verts(splbm)

    bmesh.update_edit_mesh(splme, loop_triangles=False, destructive=False)
    spline_obj.data.update()
    bpy.context.view_layer.update()
    
    ensure_object_mode()
    spline_obj.data.update()
    bpy.context.view_layer.update()
    spline_obj.select_set(False)
    bpy.context.view_layer.objects.active = None
    