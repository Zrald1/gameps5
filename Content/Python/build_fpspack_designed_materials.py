"""Build the custom FPSPack arm/rifle materials and assign them to the meshes."""
import json, os, unreal
PROJECT=r'C:\Users\Zrald\Documents\Unreal Projects\MyProject'
DEST='/Game/RuinedCity/Weapons/FPSPack'
REPORT=os.path.join(PROJECT,'Intermediate','fpspack_designed_materials_report.json')

def import_texture(srcfile,name):
    objpath=f'{DEST}/{name}.{name}'
    if unreal.EditorAssetLibrary.does_asset_exist(objpath):
        unreal.EditorAssetLibrary.delete_asset(objpath)
    task=unreal.AssetImportTask()
    task.set_editor_property('filename',srcfile)
    task.set_editor_property('destination_path',DEST)
    task.set_editor_property('destination_name',name)
    task.set_editor_property('replace_existing',True)
    task.set_editor_property('automated',True)
    task.set_editor_property('save',True)
    unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks([task])
    tex=unreal.load_asset(objpath)
    if tex:
        # Kuptchi's README asks for nearest + uncompressed for the intentionally
        # low-resolution PSX textures. These assets are tiny, so uncompressed RGBA
        # is cheap and avoids BC block artifacts on the hands.
        try: tex.set_editor_property('filter',unreal.TextureFilter.TF_NEAREST)
        except Exception: pass
        try: tex.set_editor_property('compression_settings',unreal.TextureCompressionSettings.TC_EDITOR_ICON)
        except Exception: pass
        try: tex.set_editor_property('mip_gen_settings',unreal.TextureMipGenSettings.TMGS_NO_MIPMAPS)
        except Exception: pass
        try: tex.set_editor_property('srgb',True)
        except Exception: pass
        unreal.EditorAssetLibrary.save_asset(f'{DEST}/{name}')
    return tex

def make_textured_material(name,tex):
    objpath=f'{DEST}/{name}.{name}'
    if unreal.EditorAssetLibrary.does_asset_exist(objpath):
        unreal.EditorAssetLibrary.delete_asset(objpath)
    tools=unreal.AssetToolsHelpers.get_asset_tools()
    mat=tools.create_asset(name,DEST,unreal.Material,unreal.MaterialFactoryNew())
    mel=unreal.MaterialEditingLibrary
    sample=mel.create_material_expression(mat,unreal.MaterialExpressionTextureSample,-650,-160)
    sample.set_editor_property('texture',tex)
    mel.connect_material_property(sample,'RGB',unreal.MaterialProperty.MP_BASE_COLOR)
    # Authored-pack material guidance: roughness 1, specular 0.
    rough=mel.create_material_expression(mat,unreal.MaterialExpressionConstant,-430,110)
    rough.set_editor_property('r',1.0)
    mel.connect_material_property(rough,'',unreal.MaterialProperty.MP_ROUGHNESS)
    spec=mel.create_material_expression(mat,unreal.MaterialExpressionConstant,-430,230)
    spec.set_editor_property('r',0.0)
    mel.connect_material_property(spec,'',unreal.MaterialProperty.MP_SPECULAR)
    try: mel.recompile_material(mat)
    except Exception: pass
    unreal.EditorAssetLibrary.save_asset(f'{DEST}/{name}')
    return mat

report={}
arms_tex=import_texture(os.path.join(PROJECT,'Intermediate','FPS_Arms_Albedo_Tactical_v4_skin.png'),'FPS_Arms_Albedo_Tactical')
rifle_tex=import_texture(os.path.join(PROJECT,'Intermediate','FPSPack','rifle','Rifle_01_Albedo.png'),'Rifle_01_Albedo')
report['textures']={'arms':bool(arms_tex),'rifle':bool(rifle_tex)}
arms_mat=make_textured_material('M_FPSArms_Tactical',arms_tex) if arms_tex else None
rifle_mat=make_textured_material('M_Rifle_01_Pack',rifle_tex) if rifle_tex else None
report['materials']={'arms':bool(arms_mat),'rifle':bool(rifle_mat)}
for meshpath,mat,key in [
    (f'{DEST}/FP_Arms.FP_Arms',arms_mat,'arms_assign'),
    (f'{DEST}/Rifle_01.Rifle_01',rifle_mat,'rifle_assign')]:
    mesh=unreal.load_asset(meshpath)
    ok=False
    if mesh and mat:
        try:
            mesh.set_material(0,mat)
            unreal.EditorAssetLibrary.save_asset(meshpath.split('.')[0])
            ok=True
        except Exception as e:
            report[key+'_err']=str(e)
    report[key]=ok
open(REPORT,'w',encoding='utf-8').write(json.dumps(report,indent=2))
unreal.log('FPSPACK_DESIGNED_MATERIALS='+json.dumps(report))
