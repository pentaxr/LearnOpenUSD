"""4-1 プリムバー（Primvars）"""

BODY = r"""
<h3>何に困っていたのか</h3>
<p>メッシュの頂点ごとの色や UV のように、「場所ごとに違う値」をシェーダーに渡したいことがあります。ふつうのアトリビュートは、プリム全体で値が1つか、配列があっても「どの値がどの頂点・面に対応するか」が決まっていません。Unity なら頂点カラーや UV チャンネル、Blender なら Attribute や UV Map にあたる情報です。</p>
<p>プリムバーは、値に<b>補間の仕方（interpolation）</b>を添えて、「全体で1つ」「面ごと」「頂点ごと」などの対応をはっきりさせた特別な属性です。シェーダーはプリムバーを名前で読み、レンダラーは補間の仕方どおりに面の上へ値を広げます。</p>

<h3>プリムバーとは</h3>
<p>プリムバー（Primvar）は <b>primitive variable</b> の略で、追加の機能を持つ<b class="k">特別な属性</b>です。名前空間 <code>primvars:</code> の下に置かれます（例：<code>primvars:displayColor</code>）。次の3つの課題を解決します。</p>
<ol>
<li><b>ユーザーデータをジオメトリ（Gprim）に結びつけ</b>、レンダリング時にシェーダーから使えるようにする</li>
<li>頂点や面に対応する値を持たせ、サブディビジョンやシェーディングで<b>表面上を補間</b>させる</li>
<li>属性を名前空間の下へ<b>継承</b>させ、共有データを疎に（sparse）書けるようにする</li>
</ol>
<p>例：テクスチャ座標（UV）、頂点カラー、カスタムのデータ。用途は UV の保存、頂点ごとのシェーディング、変形とアニメーションなどです。</p>

<h3>補間（Interpolation）モード</h3>
<p>プリムバーの値がジオメトリのどの要素に対応するかを <code>interpolation</code> メタデータで決めます（原典は Primvar User Guide を参照。下の表は補足）。</p>
<table>
<tr><th>モード</th><th>値の数</th><th>意味</th></tr>
<tr><td><b>constant</b></td><td>1</td><td>ジオメトリ全体で1つ（既定）</td></tr>
<tr><td><b>uniform</b></td><td>面の数</td><td>面ごとに1つ</td></tr>
<tr><td><b>vertex</b></td><td>点の数</td><td>点ごと。サブディビジョンの規則で補間</td></tr>
<tr><td><b>varying</b></td><td>点の数</td><td>点ごと。線形に補間（補足）</td></tr>
<tr><td><b>faceVarying</b></td><td>面頂点の数</td><td>面ごとの頂点ごと。UV の継ぎ目に使う（補足）</td></tr>
</table>

<figure class="diagram">
<svg viewBox="0 0 340 100" role="img" aria-label="constant uniform vertex の違い">
 <defs>
  <linearGradient id="pvg1" x1="0" x2="1"><stop offset="0" stop-color="#1c7ed6"/><stop offset="1" stop-color="#9c36b5"/></linearGradient>
  <linearGradient id="pvg2" x1="0" x2="1"><stop offset="0" stop-color="#9c36b5"/><stop offset="1" stop-color="#e03131"/></linearGradient>
 </defs>
 <g font-size="11" text-anchor="middle">
  <rect x="10" y="10" width="45" height="45" fill="#862e9c"/><rect x="55" y="10" width="45" height="45" fill="#862e9c"/><text x="55" y="75" fill="#1d2330">constant</text><text x="55" y="90" fill="#5b6475" font-size="10">値1個</text>
  <rect x="120" y="10" width="45" height="45" fill="#1c7ed6"/><rect x="165" y="10" width="45" height="45" fill="#e03131"/><text x="165" y="75" fill="#1d2330">uniform</text><text x="165" y="90" fill="#5b6475" font-size="10">面ごと（2個）</text>
  <rect x="230" y="10" width="45" height="45" fill="url(#pvg1)"/><rect x="275" y="10" width="45" height="45" fill="url(#pvg2)"/><text x="275" y="75" fill="#1d2330">vertex</text><text x="275" y="90" fill="#5b6475" font-size="10">点ごと（6個）・補間</text>
 </g>
</svg>
<figcaption>図1　同じ2枚の四角形メッシュに displayColor を3つのモードで設定（原典 Example 1）</figcaption>
</figure>

<h3>インデックス付きプリムバーと継承（補足）</h3>
<ul>
<li><b>インデックス付き（indexed）</b>：値の配列＋ <code>primvars:st:indices</code> で、同じ値を重複させずに参照できる。<code>ComputeFlattened()</code> で展開</li>
<li><b>継承</b>：祖先に書いた <b>constant</b> のプリムバーは子孫に継承される。<code>FindPrimvarsWithInheritance()</code> で取得</li>
</ul>
"""

CH = dict(
    id="4-1", part=4, title="プリムバー", title_en="Primvars",
    domains=["model", "vis", "dx"],
    sources=[("Primvars", "beyond-basics/primvars.html")],
    learn=[
        "プリムバー（Primvar）＝追加機能を持つ特別な属性（primvars: 名前空間）",
        "解決する3つの課題：シェーダーへの受け渡し・表面での補間・名前空間での継承",
        "補間モード constant / uniform / vertex（+ varying / faceVarying）",
        "インデックス付きプリムバーと継承（補足）",
        "<code>UsdGeom.PrimvarsAPI</code> / <code>CreatePrimvar</code> / <code>GetPrimvar</code> / <code>SetInterpolation</code>",
    ],
    body=BODY,
    examples=[
        dict(title="例1：補間モードを変えて displayColor を設定", run=True, py='''
from pxr import Usd, UsdGeom, Gf

stage = Usd.Stage.CreateNew("primvars_displaycolor.usda")
world = UsdGeom.Xform.Define(stage, "/World")
stage.SetDefaultPrim(world.GetPrim())

# 2枚の四角形（6点・2面）
pts = [Gf.Vec3f(-1,0,0), Gf.Vec3f(0,0,0), Gf.Vec3f(0,1,0),
       Gf.Vec3f(-1,1,0), Gf.Vec3f(1,0,0), Gf.Vec3f(1,1,0)]
counts, indices = [4, 4], [0,1,2,3, 1,4,5,2]
blue, purple, red = Gf.Vec3f(0,0,1), Gf.Vec3f(0.5,0,0.5), Gf.Vec3f(1,0,0)
examples = {
    "PerPrim":   (UsdGeom.Tokens.constant, [purple]),
    "PerFace":   (UsdGeom.Tokens.uniform,  [blue, red]),
    "PerVertex": (UsdGeom.Tokens.vertex,   [blue, purple, purple, blue, red, red]),
}
for i, (name, (interp, colors)) in enumerate(examples.items()):
    mesh = UsdGeom.Mesh.Define(stage, f"/World/{name}")
    mesh.CreatePointsAttr(pts)
    mesh.CreateFaceVertexCountsAttr(counts)
    mesh.CreateFaceVertexIndicesAttr(indices)
    UsdGeom.XformCommonAPI(mesh).SetTranslate(Gf.Vec3d(i * 2.5, 0, 0))
    pv = mesh.GetDisplayColorPrimvar()
    pv.SetInterpolation(interp)   # 補間モード
    pv.Set(colors)
    print(name, pv.GetInterpolation(), len(colors), "values")
stage.Save()
''', usda_title="primvars_displaycolor.usda（PerFace 抜粋）", usda='''
def Mesh "PerFace"
{
    # 面ごとに1色（2面なので2つ）
    color3f[] primvars:displayColor = [(0, 0, 1), (1, 0, 0)] (
        # 補間モードは属性のメタデータ
        interpolation = "uniform"
    )
    # 各面の頂点数
    int[] faceVertexCounts = [4, 4]
    # 面を作る点の番号
    int[] faceVertexIndices = [0, 1, 2, 3, 1, 4, 5, 2]
    point3f[] points = [(-1, 0, 0), (0, 0, 0), (0, 1, 0), (-1, 1, 0), (1, 0, 0), (1, 1, 0)]
}
'''),
        dict(title="例2：rest_state と deformation をプリムバーに保存", run=True, py='''
from pxr import Usd, UsdGeom, Sdf, Gf

stage = Usd.Stage.CreateNew("primvars_mesh_deformation.usda")
stage.SetStartTimeCode(1)
stage.SetEndTimeCode(90)
world = UsdGeom.Xform.Define(stage, "/World")
stage.SetDefaultPrim(world.GetPrim())

pts = [Gf.Vec3f(0,0,0), Gf.Vec3f(1,0,0), Gf.Vec3f(1,1,0), Gf.Vec3f(0,1,0)]
plane = UsdGeom.Mesh.Define(stage, "/World/Plane")
plane.CreatePointsAttr(pts)
plane.CreateFaceVertexCountsAttr([4])
plane.CreateFaceVertexIndicesAttr([0, 1, 2, 3])

api = UsdGeom.PrimvarsAPI(plane)
# 頂点ごとのプリムバーを2つ
api.CreatePrimvar("rest_state", Sdf.ValueTypeNames.Float3Array,
                  UsdGeom.Tokens.vertex).Set(pts)
deform = [Gf.Vec3f(0,0,0), Gf.Vec3f(-0.3,0.4,0), Gf.Vec3f(-0.3,0.4,0), Gf.Vec3f(0,0,0)]
api.CreatePrimvar("deformation", Sdf.ValueTypeNames.Float3Array,
                  UsdGeom.Tokens.vertex).Set(deform)

new_pts = [p + o for p, o in zip(pts, api.GetPrimvar("deformation").Get())]
print("new points:", new_pts)
# points を時間サンプルで rest → 変形後へ
plane.GetPointsAttr().Set(pts, Usd.TimeCode(1))
plane.GetPointsAttr().Set(new_pts, Usd.TimeCode(90))
print("points @45:", plane.GetPointsAttr().Get(45)[1])
stage.Save()
'''),
        dict(title="補足：インデックス付きプリムバーと継承", run=True, py='''
from pxr import Usd, UsdGeom, Sdf, Gf

stage = Usd.Stage.CreateInMemory()
world = UsdGeom.Xform.Define(stage, "/World")
mesh = UsdGeom.Mesh.Define(stage, "/World/M")

# 祖先に constant のプリムバー → 子孫が継承
UsdGeom.PrimvarsAPI(world).CreatePrimvar(
    "myColor", Sdf.ValueTypeNames.Color3fArray, UsdGeom.Tokens.constant).Set([Gf.Vec3f(1,0,0)])
api = UsdGeom.PrimvarsAPI(mesh)
print("inherited:", [p.GetName() for p in api.FindPrimvarsWithInheritance()])

# インデックス付き：値2つを4つの面頂点で使い回す
st = api.CreatePrimvar("st", Sdf.ValueTypeNames.TexCoord2fArray, UsdGeom.Tokens.faceVarying)
st.Set([Gf.Vec2f(0,0), Gf.Vec2f(1,0)])
st.SetIndices([0, 1, 1, 0])
print("indexed:", st.IsIndexed(), "flattened:", st.ComputeFlattened())
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>UsdGeom.PrimvarsAPI(prim)</code></td><td>プリムバーを扱う API スキーマ</td></tr>
<tr><td><code>api.CreatePrimvar(name, type, interp)</code></td><td>作成（primvars: は自動で付く）</td></tr>
<tr><td><code>api.GetPrimvar(name)</code></td><td>取得</td></tr>
<tr><td><code>pv.Set()</code> / <code>Get()</code></td><td>値の設定／取得</td></tr>
<tr><td><code>pv.SetInterpolation(tok)</code></td><td>補間モード（UsdGeom.Tokens.constant など）</td></tr>
<tr><td><code>mesh.GetDisplayColorPrimvar()</code></td><td>displayColor のプリムバー</td></tr>
<tr><td><code>pv.SetIndices()</code> / <code>ComputeFlattened()</code></td><td>インデックス付き（補足）</td></tr>
<tr><td><code>api.FindPrimvarsWithInheritance()</code></td><td>継承分も含めて取得（補足）</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="raw", title="🎨 補間モードを切り替える", desc="同じ2面のメッシュで、displayColor の補間モードを切り替えます。必要な値の数も表示します。",
             html="""<div class="chips" id="pvM"><button type="button" data-v="constant">constant</button><button type="button" data-v="uniform">uniform</button><button type="button" data-v="vertex">vertex</button><button type="button" data-v="faceVarying">faceVarying</button></div>
<svg viewBox="0 0 220 120" width="100%" style="max-width:300px;display:block;margin:8px auto" id="pvS" role="img" aria-label="メッシュ"></svg><div class="log" id="pvO"></div>""",
             js="""{const S=document.getElementById('pvS'),O=document.getElementById('pvO');
const P=[[20,100],[110,100],[110,10],[20,10],[200,100],[200,10]];const col=['#1c7ed6','#9c36b5','#9c36b5','#1c7ed6','#e03131','#e03131'];
const g=(id,a,b)=>`<linearGradient id="${id}" x1="0" x2="1"><stop offset="0" stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient>`;
const dots=()=>P.map((p,i)=>`<circle cx="${p[0]}" cy="${p[1]}" r="5" fill="${col[i]}" stroke="#fff"/><text x="${p[0]}" y="${p[1]+(p[1]>50?16:-8)}" font-size="10" text-anchor="middle" fill="#5b6475">${i}</text>`).join('');
const M={constant:['<rect x="20" y="10" width="180" height="90" fill="#862e9c"/>','値 1 個：プリム全体で同じ'],
uniform:['<rect x="20" y="10" width="90" height="90" fill="#1c7ed6"/><rect x="110" y="10" width="90" height="90" fill="#e03131"/>','値 2 個（面の数）：面ごとに1色'],
vertex:['<defs>'+g('a','#1c7ed6','#9c36b5')+g('b','#9c36b5','#e03131')+'</defs><rect x="20" y="10" width="90" height="90" fill="url(#a)"/><rect x="110" y="10" width="90" height="90" fill="url(#b)"/>'+dots(),'値 6 個（点の数）：点の間を補間。共有点（1,2）は1色'],
faceVarying:['<defs>'+g('c','#1c7ed6','#9c36b5')+g('d','#2f9e44','#e03131')+'</defs><rect x="20" y="10" width="90" height="90" fill="url(#c)"/><rect x="110" y="10" width="90" height="90" fill="url(#d)"/>','値 8 個（面頂点の数 4+4）：共有点でも面ごとに別の値＝継ぎ目を作れる（補足）']};
let m='uniform';const d=()=>{document.querySelectorAll('#pvM button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===m));S.innerHTML=M[m][0];O.innerHTML='<b>'+m+'</b>：'+M[m][1]};
document.getElementById('pvM').addEventListener('click',e=>{const b=e.target.closest('button');if(b){m=b.dataset.v;d()}});d();}"""),
    ],
    cards=[
        ["Primvar", "プリムバー（primitive variable）", "補間・継承・シェーダー受け渡しの機能を持つ特別な属性。"],
        ["primvars:", "primvars: 名前空間", "プリムバー属性の名前の接頭辞。"],
        ["Interpolation", "補間", "値がジオメトリのどの要素に対応し、どう補間されるか。"],
        ["constant", "constant", "全体で1つ。既定のモード。"],
        ["uniform", "uniform", "面ごとに1つ。"],
        ["vertex", "vertex", "点ごと。サブディビジョンで補間。"],
        ["faceVarying", "faceVarying", "面頂点ごと。UV の継ぎ目。"],
        ["Indexed primvar", "インデックス付きプリムバー", "値＋indices で重複を減らす。"],
        ["Gprim", "ジオメトリプリム（Gprim）", "描画可能な幾何プリミティブ。"],
    ],
    traps=[
        ("uniform は「一様」ではない", "uniform 補間は面ごとに1値。全体で1値なのは constant。（uniform 変数＝時間変化しない属性とも別物）"),
        ("値の数が合わないと不正", "uniform なら面数、vertex なら点数ぶんの値が必要。"),
        ("継承されるのは constant", "名前空間の下へ継承されるのは constant のプリムバー（補足）。"),
        ("補間はメタデータ", "interpolation は属性のメタデータとして書かれる。"),
        ("displayColor もプリムバー", "primvars:displayColor。GetDisplayColorPrimvar() で取得できる。"),
    ],
    quiz=[
        dict(d="Data Modeling", en="A mesh has 2 faces and 6 points. How many displayColor values are needed with 'uniform' interpolation?", ja="2面・6点のメッシュ。uniform 補間で必要な displayColor の値の数は？", o=[["1", ""], ["6", ""], ["2", ""], ["8", ""]], a=2, x="uniform は面ごとに1つ。"),
        dict(d="Data Modeling", en="Which problem is primvars NOT designed to solve?", ja="プリムバーが解決する課題でないものは？", o=[["Binding user data to gprims for shaders", "シェーダー用にデータを結びつける"], ["Selecting between variants of an asset", "アセットのバリアント切り替え"], ["Interpolating values across a surface", "表面上の補間"], ["Inheriting attributes down namespace", "名前空間で継承"]], a=1, x="バリアント切り替えはバリアントセットの役割。"),
        dict(d="Visualization", en="Which interpolation provides one value for the entire gprim?", ja="ジオメトリ全体に1つの値を与える補間は？", o=[["constant", ""], ["uniform", ""], ["vertex", ""], ["varying", ""]], a=0, x="constant＝1つ。uniform は面ごと。"),
        dict(d="Pipeline Development", en="Which call creates a vertex-interpolated float3[] primvar named 'rest_state'?", ja="vertex 補間の float3[] プリムバー rest_state を作るのは？", o=[["prim.CreateAttribute('primvars:rest_state', Sdf.ValueTypeNames.Float3Array, custom=True)", ""], ["UsdGeom.PrimvarsAPI(prim).GetPrimvar('rest_state').SetInterpolation(UsdGeom.Tokens.vertex)", ""], ["prim.SetMetadata('primvars', {'rest_state': Sdf.ValueTypeNames.Float3Array, 'vertex': True})", ""], ["UsdGeom.PrimvarsAPI(prim).CreatePrimvar('rest_state', Sdf.ValueTypeNames.Float3Array, UsdGeom.Tokens.vertex)", ""]], a=3, x="CreatePrimvar(name, typeName, interpolation)。名前に primvars: が付く。"),
        dict(d="Data Exchange", en="UV coordinates with seams (different values per face at shared points) typically use which interpolation?", ja="継ぎ目のある UV（共有点でも面ごとに違う値）で使う補間は？", o=[["constant (one value for the prim)", "constant（プリムに1つ）"], ["faceVarying (per face-vertex)", "faceVarying（面頂点ごと）"], ["uniform (one value per face)", "uniform（面ごとに1つ）"], ["vertex (one value per point)", "vertex（点ごとに1つ）"]], a=1, x="補足：faceVarying は面頂点ごと。"),
        dict(d="Data Modeling", en="How is interpolation stored for a primvar in usda?", ja="usda で補間はどう保存される？", o=[["As attribute metadata: interpolation = \"uniform\"", "メタデータ interpolation = uniform"], ["As a separate attribute named primvars:x:interp", "primvars:x:interp という別の属性"], ["In the layer header next to the upAxis setting", "レイヤーヘッダー（upAxis の隣に書く）"], ["Only in the schema, so it cannot be authored", "スキーマにだけあり、書くことはできない"]], a=0, x="例1の usda 参照。"),
        dict(d="Debugging and Troubleshooting", en="A constant primvar authored on /World should affect /World/Mesh. Which API returns it from the mesh?", ja="/World の constant プリムバーを /World/Mesh 側から取得する API は？", o=[["GetPrimvars() on the mesh", "メッシュの GetPrimvars()"], ["GetAuthoredPrimvars()", ""], ["FindPrimvarsWithInheritance()", ""], ["GetInheritedPrimvarsOnly()", ""]], a=2, x="補足（実行確認済み）：GetPrimvars は自分のものだけ。"),
        dict(d="Data Modeling", en="What does an indexed primvar store in addition to its values?", ja="インデックス付きプリムバーが値以外に持つものは？", o=[["A relationship to the texture it samples", "参照するテクスチャへのリレーションシップ"], ["A variant set listing each unique value", "固有値ごとに作るバリアントセット"], ["A separate time sample for every index", "インデックスごとに書く時間サンプル"], ["A primvars:<name>:indices int array", "primvars:x:indices の int 配列"]], a=3, x="ComputeFlattened() で展開した配列が得られる。"),
    ],
    summary=[
        "プリムバー＝primvars: 名前空間の特別な属性",
        "シェーダーへの受け渡し・表面での補間・名前空間での継承",
        "constant（1）/ uniform（面）/ vertex（点）/ faceVarying（面頂点）",
        "<code>UsdGeom.PrimvarsAPI(prim).CreatePrimvar(name, type, interp)</code>",
        "インデックス付きと継承（constant）は補足として押さえる",
    ],
    new_terms="補間（Interpolation）／インデックス付きプリムバー（Indexed primvar）／ジオメトリプリム（Gprim）",
    next="<p>第4部の1章目。次は <b>4-2 値の解決（Value Resolution）</b>です。</p>",
)
