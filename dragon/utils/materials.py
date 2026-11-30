# materials.py

import bpy, sys
from pathlib import Path

def add_color(name, r, g, b, a):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    principled_bsdf_node = mat.node_tree.nodes.get('Principled BSDF')
    principled_bsdf_node.inputs['Base Color'].default_value = (r, g, b, a)

    return mat
    
def create_scales(
    name,
    scale=(13.000, 13.000, 13.000),
    colors=[
        (0.55, 0.40, 0.00, 1.0),  # scale edges
        (1.00, 0.65, 0.00, 1.0),
        (1.00, 0.85, 0.10, 1.0) # highlight
    ],
    positions=[0.600, 0.884, 1.000]
):
    # create a material to hold scales
    scales_mat = bpy.data.materials.new(name=name)
    scales_mat.use_nodes = True
    scales_nodes = scales_mat.node_tree.nodes
    scales_links = scales_mat.node_tree.links
    
    # create a texture image node
    tex_img_node = scales_nodes.new(type="ShaderNodeTexImage")
    mod_dir = Path(__file__).resolve().parent
    dragon_dir = mod_dir.parent
    file_path = dragon_dir / "scales.jpg"
    scales_image = bpy.data.images.load(str(file_path))
    tex_img_node.image = scales_image
    tex_img_node.projection = 'BOX'
    
    # create a mapping node
    mapping_node = scales_nodes.new(type="ShaderNodeMapping")
    mapping_node.inputs['Scale'].default_value = scale
    
    # create a texture coordinate node
    tex_coord_node = scales_nodes.new(type='ShaderNodeTexCoord')
    tex_coord_node.from_instancer = True
    
    # create a color ramp
    color_ramp_node = scales_nodes.new(type="ShaderNodeValToRGB")
    cr = color_ramp_node.color_ramp
    
    # add a new color to stop the color ramp
    cr.elements.new(position = 0.5)
    
    
    # set the colors and positions for all color stops
    cr.elements[0].color = colors[0]
    cr.elements[1].color = colors[1]
    cr.elements[2].color = colors[2]
    
    cr.elements[0].position = positions[0]
    cr.elements[1].position = positions[1]
    cr.elements[2].position = positions[2]
    
    # set the links between the nodes
    scales_links.new(tex_coord_node.outputs['Generated'], mapping_node.inputs['Vector'])
    scales_links.new(mapping_node.outputs['Vector'], tex_img_node.inputs['Vector'])
    scales_links.new(tex_img_node.outputs['Color'], color_ramp_node.inputs['Fac'])
    
    """
    # get the principled BSDF node and link it
    principled_bsdf_node = scales_nodes.get('Principled BSDF')
    scales_links.new(tex_img_node.outputs['Color'], principled_bsdf_node.inputs['Base Color'])
    scales_links.new(color_ramp_node.outputs['Color'], principled_bsdf_node.inputs[27])
    principled_bsdf_node.inputs[28].default_value = 1.0
    """
    # get the principled BSDF node and link it
    principled_bsdf_node = scales_nodes.get('Principled BSDF')

    # use the color ramp for the visible color
    scales_links.new(color_ramp_node.outputs['Color'], principled_bsdf_node.inputs['Base Color'])

    return scales_mat
    
# create feathers????
def create_feathers(
    name,
    feather=(13.00, 13.000, 13.000),
    colors=[
        (0.65, 0.13, 0.00, 1.0),  # dark
        (1.00, 0.28, 0.00, 1.0),    # mid
        (1.00, 0.65, 0.25, 1.0)   # highlight
    ],
    positions=[0.4, 0.7, 1.0]
):
    # create a material to hold feathers
    feathers_mat = bpy.data.materials.new(name=name)
    feathers_mat.use_nodes = True
    feathers_nodes = feathers_mat.node_tree.nodes
    feathers_links = feathers_mat.node_tree.links
    
    # create a texture image node
    tex_img_node = feathers_nodes.new(type="ShaderNodeTexImage")
    mod_dir = Path(__file__).resolve().parent
    dragon_dir = mod_dir.parent
    file_path = dragon_dir / "feathers2.jpg"
    feathers_image = bpy.data.images.load(str(file_path))
    tex_img_node.image = feathers_image
    tex_img_node.projection = 'BOX'
    
    # create a mapping node
    mapping_node = feathers_nodes.new(type="ShaderNodeMapping")
    mapping_node.inputs['Scale'].default_value = feather
    
    # create a texture coordinate node
    tex_coord_node = feathers_nodes.new(type='ShaderNodeTexCoord')
    tex_coord_node.from_instancer = True
    
    # create a color ramp
    color_ramp_node = feathers_nodes.new(type="ShaderNodeValToRGB")
    cr = color_ramp_node.color_ramp
    
    # add a new color to stop the color ramp
    cr.elements.new(position = 0.5)
    
    
    # set the colors and positions for all color stops
    cr.elements[0].color = colors[0]
    cr.elements[1].color = colors[1]
    cr.elements[2].color = colors[2]
    
    cr.elements[0].position = positions[0]
    cr.elements[1].position = positions[1]
    cr.elements[2].position = positions[2]
    
    # set the links between the nodes
    feathers_links.new(tex_coord_node.outputs['Generated'], mapping_node.inputs['Vector'])
    feathers_links.new(mapping_node.outputs['Vector'], tex_img_node.inputs['Vector'])
    feathers_links.new(tex_img_node.outputs['Color'], color_ramp_node.inputs['Fac'])
    
    # get the principled BSDF node and link it
    principled_bsdf_node = feathers_nodes.get('Principled BSDF')

    # use the color ramp for the visible color
    feathers_links.new(color_ramp_node.outputs['Color'], principled_bsdf_node.inputs['Base Color'])

    return feathers_mat