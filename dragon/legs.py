import bpy, bmesh
from .utils.mode import ensure_edit_mode, ensure_object_mode
from .utils.verts import deselect_all_verts, extrude_vert
from .utils.mesh import create_object
from .utils.modifiers import add_skin_modifier, add_subsurf_modifier, add_mirror_modifier

def create_dragon_legs():
    legs = [
        # FRONT ARMS - t-rex??
        {
            "start_coords": (1.00, 2.7, 3.2),  # move up toward chest
            "translate_coords": [
                (0.15, -1.5, -0.9),   # upper arm
                (0.05, -0.7, 0.25),  # forearm
                (0.0, -0.1, -0.15),  # wrist
                (0.0, -0.2, -0.4),
            ],
            "radii": [
                (0.25, 0.75),  # shoulder
                (0.20, 0.20),
                (0.15, 0.15),
                (0.15, 0.15),
                (0.35, 0.10),
            ],
        },

        # HIND LEGS
        {
            "start_coords": (0.6, 8.8, -1.5),  # farther back on body
            "translate_coords": [
                (0.4, -4.0, -2.0),  # femur
                (0.1, -0.3, -0.8),  # patella
                (0.0, 2.0, -1.0),   # tibia/fibula
                (0.0, -2.0, -0.7),  # foot
            ],
            "radii": [
                # (t,  w)
                (0.75, 1.30),  # hip
                (0.70, 0.80),
                (0.45, 0.65),
                (0.30, 0.30),
                (0.50, 0.20),
            ],
        }
    ]

    leg_mesh, leg_obj = create_object('DragonLegsMesh', 'DragonLegs')

    ensure_object_mode()
    bpy.ops.object.select_all(action='DESELECT')
    bpy.context.view_layer.objects.active = leg_obj
    leg_obj.select_set(True)

    mirr_mod = add_mirror_modifier()
    skin_mod = add_skin_modifier()
    sub1_mod = add_subsurf_modifier(levels=2)
    sub2_mod = add_subsurf_modifier(levels=4)

    for l in legs:
        add_leg(leg_obj, l['start_coords'], l['translate_coords'], l['radii'])
		
	
def add_leg(obj, start_coords, translate_coords, radii):
    ensure_object_mode()
    bpy.ops.object.select_all(action='DESELECT')
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)

    ensure_edit_mode()
    leg_indices = []
    
    #create BMesh object
    me = obj.data
    bm = bmesh.from_edit_mesh(me)
    
    # Create the initial vertex
    v0 = bm.verts.new(start_coords)
    bm.verts.index_update()
    deselect_all_verts(bm)
    
    # select the initial vertex
    v0.select = True
    leg_indices.append(v0.index)
    
    # extrude vertices using translate_coords
    cv = v0
    for tc in translate_coords:
        v = extrude_vert(bm, cv, tc)
        if v:
            leg_indices.append(v.index)
            cv = v
            
        bmesh.update_edit_mesh(me, loop_triangles=False, destructive=False)
    
    # make sure only one vertex is marked for use_root
    bm = bmesh.from_edit_mesh(me)
    skin_layer = bm.verts.layers.skin.verify()
    bm.verts.ensure_lookup_table()
    for i in leg_indices:
        bm.verts[i][skin_layer].use_root = False
        
    v0[skin_layer].use_root = True
    bmesh.update_edit_mesh(me, loop_triangles=False, destructive=False)
    
    # adjust radii for each vertex in the skin layer
    ensure_object_mode()
    skin_layer = obj.data.skin_vertices[0].data
    for i, r in zip(leg_indices, radii):
        skin_layer[i].radius = r
    
    obj.data.update()
    bpy.context.view_layer.update()
    
    

