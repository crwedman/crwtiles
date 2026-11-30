import bpy

class SceneProperties(bpy.types.PropertyGroup):
    source_collection: bpy.props.PointerProperty(type=bpy.types.Collection, name="Input Collection")
    output_collection: bpy.props.PointerProperty(type=bpy.types.Collection, name="Output Collection")
    cube_size: bpy.props.FloatVectorProperty(name="Cube Size", default=(2, 2, 2), subtype='XYZ')
    export_file: bpy.props.StringProperty(name="Export File", default="tile_library.glb", subtype='FILE_PATH')
    json_text: bpy.props.PointerProperty(type=bpy.types.Text, name="JSON Output")

def register():
    bpy.types.Scene.crwtiles = bpy.props.PointerProperty(type=SceneProperties)

def unregister():
    del bpy.types.Scene.crwtiles

