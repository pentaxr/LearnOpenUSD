"""8-5 / 8-6 で共有するポイントインスタンサー演習の部品"""
from pathlib import Path

_JSON = Path(__file__).resolve().parents[2] / "docs" / "exercise_content" / "instancing" / "ex_pt_author" / "points_export.json"
FILES = {"points_export.json": _JSON.read_text()}

AUTHOR = '''
import json
with open("points_export.json") as f:
    export_data = json.load(f)              # シミュレーションから書き出された想定のデータ

pi = UsdGeom.PointInstancer.Define(stage, "/World/Scatter")
prototypes_prim = UsdGeom.Scope.Define(stage, pi.GetPath().AppendChild("Prototypes"))
box = stage.DefinePrim(prototypes_prim.GetPath().AppendChild("CubeBox"))
box.GetReferences().AddReference("./CubeBox.usda")
pallet = stage.DefinePrim(prototypes_prim.GetPath().AppendChild("BlockPallet"))
pallet.GetReferences().AddReference("./BlockPallet.usda")

# 必須プロパティ：prototypes / protoIndices / positions
pi.CreatePrototypesRel().SetTargets([box.GetPath(), pallet.GetPath()])
pi.CreatePositionsAttr(export_data["positions"])
pi.CreateProtoIndicesAttr(export_data["proto_ids"])
pi.CreateOrientationsAttr([Gf.Quath(*q) for q in export_data["orientations"]])

# Scope を over にして、既定の走査（とレンダリング）から外す
prototypes_prim.GetPrim().SetSpecifier(Sdf.SpecifierOver)
'''
