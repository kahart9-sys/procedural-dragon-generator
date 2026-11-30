# verts.py

import bpy

def deselect_all_verts(bm):
    if not bm or not hasattr(bm, 'verts'):
        raise ValueError('Expected a valid BMesh object')
    bm.verts.ensure_lookup_table()
    for v in bm.verts:
        v.select = False
    bm.select_history.clear()

def extrude_vert(mesh, vert, translate_coords):
    deselect_all_verts(mesh)
    vert.select = True
    bpy.ops.mesh.extrude_region_move(
        TRANSFORM_OT_translate={"value":translate_coords}
    )
    mesh.verts.index_update()
    mesh.verts.ensure_lookup_table()
    new_vert = next((v for v in mesh.verts if v.select), None)
    return new_vert
    
def set_use_root(i, m):
    if not m or not hasattr(m, 'verts'):
        raise ValueError('Expected a valid BMesh object')
        
    skin_layer = m.verts.layers.skin.verify()
    for vt in m.verts:
        vt[skin_layer].use_root = False
    
    m.verts.ensure_lookup_table()
    m.verts[i][skin_layer].use_root = True