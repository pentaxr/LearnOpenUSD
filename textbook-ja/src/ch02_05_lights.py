"""2-5 ライト（Lights / UsdLux）"""

BODY = r"""
<h3>何のためにあるのか</h3>
<p>ライトは、アプリやレンダラーごとに設定の名前や単位が違いがちです。UsdLux は、太陽のような平行光、面光源、空全体からの光などを<b>共通の型と属性</b>で表すための決まりです。これに沿って書いておけば、どのレンダラーでも同じ明るさ・同じ向きのライトとして読めます。さらに、メッシュを光源にする、配光（IES）を付けるなどの機能は、API スキーマとして後から足せます。</p>

<h3>UsdLux とは</h3>
<p><code>UsdLux</code> は、ライトの種類とライト関連のスキーマをまとめた<b class="k">スキーマドメイン</b>です。さまざまなライトを標準的な方法で表せます。</p>
<div class="scroll-x"><table>
<tr><th>分類</th><th>スキーマ</th><th>イメージ</th></tr>
<tr><td>平行光（directional）</td><td><code>UsdLuxDistantLight</code></td><td>太陽。遠くから −Z 方向へ</td></tr>
<tr><td rowspan="4">エリアライト（area）</td><td><code>UsdLuxCylinderLight</code></td><td>円柱（蛍光灯）</td></tr>
<tr><td><code>UsdLuxRectLight</code></td><td>長方形</td></tr>
<tr><td><code>UsdLuxDiskLight</code></td><td>円盤</td></tr>
<tr><td><code>UsdLuxSphereLight</code></td><td>球（電球）</td></tr>
<tr><td>ドーム（dome）</td><td><code>UsdLuxDomeLight</code></td><td>空全体（環境マップ）</td></tr>
<tr><td>ポータル（portal）</td><td><code>UsdLuxPortalLight</code></td><td>窓などの開口部</td></tr>
</table></div>

<figure class="diagram">
<svg viewBox="0 0 340 120" role="img" aria-label="ライトの種類のアイコン">
 <g font-size="10" text-anchor="middle" fill="#1d2330">
  <g transform="translate(40 50)"><circle r="14" fill="#ffd43b"/><g stroke="#f08c00" stroke-width="2"><line x1="0" y1="20" x2="0" y2="40"/><line x1="-12" y1="20" x2="-12" y2="40"/><line x1="12" y1="20" x2="12" y2="40"/></g><text y="62">Distant</text></g>
  <g transform="translate(110 50)"><rect x="-18" y="-10" width="36" height="20" fill="#fff3bf" stroke="#f08c00"/><text y="62">Rect</text></g>
  <g transform="translate(170 50)"><ellipse rx="18" ry="8" fill="#fff3bf" stroke="#f08c00"/><text y="62">Disk</text></g>
  <g transform="translate(230 50)"><circle r="14" fill="#fff3bf" stroke="#f08c00"/><text y="62">Sphere</text></g>
  <g transform="translate(298 54)"><path d="M-28 10 A28 28 0 0 1 28 10" fill="#d0ebff" stroke="#1c7ed6"/><text y="58">Dome</text></g>
 </g>
</svg>
<figcaption>図1　UsdLux の代表的なライト（イメージ図）</figcaption>
</figure>

<h3>しくみ</h3>
<p>まずシーンにライトのプリムを定義します。ライトのプリムは、ライトの種類ごとのシーン記述（例：平行光なら <code>UsdLuxDistantLight</code>）と、<b class="k">強さ（intensity）・色（color）・減衰（falloff）</b>などを細かく制御するアトリビュートを持ちます。これにより、レンダリング時に正確な照明計算ができます。</p>
<ul>
<li>ライトは <b>Xformable</b>：XformCommonAPI で回転・移動できる（DistantLight は向き、SphereLight は位置が大事）</li>
<li>DistantLight は <b>−Z 軸方向</b>に光を出す</li>
<li>UsdLux には <b>API スキーマ</b>もあり、<b class="k">メッシュやボリュームにライトの性質を追加</b>できる（例：<code>MeshLightAPI</code>）</li>
<li>ライトフィルター、IES プロファイル、ライトリンクなどの高度な機能もある</li>
<li>ライトはビューポート上に形としては表示されないことがあるが、階層には現れる</li>
</ul>
<div class="box note"><span class="lbl">補足（実行確認済み）</span>usda では UsdLux の属性は <code>inputs:intensity</code> / <code>inputs:color</code> のように <code>inputs:</code> 名前空間で保存されます。Python では <code>GetIntensityAttr()</code> などで扱えます。</div>
"""

CH = dict(
    id="2-5", part=2, title="ライト", title_en="Lights (UsdLux)",
    domains=["vis", "model"],
    sources=[("Lights", "scene-description-blueprints/lights.html")],
    learn=[
        "UsdLux スキーマドメインと代表的なライトの種類",
        "ライトの属性：intensity・color・falloff",
        "ライトは Xformable（向き・位置を変えられる）",
        "API スキーマでメッシュやボリュームを光らせる",
        "<code>UsdLux.DistantLight.Define</code> / <code>GetIntensityAttr</code> / <code>GetColorAttr</code>",
    ],
    body=BODY,
    examples=[
        dict(title="例1：DistantLight（平行光）を置く", run=True, py='''
from pxr import Usd, UsdGeom, UsdLux

stage = Usd.Stage.CreateNew("distant_light.usda")
world = UsdGeom.Xform.Define(stage, "/World")
UsdGeom.Cube.Define(stage, "/World/Geometry/Cube")

# ライト用の Scope にまとめる
UsdGeom.Scope.Define(stage, "/World/Lights")
sun = UsdLux.DistantLight.Define(stage, "/World/Lights/SunLight")
stage.Save()
print([str(p.GetPath()) for p in stage.Traverse()])
''', usda_title="distant_light.usda（Lights 部分）", usda='''
def Scope "Lights"
{
    # 平行光。−Z 方向へ光る
    def DistantLight "SunLight"
    {
    }
}
'''),
        dict(title="例2：ライトの属性を設定する", run=True, py='''
from pxr import Gf, Usd, UsdGeom, UsdLux

stage = Usd.Stage.CreateNew("light_props.usda")
UsdGeom.Cube.Define(stage, "/Geometry/Box")
UsdGeom.Scope.Define(stage, "/Lights")
sun = UsdLux.DistantLight.Define(stage, "/Lights/Sun")
bulb = UsdLux.SphereLight.Define(stage, "/Lights/SphereLight")

# 平行光：赤、強さ 120、45° 傾ける
sun.GetColorAttr().Set(Gf.Vec3f(1.0, 0.0, 0.0))
sun.GetIntensityAttr().Set(120.0)
if not (api := UsdGeom.XformCommonAPI(sun)):
    raise Exception("Prim not compatible with XformCommonAPI")
api.SetRotate((45.0, 0.0, 0.0))

# 球ライト：青、強さ 50000、位置を移動
bulb.GetColorAttr().Set(Gf.Vec3f(0.0, 0.0, 1.0))
bulb.GetIntensityAttr().Set(50000.0)
UsdGeom.XformCommonAPI(bulb).SetTranslate((5.0, 10.0, 0.0))
stage.Save()
print(stage.GetRootLayer().ExportToString())
''', usda_title="light_props.usda（Sun 部分）", usda='''
def DistantLight "Sun"
{
    # 色（赤）
    color3f inputs:color = (1, 0, 0)
    # 強さ
    float inputs:intensity = 120
    # 向き（X 軸まわりに 45°）
    float3 xformOp:rotateXYZ = (45, 0, 0)
    uniform token[] xformOpOrder = ["xformOp:rotateXYZ"]
}
'''),
        dict(title="補足：メッシュを光らせる API スキーマ", run=True, py='''
from pxr import Usd, UsdGeom, UsdLux

stage = Usd.Stage.CreateInMemory()
panel = UsdGeom.Mesh.Define(stage, "/LightPanel")
# メッシュにライトの性質を足す
UsdLux.MeshLightAPI.Apply(panel.GetPrim())
print(panel.GetPrim().GetTypeName(), panel.GetPrim().GetAppliedSchemas())
''', note="MeshLightAPI を適用すると、LightAPI やライトリンク用のコレクションも一緒に付きます（補足・実行確認済み）。"),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>UsdLux.SphereLight.Define(stage, path)</code></td><td>ライトを定義（Distant / Rect / Disk / Dome…も同様）</td></tr>
<tr><td><code>light.GetIntensityAttr().Set(v)</code></td><td>強さ</td></tr>
<tr><td><code>light.GetColorAttr().Set(Gf.Vec3f)</code></td><td>色</td></tr>
<tr><td><code>UsdGeom.XformCommonAPI(light)</code></td><td>ライトの向き・位置</td></tr>
<tr><td><code>UsdLux.MeshLightAPI.Apply(prim)</code></td><td>メッシュを光源にする</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="choice", title="💡 この照明にはどのライト？",
             prompt="場面を選んでください。",
             options=[
                 dict(label="屋外の太陽光", html="<b>DistantLight</b>：平行光。向き（回転）が重要。"),
                 dict(label="空全体からの環境光（HDRI）", html="<b>DomeLight</b>：シーンを包むドーム。"),
                 dict(label="天井の蛍光灯", html="<b>CylinderLight</b>（エリアライト）。"),
                 dict(label="裸電球", html="<b>SphereLight</b>：位置（移動）が重要。"),
                 dict(label="室内に光を入れる窓", html="<b>PortalLight</b>：ドームライトの光を開口部から導く。"),
                 dict(label="光る看板のメッシュ", html="<b>MeshLightAPI</b>：既存のメッシュに API スキーマで光源の性質を追加。"),
             ]),
        dict(kind="sorter", title="📋 UsdLux：ライトのプリムを作る手順", top="最初", bottom="最後",
             items=[["ライト用の Scope を作る", "/World/Lights"], ["UsdLux.XxxLight.Define でライトを定義", "種類を選ぶ"], ["intensity・color などを Set", "見た目を決める"], ["XformCommonAPI で向き・位置", "ライトは Xformable"], ["stage.Save()", "保存"]]),
    ],
    cards=[
        ["UsdLux", "UsdLux", "ライトのスキーマドメイン。"],
        ["DistantLight", "平行光（ディスタントライト）", "遠方から −Z 方向へ光る。太陽。"],
        ["Area light", "エリアライト", "Rect / Disk / Sphere / Cylinder など面積を持つ光源。"],
        ["DomeLight", "ドームライト", "シーン全体を包む環境光。"],
        ["PortalLight", "ポータルライト", "窓などの開口部から光を導く。"],
        ["Intensity", "強さ", "ライトの明るさ。"],
        ["Falloff", "減衰", "距離などによる光の弱まり方。"],
        ["MeshLightAPI", "MeshLightAPI", "メッシュを光源にする API スキーマ。"],
    ],
    traps=[
        ("DistantLight の向き", "DistantLight は −Z 方向に光る。向きは回転で変える（位置は関係ない）。"),
        ("ライトは Xformable", "ライトも XformCommonAPI で移動・回転できる。"),
        ("メッシュも光らせられる", "UsdLux の API スキーマ（MeshLightAPI など）でメッシュやボリュームにライトの性質を足せる。"),
        ("エリアライトの種類", "Cylinder・Rect・Disk・Sphere はエリアライト。Distant は平行光、Dome はドーム。"),
    ],
    quiz=[
        dict(d="Visualization", en="Which UsdLux schema represents a directional light, commonly used for sunlight?", ja="太陽光によく使う平行光のスキーマは？", o=[["UsdLuxSphereLight", ""], ["UsdLuxDomeLight", ""], ["UsdLuxRectLight", ""], ["UsdLuxDistantLight", ""]], a=3, x="DistantLight＝directional light。"),
        dict(d="Visualization", en="In which direction does a UsdLuxDistantLight emit light by default?", ja="DistantLight は既定でどの方向に光る？", o=[["+Y", ""], ["+X", ""], ["-Z", ""], ["All directions", "全方向"]], a=2, x="原典：A light is emitted from a distance source along the -Z axis."),
        dict(d="Data Modeling", en="How can you make an existing mesh emit light in USD?", ja="既存のメッシュを光源にするには？", o=[["Apply a UsdLux API schema like MeshLightAPI", "MeshLightAPI などの UsdLux API スキーマを適用する"], ["Change its typeName to SphereLight", "typeName を SphereLight に変える"], ["Bind a DomeLight to it with material:binding", "material:binding で DomeLight をバインドする"], ["It is not possible; only light prims emit", "不可能（ライトプリムだけが発光する）"]], a=0, x="UsdLux has API schemas that allow you to add light behavior to prims（meshes and volumes）。"),
        dict(d="Visualization", en="Which of these is NOT an area light in UsdLux?", ja="UsdLux のエリアライトでないものは？", o=[["UsdLuxRectLight", ""], ["UsdLuxDistantLight", ""], ["UsdLuxDiskLight", ""], ["UsdLuxCylinderLight", ""]], a=1, x="Distant は平行光。Cylinder・Rect・Disk・Sphere がエリアライト。"),
        dict(d="Pipeline Development", en="A script needs to aim a DistantLight 45 degrees downward. What is the appropriate approach?", ja="DistantLight を 45° 下向きにしたい。適切な方法は？", o=[["Set its translate so it sits above the scene", "シーンの上に来るよう移動を設定する"], ["Lower its intensity so it seems to point down", "光の強さを下げて下向きに見せる"], ["Add a sublayer that stores the light direction", "光の向きを持つサブレイヤーを足す"], ["Rotate it, e.g. with XformCommonAPI.SetRotate", "XformCommonAPI で回転させる"]], a=3, x="ライトは Xformable。DistantLight は向きが意味を持つ。"),
    ],
    summary=[
        "UsdLux＝ライトのスキーマドメイン",
        "Distant（平行光・−Z）／エリア（Cylinder・Rect・Disk・Sphere）／Dome／Portal",
        "intensity・color・falloff などの属性で制御（usda では inputs:）",
        "ライトは Xformable。向きや位置は XformCommonAPI で",
        "API スキーマでメッシュ・ボリュームも光源にできる",
    ],
    new_terms="平行光（DistantLight）／エリアライト（Area light）／ドームライト（DomeLight）／減衰（Falloff）／ライトリンク（Light linking）",
    next="<p>第2部の5章目。次は第2部の最後、<b>2-6 マテリアルとシェーダー（UsdShade）</b>です。</p>",
)
