"""第8部で共有する倉庫シーン（原典 instancing 演習の構造を小さく再現）"""

BUILD = '''
from pxr import Usd, UsdGeom, UsdUtils, Kind, Sdf, Gf

def _component(name, meshes, extra=None):
    s = Usd.Stage.CreateNew(f"{name}.usda")
    root = UsdGeom.Xform.Define(s, f"/{name}").GetPrim()
    s.SetDefaultPrim(root)
    Usd.ModelAPI(root).SetKind(Kind.Tokens.component)
    for m in meshes:
        UsdGeom.Mesh.Define(s, f"/{name}/{m}")
    if extra:
        extra(s, root)
    s.Save()

def _box_extra(s, root):
    # 汚れ具合を表すカスタム primvar（マテリアルが読む想定）
    UsdGeom.PrimvarsAPI(root).CreatePrimvar("cleanness", Sdf.ValueTypeNames.FloatArray,
                                            UsdGeom.Tokens.constant).Set([1.0])
    vs = root.GetVariantSets().AddVariantSet("statusVariant")
    for v in ("in_stock", "allocated"):
        vs.AddVariant(v)
        vs.SetVariantSelection(v)
        with vs.GetVariantEditContext():
            root.CreateAttribute("status", Sdf.ValueTypeNames.String).Set(v.upper())
            if v == "allocated":
                UsdGeom.Mesh.Define(s, f"{root.GetPath()}/SM_ShippingLabel")
    vs.SetVariantSelection("in_stock")

_component("CubeBox", ["SM_CubeBox", "SM_CubeBox_Decal_01"], _box_extra)
_component("BlockPallet", ["SM_Pallet_%d" % i for i in range(3)])
_component("BulkStorageRack", ["SM_Rack_%d" % i for i in range(6)])

def _assembly(name, children, specialize_boxes=False):
    s = Usd.Stage.CreateNew(f"{name}.usda")
    root = UsdGeom.Xform.Define(s, f"/{name}").GetPrim()
    s.SetDefaultPrim(root)
    Usd.ModelAPI(root).SetKind(Kind.Tokens.assembly)
    if specialize_boxes:
        s.CreateClassPrim(f"/{name}/_PalletBox")      # 箱へのブロードキャスト用（カプセル化された class）
    for asset, n in children:
        for i in range(1, n + 1):
            p = UsdGeom.Xform.Define(s, f"/{name}/{asset}_{i:02d}").GetPrim()
            p.GetReferences().AddReference(f"./{asset}.usda")
            UsdGeom.XformCommonAPI(p).SetTranslate((i * 0.3, 0, 0))
            if specialize_boxes and asset == "CubeBox":
                p.GetSpecializes().AddSpecialize(f"/{name}/_PalletBox")
    s.Save()

_assembly("BoxPallet", [("CubeBox", 18), ("BlockPallet", 1)], specialize_boxes=True)
_assembly("Rack_BoxPallet", [("BoxPallet", 3), ("BulkStorageRack", 1)])

# 差し込み用のデカール（原典 MiscDecals.usd の /_MixinOverrides/DamagedStamp）
decals = Sdf.Layer.CreateNew("MiscDecals.usda")
decals.ImportFromString("""#usda 1.0
over "_MixinOverrides"
{
    over "DamagedStamp"
    {
        def Mesh "SM_DamagedStamp"
        {
        }
    }
}
""")
decals.Save()

stage = Usd.Stage.CreateNew("Scenario.usda")
world = UsdGeom.Xform.Define(stage, "/World").GetPrim()
stage.SetDefaultPrim(world)
Usd.ModelAPI(world).SetKind(Kind.Tokens.assembly)
wh = UsdGeom.Xform.Define(stage, "/World/Warehouse").GetPrim()
Usd.ModelAPI(wh).SetKind(Kind.Tokens.group)
for i in range(1, 26):
    rack = UsdGeom.Xform.Define(stage, f"/World/Warehouse/Rack_BoxPallet_{i:02d}").GetPrim()
    rack.GetReferences().AddReference("./Rack_BoxPallet.usda")
    UsdGeom.XformCommonAPI(rack).SetTranslate((i * 3.0, 0, 0))
stage.Save()

BOX = "/World/Warehouse/Rack_BoxPallet_01/BoxPallet_03/CubeBox_18"
BOX2 = "/World/Warehouse/Rack_BoxPallet_01/BoxPallet_03/CubeBox_17"

def stats(label):
    s = UsdUtils.ComputeUsdStageStats(stage)
    print(f"{label:24s} prims={s['totalPrimCount']:5d}  instances={s['totalInstanceCount']:4d}  prototypes={s['prototypeCount']}")

def instance_components(flag=True):
    comps = [p for p in stage.Traverse() if Usd.ModelAPI(p).GetKind() == Kind.Tokens.component]
    for p in comps:
        p.SetInstanceable(flag)
'''
