"""2-6 マテリアルとシェーダー（UsdShade）"""

BODY = r"""
<h3>何に困っていたのか</h3>
<p>マテリアルは、アプリやレンダラーごとにシェーダーの作りが違うので、アセットを渡すと見た目が崩れやすい部分です（補足：一般的な問題）。USD は、マテリアルを<b>ノードのつなぎ方（グラフ）としてデータで書き</b>、どのシェーダーを使うかは名前（<code>info:id</code>）で指定します。中身のコードは持たないので、各レンダラーが自分の実装で同じ指示を再現します。</p>
<h3>全体の流れ</h3>
<ol>
<li><code>Material</code> プリムの中に <code>Shader</code> プリムを置き、<code>info:id = "UsdPreviewSurface"</code> で種類を決める</li>
<li>シェーダーの <code>inputs:diffuseColor</code> などに値を入れる（関数の引数のようなもの）</li>
<li>シェーダーの <code>outputs:surface</code> を、マテリアルの <code>outputs:surface</code> につなぐ</li>
<li>メッシュに <code>material:binding</code> で、このマテリアルを割り当てる</li>
<li>レンダラーは割り当てをたどってマテリアルを見つけ、つながったシェーダーを自分の実装で計算する</li>
</ol>

<h3>マテリアルとは</h3>
<p>マテリアル（Material）は、表面が光にどう反応するか（色、粗さ・つや、金属かどうか）を記述します。OpenUSD のマテリアルは <code>Material</code> 型のプリムですが、<b class="k">その値を自分では持ちません</b>。マテリアルは<b>シェーディングネットワーク（shading network）</b>＝つながったシェーダープリムの集まりの入れ物で、その結果をレンダラーに見せます。</p>
<p>表面の見た目を<b>シーンの中に一度だけ</b>記述しておけば、シーンを読むどのアプリでも同じようにレンダリングできる、というのがねらいです。</p>

<h3>UsdShade の部品</h3>
<table>
<tr><th>部品</th><th>役割</th></tr>
<tr><td><code>UsdShadeMaterial</code></td><td>入れ物。レンダラーが探し、ジオメトリがバインドされる相手</td></tr>
<tr><td><code>UsdShadeShader</code></td><td>ネットワークのノード。実装名を持ち、入力と出力を公開する</td></tr>
<tr><td><code>UsdShadeNodeGraph</code></td><td>シェーダーを自分の入出力の後ろにまとめ、サブネットワークを再利用できるようにする</td></tr>
<tr><td><code>UsdShadeMaterialBindingAPI</code></td><td>マテリアルをジオメトリに割り当てる <b>API スキーマ</b></td></tr>
</table>

<h3>シェーダー：info:id と inputs: / outputs:</h3>
<ul>
<li>シェーダーは <code>info:id</code> アトリビュートで<b>実装</b>を指定する。最も広く対応しているのは <b class="k">UsdPreviewSurface</b>（アプリ間で見た目をそろえるための小さな表面シェーダー。仕様書あり）</li>
<li>パラメータは <code>inputs:</code> 名前空間のアトリビュート（例：<code>inputs:diffuseColor</code>）、結果は <code>outputs:</code> 名前空間</li>
</ul>

<h3>接続（connection）とターミナル出力</h3>
<p>シェーダー同士は<b class="k">接続（connections）</b>でつなぎます。接続は入力や出力に書かれ、値の供給元（source）を指します。ネットワークは、マテリアルの<b>ターミナル出力（terminal outputs）</b>で終わります。</p>
<figure class="diagram">
<svg viewBox="0 0 340 200" role="img" aria-label="プリムバーリーダー → PreviewSurface → Material の surface 出力 ← material:binding">
 <defs><marker id="m26" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="#7048e8"/></marker></defs>
 <g font-size="10">
  <rect x="6" y="26" width="98" height="56" rx="6" fill="#fff4e6" stroke="#e8590c"/><text x="55" y="42" text-anchor="middle" font-weight="700" fill="#1d2330">ColorReader</text><text x="55" y="56" text-anchor="middle" fill="#5b6475" font-size="8.5">PrimvarReader_float3</text><text x="55" y="74" text-anchor="middle" fill="#1d2330" font-family="monospace" font-size="8.5">outputs:result</text>
  <rect x="122" y="18" width="104" height="72" rx="6" fill="#e7f5ff" stroke="#1c7ed6"/><text x="174" y="34" text-anchor="middle" font-weight="700" fill="#1d2330">PreviewSurface</text><text x="174" y="48" text-anchor="middle" fill="#5b6475" font-size="8.5">info:id=UsdPreviewSurface</text><text x="174" y="64" text-anchor="middle" fill="#1d2330" font-family="monospace" font-size="8.5">inputs:diffuseColor</text><text x="174" y="80" text-anchor="middle" fill="#1d2330" font-family="monospace" font-size="8.5">outputs:surface</text>
  <rect x="244" y="10" width="90" height="88" rx="8" fill="#ebfbee" stroke="#76b900" stroke-width="2"/><text x="289" y="28" text-anchor="middle" font-weight="700" fill="#1d2330">Material</text><text x="289" y="56" text-anchor="middle" fill="#1d2330" font-family="monospace" font-size="8.5">outputs:surface</text><text x="289" y="70" text-anchor="middle" fill="#5b6475" font-size="8.5">（ターミナル）</text><text x="289" y="88" text-anchor="middle" fill="#1d2330" font-family="monospace" font-size="8">outputs:mdl:surface</text>
  <path d="M104 70 C114 70 112 60 122 60" stroke="#7048e8" stroke-width="2" fill="none" marker-end="url(#m26)"/>
  <path d="M226 76 C236 76 234 53 244 53" stroke="#7048e8" stroke-width="2" fill="none" marker-end="url(#m26)"/>
  <text x="170" y="112" text-anchor="middle" fill="#7048e8">紫の矢印＝接続（.connect）。値の流れ →</text>
  <rect x="120" y="140" width="110" height="46" rx="6" fill="#f1f3f5" stroke="#adb5bd"/><text x="175" y="160" text-anchor="middle" font-weight="700" fill="#1d2330">Cube（ジオメトリ）</text><text x="175" y="176" text-anchor="middle" fill="#5b6475" font-size="8.5">primvars:displayColor</text>
  <path d="M230 160 C270 160 290 130 289 100" stroke="#e8590c" stroke-width="2" fill="none" stroke-dasharray="5 3"/><text x="300" y="150" fill="#e8590c" font-size="9">material:binding</text><text x="300" y="162" fill="#e8590c" font-size="9">（rel）</text>
  <path d="M120 170 C60 170 55 120 55 84" stroke="#e8590c" stroke-width="1.5" fill="none" stroke-dasharray="2 3"/><text x="8" y="132" fill="#e8590c" font-size="9">描画中のプリムの</text><text x="8" y="144" fill="#e8590c" font-size="9">primvar を読む</text>
 </g>
</svg>
<figcaption>図1　シェーディングネットワーク（例4の構成）。接続はアトリビュート同士、バインディングはリレーションシップ</figcaption>
</figure>
<ul>
<li><code>outputs:surface</code>：表面が光にどう反応するか／<code>outputs:displacement</code>：どう変位するか</li>
<li>1つのマテリアルに<b class="k">複数のシェーディングシステム用のターミナル</b>を持てる（例：<code>outputs:surface</code> と <code>outputs:mdl:surface</code>）。異なるシェーディング言語のレンダラーに1つのマテリアルで対応できる</li>
<li><b>プリムバーリーダー（primvar reader）</b>シェーダーは、描画中のジオメトリから名前つきの primvar（色やテクスチャ座標）を取り出してネットワークに渡す。<code>varname</code> には <code>primvars:</code> を除いた名前を書く</li>
<li>テクスチャも同じ形：<code>UsdPrimvarReader_float2</code> が <code>st</code> を読み、<code>UsdUVTexture</code> に座標を渡す</li>
</ul>

<h3>バインディング：material:binding は階層を継承する</h3>
<p>ジオメトリは<b>バインディング</b>でマテリアルを受け取ります。ジオメトリのプリムに書かれた <code>material:binding</code> <b>リレーションシップ</b>がマテリアルを指します。</p>
<ul>
<li>バインディングは<b class="k">名前空間の階層を下へ継承</b>される。親のバインディングは、自分のバインディングを持たない子孫すべてに効く</li>
<li>既定では、<b>プリム自身のバインディングが祖先からの継承より勝つ</b></li>
<li>祖先側で <code>SetMaterialBindingStrength()</code> により <b>strongerThanDescendants</b> にすると、祖先のバインディングが子孫自身のバインディングに勝つ（アセンブリの見た目を部品ごとに変えさせたくないとき）</li>
<li><b>バインドの前に必ず MaterialBindingAPI を適用</b>する。適用なしでも解決はされるが、API スキーマがないと警告が出る</li>
</ul>
"""

BIND_HTML = r"""
<div class="small">Shelf に Red をバインド済み。Box_2 の直接バインディングと、Shelf 側の強さを切り替えます。</div>
<label class="layer-row"><span class="nm">Box_2 に Blue を直接バインド</span><span class="sw"><input type="checkbox" id="bd2" checked><span></span></span></label>
<label class="layer-row"><span class="nm">Shelf の強さ = strongerThanDescendants</span><span class="sw"><input type="checkbox" id="bst"><span></span></span></label>
<div id="bres" style="display:flex;gap:8px;margin-top:8px"></div>
<div class="log" id="blog"></div>
"""
BIND_JS = r"""
{const a=document.getElementById('bd2'),b=document.getElementById('bst'),r=document.getElementById('bres'),l=document.getElementById('blog');
const f=()=>{const res=[0,1,2].map(i=>{if(i===2&&a.checked&&!b.checked)return['Blue','#1c7ed6','Box_2 自身'];return['Red','#e03131','Shelf']});
r.innerHTML=res.map((x,i)=>`<div style="flex:1;text-align:center"><div style="height:52px;border-radius:8px;background:${x[1]}"></div><div class="small">Box_${i}<br><b>${x[0]}</b><br><span class="muted">bound on ${x[2]}</span></div></div>`).join('');
l.innerHTML=b.checked?'祖先（Shelf）が <b>strongerThanDescendants</b> → 子孫自身のバインディングより祖先が勝つ。':a.checked?'既定（weakerThanDescendants）→ Box_2 は<b>自分のバインディング</b>が勝つ。Box_0/1 は Shelf から継承。':'Box_2 にバインディングがない → 3つとも Shelf から継承。'};
a.addEventListener('change',f);b.addEventListener('change',f);f();}
"""

CH = dict(
    id="2-6", part=2, title="マテリアルとシェーダー", title_en="Materials and Shaders (UsdShade)",
    domains=["vis", "dx", "model", "comp"],
    sources=[("Materials and Shaders", "scene-description-blueprints/materials-shaders.html")],
    learn=[
        "マテリアル（Material）＝シェーディングネットワークの入れ物",
        "UsdShade の部品：Material / Shader / NodeGraph / MaterialBindingAPI",
        "<code>info:id</code>・UsdPreviewSurface・<code>inputs:</code> / <code>outputs:</code>・接続・ターミナル出力",
        "<code>material:binding</code> の継承と strongerThanDescendants",
        "プリムバーリーダーで、1つのマテリアルをプリムごとの色に対応させる",
    ],
    body=BODY,
    examples=[
        dict(title="例1・2：マテリアルを定義し、ネットワークを作ってバインドする", run=True, py='''
from pxr import Gf, Sdf, Usd, UsdGeom, UsdShade

stage = Usd.Stage.CreateNew("materials_bound.usda")
world = UsdGeom.Xform.Define(stage, "/World")
stage.SetDefaultPrim(world.GetPrim())
cube = UsdGeom.Cube.Define(stage, "/World/Box/Geometry/Cube")

# 例1：Materials スコープの中にマテリアル（まだ空）
UsdGeom.Scope.Define(stage, "/World/Box/Materials")
mat = UsdShade.Material.Define(stage, "/World/Box/Materials/BoxMat")

# 例2：シェーダーを作り、実装名と入力を設定
sh = UsdShade.Shader.Define(stage, mat.GetPath().AppendPath("PreviewSurface"))
sh.CreateIdAttr("UsdPreviewSurface")
sh.CreateInput("diffuseColor", Sdf.ValueTypeNames.Color3f).Set(Gf.Vec3f(0.8, 0.1, 0.1))
sh.CreateInput("roughness", Sdf.ValueTypeNames.Float).Set(0.4)
sh.CreateInput("metallic", Sdf.ValueTypeNames.Float).Set(0.0)

# マテリアルの surface ターミナル ← シェーダーの surface 出力
mat.CreateSurfaceOutput().ConnectToSource(sh.ConnectableAPI(), "surface")

# API スキーマを適用してからバインド
UsdShade.MaterialBindingAPI.Apply(cube.GetPrim()).Bind(mat)
stage.Save()
print(stage.GetRootLayer().ExportToString())
''', usda_title="materials_bound.usda（抜粋）", usda='''
def Cube "Cube" (
    # バインドの前に適用した API スキーマ
    prepend apiSchemas = ["MaterialBindingAPI"]
)
{
    # マテリアルを指すリレーションシップ
    rel material:binding = </World/Box/Materials/BoxMat>
}

def Material "BoxMat"
{
    # ターミナル出力 ← シェーダーの出力へ接続
    token outputs:surface.connect = </World/Box/Materials/BoxMat/PreviewSurface.outputs:surface>

    def Shader "PreviewSurface"
    {
        # 実装名
        uniform token info:id = "UsdPreviewSurface"
        # パラメータは inputs:
        color3f inputs:diffuseColor = (0.8, 0.1, 0.1)
        float inputs:metallic = 0
        float inputs:roughness = 0.4
        # 結果は outputs:
        token outputs:surface
    }
}
'''),
        dict(title="例3：バインディングの継承", run=True, py='''
from pxr import Gf, Sdf, Usd, UsdGeom, UsdShade

stage = Usd.Stage.CreateInMemory()

def preview_mat(path, color):
    m = UsdShade.Material.Define(stage, path)
    s = UsdShade.Shader.Define(stage, f"{path}/PreviewSurface")
    s.CreateIdAttr("UsdPreviewSurface")
    s.CreateInput("diffuseColor", Sdf.ValueTypeNames.Color3f).Set(color)
    m.CreateSurfaceOutput().ConnectToSource(s.ConnectableAPI(), "surface")
    return m

red = preview_mat("/World/Looks/Red", Gf.Vec3f(0.8, 0.1, 0.1))
blue = preview_mat("/World/Looks/Blue", Gf.Vec3f(0.1, 0.2, 0.8))
shelf = UsdGeom.Xform.Define(stage, "/World/Shelf")
boxes = [UsdGeom.Cube.Define(stage, f"/World/Shelf/Box_{i}") for i in range(3)]

# 棚に赤を1回だけバインド、最後の箱だけ青を直接バインド
UsdShade.MaterialBindingAPI.Apply(shelf.GetPrim()).Bind(red)
UsdShade.MaterialBindingAPI.Apply(boxes[2].GetPrim()).Bind(blue)

def report():
    for b in boxes:
        m, rel = UsdShade.MaterialBindingAPI(b.GetPrim()).ComputeBoundMaterial()
        print(f"  {b.GetPath().name} -> {m.GetPath().name} (bound on {rel.GetPrim().GetPath().name})")

print("default:"); report()
# 祖先の強さを strongerThanDescendants に（補足：実行で確認）
rel = UsdShade.MaterialBindingAPI(shelf.GetPrim()).GetDirectBindingRel()
UsdShade.MaterialBindingAPI.SetMaterialBindingStrength(rel, UsdShade.Tokens.strongerThanDescendants)
print("strongerThanDescendants:"); report()
'''),
        dict(title="例4：プリムバーリーダーで色を読む", run=True, py='''
from pxr import Gf, Sdf, Usd, UsdGeom, UsdShade

stage = Usd.Stage.CreateInMemory()
mat = UsdShade.Material.Define(stage, "/World/Looks/PrimvarColor")
surf = UsdShade.Shader.Define(stage, "/World/Looks/PrimvarColor/PreviewSurface")
surf.CreateIdAttr("UsdPreviewSurface")

# primvar を読むシェーダー（varname は primvars: を除いた名前）
reader = UsdShade.Shader.Define(stage, "/World/Looks/PrimvarColor/ColorReader")
reader.CreateIdAttr("UsdPrimvarReader_float3")
reader.CreateInput("varname", Sdf.ValueTypeNames.String).Set("displayColor")
reader.CreateInput("fallback", Sdf.ValueTypeNames.Float3).Set(Gf.Vec3f(1, 1, 1))
result = reader.CreateOutput("result", Sdf.ValueTypeNames.Float3)

# diffuseColor ← reader の result
surf.CreateInput("diffuseColor", Sdf.ValueTypeNames.Color3f).ConnectToSource(result)
mat.CreateSurfaceOutput().ConnectToSource(surf.ConnectableAPI(), "surface")

colors = [Gf.Vec3f(0.8, 0.1, 0.1), Gf.Vec3f(0.1, 0.6, 0.2), None]
for i, c in enumerate(colors):
    box = UsdGeom.Cube.Define(stage, f"/World/Box_{i}")
    if c is not None:
        box.CreateDisplayColorPrimvar().Set([c])
    UsdShade.MaterialBindingAPI.Apply(box.GetPrim()).Bind(mat)
    pv = UsdGeom.PrimvarsAPI(box).FindPrimvarWithInheritance("displayColor")
    src = pv.Get()[0] if pv.HasValue() else reader.GetInput("fallback").Get()
    print(box.GetPath().name, "->", src)
''', note="1つのマテリアルで3つの箱に対応。色を変えたいときはマテリアルではなく、箱の primvar を変えます。"),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>UsdShade.Material.Define</code> / <code>UsdShade.Shader.Define</code></td><td>マテリアル／シェーダーを定義</td></tr>
<tr><td><code>shader.CreateIdAttr("UsdPreviewSurface")</code></td><td>info:id（実装名）</td></tr>
<tr><td><code>shader.CreateInput(name, type)</code> / <code>CreateOutput</code></td><td>inputs: / outputs: を作る</td></tr>
<tr><td><code>input.ConnectToSource(...)</code></td><td>接続を書く</td></tr>
<tr><td><code>material.CreateSurfaceOutput()</code></td><td>ターミナル outputs:surface</td></tr>
<tr><td><code>UsdShade.MaterialBindingAPI.Apply(prim).Bind(mat)</code></td><td>API 適用＋バインド</td></tr>
<tr><td><code>MaterialBindingAPI(prim).ComputeBoundMaterial()</code></td><td>継承も含めて解決されたマテリアル</td></tr>
<tr><td><code>SetMaterialBindingStrength(rel, strength)</code></td><td>strongerThanDescendants などの強さ</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="raw", title="🎨 バインディングの継承と強さ", html=BIND_HTML, js=BIND_JS),
        dict(kind="sorter", title="🔧 PreviewSurface マテリアルを作る手順", top="最初", bottom="最後",
             items=[["Material を Define", "入れ物"], ["Shader を Material の下に Define", "ノード"], ["CreateIdAttr(\"UsdPreviewSurface\")", "実装名"], ["CreateInput で diffuseColor などを Set", "パラメータ"], ["CreateSurfaceOutput().ConnectToSource", "ターミナルへ接続"], ["MaterialBindingAPI.Apply(...).Bind(mat)", "ジオメトリへバインド"]]),
    ],
    cards=[
        ["Material", "マテリアル", "シェーディングネットワークの入れ物。値は自分で持たない。"],
        ["Shader", "シェーダー", "ネットワークのノード。info:id で実装を指定。"],
        ["NodeGraph", "ノードグラフ", "シェーダーをまとめて再利用できるサブネットワーク。"],
        ["UsdPreviewSurface", "UsdPreviewSurface", "最も広く対応した、アプリ間で見た目をそろえる表面シェーダー。"],
        ["Connection", "接続", "入力・出力に書き、値の供給元を指す。.connect。"],
        ["Terminal output", "ターミナル出力", "outputs:surface / displacement など、レンダラーが読む終点。"],
        ["material:binding", "マテリアルバインディング", "ジオメトリ→マテリアルのリレーションシップ。階層を継承。"],
        ["strongerThanDescendants", "子孫より強い", "祖先のバインディングを子孫自身のものより優先させる強さ。"],
        ["Primvar reader", "プリムバーリーダー", "描画中のプリムの primvar を読むシェーダー。"],
    ],
    traps=[
        ("マテリアルは値を持たない", "色や粗さはシェーダーの inputs: に書く。Material は入れ物。"),
        ("接続とバインディングは別物", "シェーダー同士は connection（アトリビュート）、ジオメトリ→マテリアルは material:binding（リレーションシップ）。"),
        ("既定は子孫の直接バインディングが勝つ", "祖先が勝つのは strongerThanDescendants を設定したときだけ。"),
        ("varname に primvars: は付けない", "<code>displayColor</code> と書く（<code>primvars:displayColor</code> ではない）。"),
        ("Bind の前に Apply", "MaterialBindingAPI を適用せずにバインドすると警告。"),
        ("複数のターミナル", "outputs:surface と outputs:mdl:surface のように、1つのマテリアルで複数のシェーディングシステムに対応できる。"),
    ],
    quiz=[
        dict(d="Visualization", en="Which attribute on a shader prim names its implementation, such as UsdPreviewSurface?", ja="シェーダーの実装名（UsdPreviewSurface など）を指定するアトリビュートは？", o=[["inputs:surface", ""], ["material:binding", ""], ["info:id", ""], ["outputs:displacement", ""]], a=2, x="info:id で実装を指定します。"),
        dict(d="Composition", en="A red material is bound on /World/Shelf. /World/Shelf/Box_2 has its own blue binding. With default binding strength, which material does Box_2 resolve to?", ja="Shelf に赤、Box_2 に青を直接バインド。既定の強さで Box_2 は？", o=[["Red, because ancestor bindings always win", "赤（祖先のバインディングが常に勝つ）"], ["Neither; conflicting bindings raise an error", "どちらでもない（衝突はエラー）"], ["Both, blended by the renderer at render time", "両方（レンダラーが混ぜる）"], ["Blue, because its own binding wins by default", "青（既定では自身のバインディングが勝つ）"]], a=3, x="原典 Example 3。祖先を勝たせるには strongerThanDescendants。"),
        dict(d="Visualization", en="An assembly's look must not be overridden part by part. What should you do on the assembly's binding?", ja="アセンブリの見た目を部品ごとに上書きさせたくない。アセンブリのバインディングにどうする？", o=[["Set its bindMaterialAs to strongerThanDescendants", "bindMaterialAs を強い側にする"], ["Deactivate every part under the assembly", "アセンブリ内の部品をすべて非アクティブにする"], ["Move the material definition into a sublayer", "マテリアル定義をサブレイヤーへ移す"], ["Drive the parts' colors with a primvar reader", "プリムバーリーダーで部品ごとの色を決める"]], a=0, x="SetMaterialBindingStrength() で strongerThanDescendants。"),
        dict(d="Data Modeling", en="How is a material's surface terminal wired to a shader?", ja="マテリアルの surface ターミナルはどうやってシェーダーにつながる？", o=[["Through a material:binding relationship", "material:binding リレーションシップ"], ["By connecting to the shader's outputs:surface", "シェーダーの outputs:surface への接続"], ["Through a sublayer that holds the shader prim", "シェーダープリムを含むサブレイヤー"], ["Through customData naming the shader path", "シェーダーのパスを書いた customData"]], a=1, x="ネットワーク内は connection。binding はジオメトリとマテリアルの間。"),
        dict(d="Data Exchange", en="Why is UsdPreviewSurface widely used?", ja="UsdPreviewSurface が広く使われる理由は？", o=[["It is the only shader type USD can store", "USD が保存できる唯一のシェーダー型だから"], ["It renders faster than every other shader type", "ほかのどのシェーダー型より速く描ける"], ["It needs no inputs, so it never breaks", "入力が不要で壊れることがないから"], ["It is a small, specified shader that looks alike", "仕様の決まった小さなシェーダーで、見た目がそろう"]], a=3, x="原典：defined in the UsdPreviewSurface Specification so that content can look consistent across applications."),
        dict(d="Visualization", en="Three boxes share one material whose diffuseColor comes from a UsdPrimvarReader_float3 reading displayColor. Box_2 has no displayColor primvar. What color does it get?", ja="3つの箱が共有するマテリアル。diffuseColor は displayColor を読むリーダーから。Box_2 は primvar なし。色は？", o=[["Black, since the primvar is missing", "黒（プリムバーがないから）"], ["The color authored on Box_0", "Box_0 に書かれた色"], ["The primvar reader's fallback value", "プリムバーリーダーの fallback"], ["Nothing; rendering stops with an error", "何も表示されずエラーで止まる"]], a=2, x="primvar を持たないジオメトリには reader の fallback が使われます。"),
        dict(d="Debugging and Troubleshooting", en="OpenUSD warns that an API schema is missing when a binding is resolved on a prim. What was most likely skipped?", ja="バインディング解決時に API スキーマがないと警告が出た。何を省いた？", o=[["Applying MaterialBindingAPI before binding", "MaterialBindingAPI の適用"], ["Defining the Shader prim under the material", "マテリアルの下の Shader の定義"], ["Setting info:id on the surface shader", "表面シェーダーの info:id の設定"], ["Saving the stage before resolving bindings", "解決前にステージを保存すること"]], a=0, x="原典 Tip：Always apply MaterialBindingAPI before binding."),
        dict(d="Data Exchange", en="How can one material serve renderers that use different shading languages?", ja="1つのマテリアルで異なるシェーディング言語のレンダラーに対応するには？", o=[["Duplicate the whole material for each renderer", "レンダラーごとにマテリアル全体を複製する"], ["Author a terminal per shading system on one material", "1マテリアルにシステム別のターミナル"], ["Switch shading languages with a variant set only", "バリアントセットだけで言語を切り替える"], ["It is impossible; one material, one renderer", "不可能（1マテリアルに1レンダラーだけ）"]], a=1, x="A material can carry terminals for more than one shading system."),
    ],
    summary=[
        "Material はシェーディングネットワークの入れ物。値はシェーダーの inputs: に",
        "Shader は info:id で実装指定（UsdPreviewSurface が代表）",
        "ネットワークは接続でつなぎ、ターミナル出力（outputs:surface など）で終わる",
        "<code>material:binding</code> は階層を継承。既定は自身のバインディングが勝ち、strongerThanDescendants で祖先が勝つ",
        "Bind の前に MaterialBindingAPI を Apply。プリムバーリーダーで1マテリアルを使い回す",
    ],
    new_terms="シェーディングネットワーク（Shading network）／ターミナル出力（Terminal output）／ノードグラフ（NodeGraph）／プリムバーリーダー（Primvar reader）／バインディングの強さ（Binding strength）",
    next="<p>第2部はここまで。次は第3部 <b>3-1 レイヤー（Layers）</b>から、USD の核心である合成（Composition）に入ります。NCP-OUSD で最大比率（23%）のドメインです。</p>",
)
