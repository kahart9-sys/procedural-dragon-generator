import bpy, bmesh
from .utils.mode import ensure_edit_mode, ensure_object_mode
from .utils.verts import deselect_all_verts, extrude_vert, set_use_root
from .utils.mesh import create_object
from .utils.modifiers import add_skin_modifier, add_subsurf_modifier, add_mirror_modifier


def create_dragon_horns():
    ensure_object_mode()
    horns = [
        # outer
        {
            "start_coords": (1.0, 3.0, 10.1),
            "translate_coords": [
                (0.5, 1.0, 0.3),
                (0.0, 0.55, 0.3),
                (-0.2, 0.45, 0.3),
            ],
            "radii": [
                (0.25, 0.25),
                (0.15, 0.15),
                (0.07, 0.07),
                (0.00, 0.00),
            ],
        },
        # middle
        {
            "start_coords": (0.75, 2.75, 10.3),
            "translate_coords": [
                (0.5, 1.0, 0.3),
                (0.0, 0.55, 0.3),
                (-0.2, 0.45, 0.3),
            ],
            "radii": [
                (0.25, 0.25),
                (0.15, 0.15),
                (0.07, 0.07),
                (0.00, 0.00),
            ],
        },
        # inner
        {
            "start_coords": (0.5, 2.5, 10.3),
            "translate_coords": [
                (0.5, 1.0, 0.3),
                (0.0, 0.55, 0.3),
                (-0.2, 0.45, 0.3),
            ],
            "radii": [
                (0.25, 0.25),
                (0.15, 0.15),
                (0.07, 0.07),
                (0.00, 0.00),
            ],
        },
        # TOP HORNS
        # top        
        {
            "start_coords": (0.50, 2.55, 11.3),
            "translate_coords": [
                (0.5, 1.2, 0.7),
                (0.0, 1.1, 0.3),
                (-0.2, 1.1, -0.1),
            ],
            "radii": [
                (0.30, 0.30),
                (0.15, 0.15),
                (0.07, 0.07),
                (0.00, 0.00),
            ],
        },
        # middle        
        {
            "start_coords": (0.40, 2.55, 10.8),
            "translate_coords": [
                (0.5, 1.0, 0.7),
                (0.0, 0.9, 0.3),
                (-0.2, 0.9, -0.1),
            ],
            "radii": [
                (0.30, 0.30),
                (0.15, 0.15),
                (0.07, 0.07),
                (0.00, 0.00),
            ],
        },
        # bottom        
        {
            "start_coords": (0.30, 2.55, 10.4),
            "translate_coords": [
                (0.5, 1.0, 0.7),
                (0.0, 0.9, 0.3),
                (-0.2, 0.9, -0.1),
            ],
            "radii": [
                (0.30, 0.30),
                (0.15, 0.15),
                (0.07, 0.07),
                (0.00, 0.00),
            ],
        },
        # CHEEK
        # top        
        {
            "start_coords": (1.0, 2.9, 11.0),
            "translate_coords": [
                (0.3, 0.2, 0.3),
                (0.3, 0.2, 0.3),
                (0.3, 0.2, 0.3),
            ],
            "radii": [
                (0.30, 0.30),
                (0.15, 0.15),
                (0.07, 0.07),
                (0.00, 0.00),
            ],
        },
        # bottom        
        {
            "start_coords": (1.0, 2.9, 10.5),
            "translate_coords": [
                (0.3, 0.2, 0.2),
                (0.3, 0.2, 0.2),
                (0.3, 0.2, 0.2),
            ],
            "radii": [
                (0.30, 0.30),
                (0.15, 0.15),
                (0.07, 0.07),
                (0.00, 0.00),
            ],
        },
        # JAW
        # front        
        {
            "start_coords": (0.2, 2.0, 10.0),
            "translate_coords": [
                (0.3, 0.1, -0.2),
                (0.3, 0.1, -0.2),
                (0.3, 0.1, -0.2),
            ],
            "radii": [
                (0.30, 0.30),
                (0.15, 0.15),
                (0.07, 0.07),
                (0.00, 0.00),
            ],
        },
        # middle       
        {
            "start_coords": (0.3, 2.4, 10.0),
            "translate_coords": [
                (0.3, 0.1, -0.2),
                (0.3, 0.1, -0.2),
                (0.3, 0.1, -0.2),
            ],
            "radii": [
                (0.30, 0.30),
                (0.15, 0.15),
                (0.07, 0.07),
                (0.00, 0.00),
            ],
        },
        # front        
        {
            "start_coords": (0.4, 2.8, 10.0),
            "translate_coords": [
                (0.3, 0.1, -0.2),
                (0.3, 0.1, -0.2),
                (0.3, 0.1, -0.2),
            ],
            "radii": [
                (0.30, 0.30),
                (0.15, 0.15),
                (0.07, 0.07),
                (0.00, 0.00),
            ],
        },
    ]
    
    horn_mesh, horn_obj = create_object('DragonHornMesh', 'DragonHorns')

    ensure_object_mode()
    bpy.ops.object.select_all(action='DESELECT')
    bpy.context.view_layer.objects.active = horn_obj
    horn_obj.select_set(True)

    mirr_mod = add_mirror_modifier()
    skin_mod = add_skin_modifier()
    sub1_mod = add_subsurf_modifier(levels=2)
    sub2_mod = add_subsurf_modifier(levels=4)

    for h in horns:
        add_horn(horn_obj, h['start_coords'], h['translate_coords'], h['radii'])
		
	
def add_horn(obj, start_coords, translate_coords, radii):
    ensure_object_mode()
    bpy.ops.object.select_all(action='DESELECT')
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)

    ensure_edit_mode()
    horn_indices = []
    
    #create BMesh object
    me = obj.data
    bm = bmesh.from_edit_mesh(me)
    
    # Create the initial vertex
    v0 = bm.verts.new(start_coords)
    bm.verts.index_update()
    deselect_all_verts(bm)
    
    # select the initial vertex
    v0.select = True
    horn_indices.append(v0.index)
    
    # extrude vertices using translate_coords
    cv = v0
    for tc in translate_coords:
        v = extrude_vert(bm, cv, tc)
        if v:
            horn_indices.append(v.index)
            cv = v
            
        bmesh.update_edit_mesh(me, loop_triangles=False, destructive=False)
    
    # make sure only one vertex is marked for use_root
    bm = bmesh.from_edit_mesh(me)
    skin_layer = bm.verts.layers.skin.verify()
    bm.verts.ensure_lookup_table()
    for i in horn_indices:
        bm.verts[i][skin_layer].use_root = False
        
    v0[skin_layer].use_root = True
    bmesh.update_edit_mesh(me, loop_triangles=False, destructive=False)
    
    # adjust radii for each vertex in the skin layer
    ensure_object_mode()
    skin_layer = obj.data.skin_vertices[0].data
    for i, r in zip(horn_indices, radii):
        skin_layer[i].radius = r
    
    obj.data.update()
    bpy.context.view_layer.update()