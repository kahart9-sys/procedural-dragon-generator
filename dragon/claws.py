import bpy, bmesh
from .utils.mode import ensure_edit_mode, ensure_object_mode
from .utils.verts import deselect_all_verts, extrude_vert, set_use_root
from .utils.mesh import create_object
from .utils.modifiers import add_skin_modifier, add_subsurf_modifier, add_mirror_modifier


def create_dragon_claws():
    ensure_object_mode()
    claws = [
    # FRONT
        {
            "start_coords": (1.37, 0.25, 2.15),
            "translate_coords": [
                (0.0, 0.00, -0.30),
                (0.0, 0.10, -0.18),
            ],
            "radii": [
                (0.085, 0.085),
                (0.02, 0.02),
                (0.0, 0.0)
            ]
        },
        {
            "start_coords": (1.20, 0.20, 2.15),
            "translate_coords": [
                (0.0, 0.00, -0.30),
                (0.0, 0.10, -0.18),
            ],
            "radii": [
                (0.085, 0.085),
                (0.02, 0.02),
                (0.0, 0.0)
            ]
        },
        {
            "start_coords": (1.02, 0.25, 2.15),
            "translate_coords": [
                (0.0, 0.00, -0.30),
                (0.0, 0.10, -0.18),
            ],
            "radii": [
                (0.085, 0.085),
                (0.02, 0.02),
                (0.0, 0.0)
            ]
        },

        # BACK
        {
            "start_coords": (1.38, 4.75, -5.95),
            "translate_coords": [
                (0.0, -0.55, 0.28),
                (0.0, -0.40, -0.26),
            ],
            "radii": [
                (0.105, 0.105),
                (0.05, 0.05),
                (0.0, 0.0)
            ]
        },
        {
            "start_coords": (1.05, 4.75, -5.95),
            "translate_coords": [
                (0.0, -0.57, 0.32),
                (0.0, -0.40, -0.26),
            ],
            "radii": [
                (0.105, 0.105),
                (0.05, 0.05),
                (0.0, 0.0)
            ]
        },
        {
            "start_coords": (0.85, 4.75, -5.95),
            "translate_coords": [
                (0.0, -0.55, 0.28),
                (0.0, -0.40, -0.26),
            ],
            "radii": [
                (0.105, 0.105),
                (0.05, 0.05),
                (0.0, 0.0)
            ]
        },
    ]
    
    claw_mesh, claw_obj = create_object('DragonClawMesh', 'DragonClaws')

    ensure_object_mode()
    bpy.ops.object.select_all(action='DESELECT')
    bpy.context.view_layer.objects.active = claw_obj
    claw_obj.select_set(True)

    mirr_mod = add_mirror_modifier()
    skin_mod = add_skin_modifier()
    sub1_mod = add_subsurf_modifier(levels=2)
    sub2_mod = add_subsurf_modifier(levels=4)

    for c in claws:
        add_claw(claw_obj, c['start_coords'], c['translate_coords'], c['radii'])
		
	
def add_claw(obj, start_coords, translate_coords, radii):
    ensure_object_mode()
    bpy.ops.object.select_all(action='DESELECT')
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)

    ensure_edit_mode()
    claw_indices = []
    
    #create BMesh object
    me = obj.data
    bm = bmesh.from_edit_mesh(me)
    
    # Create the initial vertex
    v0 = bm.verts.new(start_coords)
    bm.verts.index_update()
    deselect_all_verts(bm)
    
    # select the initial vertex
    v0.select = True
    claw_indices.append(v0.index)
    
    # extrude vertices using translate_coords
    cv = v0
    for tc in translate_coords:
        v = extrude_vert(bm, cv, tc)
        if v:
            claw_indices.append(v.index)
            cv = v
            
        bmesh.update_edit_mesh(me, loop_triangles=False, destructive=False)
    
    # make sure only one vertex is marked for use_root
    bm = bmesh.from_edit_mesh(me)
    skin_layer = bm.verts.layers.skin.verify()
    bm.verts.ensure_lookup_table()
    for i in claw_indices:
        bm.verts[i][skin_layer].use_root = False
        
    v0[skin_layer].use_root = True
    bmesh.update_edit_mesh(me, loop_triangles=False, destructive=False)
    
    # adjust radii for each vertex in the skin layer
    ensure_object_mode()
    skin_layer = obj.data.skin_vertices[0].data
    for i, r in zip(claw_indices, radii):
        skin_layer[i].radius = r
    
    obj.data.update()
    bpy.context.view_layer.update()