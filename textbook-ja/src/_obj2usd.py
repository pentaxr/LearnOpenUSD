"""第7部で共有する obj2usd コンバーターの部品（原典 Developing Data Exchange Pipelines の演習に沿う）"""
from pathlib import Path

_DATA = Path(__file__).resolve().parents[2] / "docs" / "exercise_content" / "data_exchange"
FILES = {name: (_DATA / name).read_text() for name in ("shapes.obj", "shapes.mtl")}

HEAD = '''
import argparse
import logging
import math
from enum import Enum
from pathlib import Path

import assimp_py   # pip install assimp-py==1.0.8（原典の指定バージョン）
from pxr import Gf, Sdf, Tf, Usd, UsdGeom, UsdShade

logger = logging.getLogger("obj2usd")


class UpAxis(Enum):
    Y = UsdGeom.Tokens.y
    Z = UsdGeom.Tokens.z

    def __str__(self):
        return self.value
'''

GEOM_LOOP = '''
    for mesh in scene.meshes:
        # Replace any invalid characters with underscores.
        sanitized_mesh_name = Tf.MakeValidIdentifier(mesh.name)
        usd_mesh = UsdGeom.Mesh.Define(stage, f"/{sanitized_mesh_name}")

        face_vertex_counts = []
        face_vertex_indices = []
        for indices in mesh.indices:
            face_vertex_indices.extend(indices)         # 平らな1本のリストに
            face_vertex_counts.append(len(indices))     # 面ごとの頂点数

        usd_mesh.CreatePointsAttr(mesh.vertices)
        usd_mesh.CreateFaceVertexCountsAttr().Set(face_vertex_counts)
        usd_mesh.CreateFaceVertexIndicesAttr().Set(face_vertex_indices)
        # ポリゴンメッシュとして扱う（OBJ は SubD を持たない）
        usd_mesh.CreateSubdivisionSchemeAttr(UsdGeom.Tokens.none)
        if mesh.normals:
            usd_mesh.CreateNormalsAttr(mesh.normals)
'''

MATERIAL_BLOCK = '''
        # Get the mesh's material by index
        mtl = scene.materials[mesh.material_index]
        if not mtl:
            continue
        sanitized_mat_name = Tf.MakeValidIdentifier(mtl["NAME"])
        material_path = Sdf.Path(f"/{sanitized_mat_name}")

        material = UsdShade.Material.Define(stage, material_path)
        shader = UsdShade.Shader.Define(stage, material_path.AppendChild("Shader"))
        shader.CreateIdAttr("UsdPreviewSurface")
        material.CreateSurfaceOutput().ConnectToSource(shader.ConnectableAPI(), UsdShade.Tokens.surface)

        diffuse_color = mtl["COLOR_DIFFUSE"]
        emissive_color = mtl["COLOR_EMISSIVE"]
        specular_color = mtl["COLOR_SPECULAR"]
        # Convert specular shininess to roughness.
        roughness = 1 - math.sqrt(mtl["SHININESS"] / 1000.0)
        shader.CreateInput("useSpecularWorkflow", Sdf.ValueTypeNames.Int).Set(1)
        shader.CreateInput("diffuseColor", Sdf.ValueTypeNames.Color3f).Set(Gf.Vec3f(diffuse_color))
        shader.CreateInput("emissiveColor", Sdf.ValueTypeNames.Color3f).Set(Gf.Vec3f(emissive_color))
        shader.CreateInput("specularColor", Sdf.ValueTypeNames.Color3f).Set(Gf.Vec3f(specular_color))
        shader.CreateInput("roughness", Sdf.ValueTypeNames.Float).Set(roughness)

        binding_api = UsdShade.MaterialBindingAPI.Apply(usd_mesh.GetPrim())
        binding_api.Bind(material)
'''

def extract(geometry=True, materials=True, metadata=True):
    meta = '''
    UsdGeom.SetStageUpAxis(stage, UsdGeom.Tokens.y)
    # Assume linear units as meters.
    UsdGeom.SetStageMetersPerUnit(stage, UsdGeom.LinearUnits.meters)
''' if metadata else ""
    body = (GEOM_LOOP if geometry else "") + (MATERIAL_BLOCK if materials else "")
    return f'''

def extract(input_file: Path, output_file: Path) -> Usd.Stage:
    logger.info("Executing extraction phase...")
    process_flags = 0
    scene = assimp_py.ImportFile(str(input_file), process_flags)
    stage: Usd.Stage = Usd.Stage.CreateNew(str(output_file))
{meta}{body}
    return stage
'''

SET_DEFAULT_PRIM = '''

def set_default_prim(stage: Usd.Stage):
    """OBJ にはシーンのルートがない。全プリムを /World の下へ移して参照できるようにする"""
    root_prims = stage.GetPseudoRoot().GetChildren()
    world_prim = UsdGeom.Xform.Define(stage, "/World").GetPrim()
    stage.SetDefaultPrim(world_prim)
    editor = Usd.NamespaceEditor(stage)
    for prim in root_prims:
        editor.ReparentPrim(prim, world_prim)
        editor.ApplyEdits()
'''

SET_UP_AXIS = '''

def set_up_axis(stage: Usd.Stage, up_axis: UpAxis):
    """エクスポートオプション：upAxis を変え、必要なら補正の回転を入れる"""
    if up_axis == UpAxis.Y:
        UsdGeom.SetStageUpAxis(stage, UsdGeom.Tokens.y)
    else:
        UsdGeom.SetStageUpAxis(stage, UsdGeom.Tokens.z)
        xformable = UsdGeom.Xformable(stage.GetDefaultPrim())
        xformable.AddRotateXOp(opSuffix="unitsResolve").Set(90.0)
'''

def transform(steps=()):
    lines = "\n".join(f"    {s}" for s in steps) or "    pass"
    return f'''

def transform(stage: Usd.Stage, args: argparse.Namespace):
    logger.info("Executing transformation phase...")
{lines}
'''

MAIN = '''

def main(args: argparse.Namespace):
    stage: Usd.Stage = extract(args.input, args.output)   # 抽出フェーズ
    transform(stage, args)                                # 変換フェーズ
    stage.Save()
    return stage
'''

VALIDATE = '''

def validate(stage):
    """usdchecker と同じ検証フレームワーク（UsdValidation）で全バリデーターを実行"""
    from pxr import UsdValidation
    registry = UsdValidation.ValidationRegistry()
    context = UsdValidation.ValidationContext(registry.GetOrLoadAllValidators())
    errors = [e for e in context.Validate(stage)
              if e.GetType() != UsdValidation.ValidationErrorType.None_]
    for e in errors:
        print(f"  [{e.GetType().displayName}] {e.GetName()}")
    print(f"  -> {len(errors)} error(s)")
'''

def run(up_axis="Y"):
    """CLI の代わりに argparse.Namespace を作って main を呼ぶ（教材用）"""
    return f'''
args = argparse.Namespace(input=Path("shapes.obj"), output=Path("shapes.usda"), up_axis=UpAxis.{up_axis})
stage = main(args)
'''
