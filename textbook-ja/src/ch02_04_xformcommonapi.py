"""2-4 XformCommonAPI"""

BODY = r"""
<h3>何に困っていたのか</h3>
<p>USD の Xform は、移動・回転・スケールを<b>好きな順番で好きなだけ</b>積み重ねられます（2-3）。自由な反面、ツールの側から見ると、「位置を (1, 0, 0) にしたい」だけでも、どの op をどう書き換えればよいかが分かりません。</p>
<p>XformCommonAPI は、「移動・ピボット・回転・スケールを1つずつ、決まった順で持つ」という<b>よくある形</b>に限って、簡単に読み書きできるようにする API です。多くの DCC の Transform 欄と同じ形なので、アプリ間で受け渡しやすくなります。ただし、すでに自由な順番で書かれたプリムには使えないことがあります（下の質疑応答や問題も参照）。</p>

<h3>XformCommonAPI とは</h3>
<p><code>XformCommonAPI</code> は、OpenUSD の<b class="k">非適用（non-applied）API スキーマ</b>です。<b>移動・回転・スケール・ピボットを1つずつ</b>持つ、よくある変換の組を読み書きするための API で、<b>多くのツールとのインポート／エクスポートで互換性が高い</b>形になっています。変換のやりとり（interchange）を簡単にするために作られました。</p>

<h3>しくみ</h3>
<p>この API には、特定の時刻での変換を取得・設定するメソッドがあります。たとえば任意のフレーム（タイムコード）での変換ベクトルを取り出せるので、シミュレーションなどで正確に制御できます。</p>

<h3>Xformable の「自由な並び」との違い</h3>
<p>変換を読み書きするもう1つの方法が <code>UsdGeomXformable</code> です。Xformable なプリムは<b>任意の順番・任意の数の変換</b>を持てるので、上級者には柔軟です。たとえば「Planet」プリムに2つの回転を置いて、<b>公転と自転を別々のピボットで</b>制御できます。強力ですが、「時刻 101.0 での位置は？」のような単純な問い合わせが難しくなります。</p>

<figure class="diagram">
<svg viewBox="0 0 340 150" role="img" aria-label="XformCommonAPI の決まった並び">
 <g font-size="10.5">
  <text x="170" y="16" text-anchor="middle" fill="#1d2330" font-weight="700">XformCommonAPI が書く xformOpOrder（決まった順）</text>
  <g font-family="monospace">
   <rect x="6" y="28" width="62" height="40" rx="5" fill="#e7f5ff" stroke="#1c7ed6"/><text x="37" y="45" text-anchor="middle" fill="#1d2330">translate</text><text x="37" y="60" text-anchor="middle" fill="#5b6475" font-size="9">移動</text>
   <rect x="72" y="28" width="62" height="40" rx="5" fill="#fff4e6" stroke="#e8590c"/><text x="103" y="45" text-anchor="middle" fill="#1d2330" font-size="9.5">pivot</text><text x="103" y="60" text-anchor="middle" fill="#5b6475" font-size="9">ピボットへ</text>
   <rect x="138" y="28" width="62" height="40" rx="5" fill="#ebfbee" stroke="#76b900"/><text x="169" y="45" text-anchor="middle" fill="#1d2330" font-size="9.5">rotateXYZ</text><text x="169" y="60" text-anchor="middle" fill="#5b6475" font-size="9">回転</text>
   <rect x="204" y="28" width="62" height="40" rx="5" fill="#f3f0ff" stroke="#7048e8"/><text x="235" y="45" text-anchor="middle" fill="#1d2330">scale</text><text x="235" y="60" text-anchor="middle" fill="#5b6475" font-size="9">スケール</text>
   <rect x="270" y="28" width="64" height="40" rx="5" fill="#fff4e6" stroke="#e8590c"/><text x="302" y="45" text-anchor="middle" fill="#1d2330" font-size="9">!invert!pivot</text><text x="302" y="60" text-anchor="middle" fill="#5b6475" font-size="9">ピボット戻し</text>
  </g>
  <text x="170" y="96" text-anchor="middle" fill="#1d2330">op の種類と順番を限定する → どのツールでも同じ意味</text>
  <text x="170" y="118" text-anchor="middle" fill="#e03131">自由な並び（rotate を2つ等）のプリムには使えない</text>
  <text x="170" y="138" text-anchor="middle" fill="#5b6475">（bool で互換性を確認する）</text>
 </g>
</svg>
<figcaption>図1　XformCommonAPI の op の並び（補足・usd-core で確認した実際の出力）</figcaption>
</figure>

<h3>使い方のポイント</h3>
<ul>
<li>プリムが XformCommonAPI と<b class="k">互換か</b>は、API オブジェクトを<b>真偽値（bool）</b>で評価して確かめる</li>
<li><code>SetTranslate</code> / <code>SetRotate</code>（回転順も指定できる）/ <code>SetScale</code> / <code>SetPivot</code></li>
<li>どんな xformOp の順番でも使える変換行列は <code>UsdGeomXformable::GetLocalTransformation</code> で取れる</li>
<li>scale・rotation・pivot・translation は「アトリビュート」でもあるが、<b class="k">変換値の編集は XformCommonAPI を通すのがよい</b>。新しく変換を設定する出発点として最適</li>
</ul>
<div class="box analogy"><span class="lbl">ねらい（原典の要点）</span>許可する基本操作を<b>限定</b>し、適用する<b>順番を決めておく</b>ことで、システム全体を変えずに個々の部分を調整・適応しやすくする。これが XformCommonAPI の設計思想です。</div>
"""

CH = dict(
    id="2-4", part=2, title="XformCommonAPI", title_en="XformCommonAPI",
    domains=["dx", "model", "pipe"],
    sources=[("XformCommonAPI", "scene-description-blueprints/xformcommonapi.html")],
    learn=[
        "XformCommonAPI＝非適用 API スキーマ。移動・回転・スケール・ピボットを1つずつ",
        "ツール間で互換性の高い変換の交換方法である理由",
        "Xformable の自由な op の並びとの違い（例：Planet の公転と自転）",
        "互換性チェック（bool）と <code>SetTranslate</code> / <code>SetRotate</code> / <code>SetScale</code>",
        "親子の変換の継承の確認",
    ],
    body=BODY,
    examples=[
        dict(title="例1：互換性を確認して変換を設定する", run=True, py='''
from pxr import Usd, UsdGeom

stage = Usd.Stage.CreateInMemory()
prim = UsdGeom.Xform.Define(stage, "/ExamplePrim")

# bool で互換性チェック（walrus 演算子で代入も同時に）
if not (api := UsdGeom.XformCommonAPI(prim)):
    raise Exception("Prim not compatible with XformCommonAPI")

api.SetTranslate((10.0, 20.0, 30.0))
# 回転の順番も指定できる
api.SetRotate((45.0, 0.0, 90.0), UsdGeom.XformCommonAPI.RotationOrderXYZ)
api.SetScale((2.0, 2.0, 2.0))

print(prim.GetXformOpOrderAttr().Get())
# 時刻を指定してまとめて取り出す（補足）
print(api.GetXformVectors(Usd.TimeCode.Default()))
print(stage.GetRootLayer().ExportToString())
''', usda_title="出力", usda='''
def Xform "ExamplePrim"
{
    # 回転（XYZ 順）
    float3 xformOp:rotateXYZ = (45, 0, 90)
    # スケール
    float3 xformOp:scale = (2, 2, 2)
    # 移動
    double3 xformOp:translate = (10, 20, 30)
    # 決まった順番で並ぶ
    uniform token[] xformOpOrder = ["xformOp:translate", "xformOp:rotateXYZ", "xformOp:scale"]
}
'''),
        dict(title="例2：親の変換を子が継承する／しない", run=True, py='''
from pxr import Usd, UsdGeom, Gf

stage = Usd.Stage.CreateNew("xformcommonapi.usda")
world = UsdGeom.Xform.Define(stage, "/World")
parent = UsdGeom.Xform.Define(stage, "/World/Parent_Prim")

# 親：移動・回転・スケール
p = UsdGeom.XformCommonAPI(parent)
p.SetTranslate(Gf.Vec3d(5, 0, 3))
p.SetRotate(Gf.Vec3f(90, 0, 0))
p.SetScale(Gf.Vec3f(3.0, 3.0, 3.0))

# Child_A は Parent_Prim の子 → 親の変換を継承
a = UsdGeom.Cone.Define(stage, "/World/Parent_Prim/Child_A")
UsdGeom.XformCommonAPI(a).SetTranslate(Gf.Vec3d(2, 0, 0))

# Child_B は別の親の子 → Parent_Prim の変換は効かない
UsdGeom.Xform.Define(stage, "/World/Alt_Parent")
b = UsdGeom.Cone.Define(stage, "/World/Alt_Parent/Child_B")
UsdGeom.XformCommonAPI(b).SetTranslate(Gf.Vec3d(2, 0, 0))

t = Usd.TimeCode.Default()
for c in (a, b):
    pos = c.ComputeLocalToWorldTransform(t).ExtractTranslation()
    print(c.GetPath().name, "world position:", pos)
stage.Save()
''', note="同じローカル移動 (2,0,0) でも、Child_A は親のスケール3倍と移動が効いてワールド位置が (11,0,3) になります。"),
        dict(title="補足：互換でないプリム", run=True, py='''
from pxr import Usd, UsdGeom

stage = Usd.Stage.CreateInMemory()
planet = UsdGeom.Xform.Define(stage, "/Planet")
# 公転と自転：rotateZ を2つ（自由な並び）
planet.AddRotateZOp(opSuffix="orbit")
planet.AddTranslateOp()
planet.AddRotateZOp(opSuffix="spin")
print("compatible?", bool(UsdGeom.XformCommonAPI(planet)))
print(planet.GetXformOpOrderAttr().Get())
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>UsdGeom.XformCommonAPI(prim)</code></td><td>API を作る（bool で互換性確認）</td></tr>
<tr><td><code>SetTranslate(v, time)</code></td><td>移動</td></tr>
<tr><td><code>SetRotate(v, rotOrder, time)</code></td><td>回転（回転順を指定可）</td></tr>
<tr><td><code>SetScale(v, time)</code> / <code>SetPivot(v, time)</code></td><td>スケール／ピボット</td></tr>
<tr><td><code>GetXformVectors(time)</code></td><td>移動・回転・スケール・ピボット・回転順をまとめて取得</td></tr>
<tr><td><code>Xformable.GetLocalTransformation()</code></td><td>どんな op 順でも使えるローカル行列</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="choice", title="🛠 XformCommonAPI が使える？",
             prompt="プリムの xformOpOrder を選んでください（補足：実行確認にもとづく）。",
             options=[
                 dict(label="[translate, rotateXYZ, scale]", html="✅ <b>互換</b>：XformCommonAPI の決まった形の部分集合。"),
                 dict(label="[translate, pivot, rotateXYZ, scale, !invert!pivot]", html="✅ <b>互換</b>：XformCommonAPI がそのまま書く形。"),
                 dict(label="[rotateZ:orbit, translate, rotateZ:spin]", html="❌ <b>非互換</b>：回転が2つ。bool で False。Xformable の API で扱う。"),
                 dict(label="（op なし）", html="✅ <b>互換</b>：これから XformCommonAPI で設定できる。"),
             ]),
    ],
    cards=[
        ["XformCommonAPI", "XformCommonAPI", "非適用 API スキーマ。移動・回転・スケール・ピボットを1つずつ扱う。"],
        ["Non-applied API schema", "非適用 API スキーマ", "apiSchemas に書かず、既存プリムを包んで使う API。"],
        ["Pivot", "ピボット", "回転・スケールの中心点。"],
        ["Rotation order", "回転順", "XYZ など、各軸の回転を適用する順番。"],
        ["GetLocalTransformation", "ローカル変換行列", "どんな op 順でも使えるローカル行列を返す。"],
        ["Interchange", "交換・受け渡し", "ツール間でデータをやりとりすること。"],
    ],
    traps=[
        ("XformCommonAPI は non-applied", "Apply しない。apiSchemas にも書かれない。<code>UsdGeom.XformCommonAPI(prim)</code> で包むだけ。"),
        ("互換性は bool で確認", "自由な op 並び（回転2つなど）のプリムでは使えない。API オブジェクトが False になる。"),
        ("変換値の編集は API 経由で", "xformOp もアトリビュートだが、原典は XformCommonAPI 経由の編集を推奨。"),
        ("目的は交換", "多くのツールで互換のある変換の組を扱うための API。"),
    ],
    quiz=[
        dict(d="Data Exchange", en="What is the main purpose of UsdGeom.XformCommonAPI?", ja="XformCommonAPI の主な目的は？", o=[["Supporting any sequence of transform operations at all", "どんな op の並びでも扱えるようにする"], ["Applying rigid-body physics to transform values", "変換に剛体物理を適用するため"], ["Editing one translate, rotate, scale and pivot set", "移動・回転・スケール・ピボット各1つの組を扱う"], ["Baking the transform into the mesh points", "変換をメッシュの頂点に焼き込むため"]], a=2, x="交換（interchange）を簡単にするための API。"),
        dict(d="Customizing USD", en="What kind of schema is XformCommonAPI?", ja="XformCommonAPI はどの種類のスキーマ？", o=[["A non-applied API schema", "非適用 API スキーマ"], ["A concrete IsA schema", "具象 IsA"], ["A multiple-apply API schema", "複数適用 API"], ["An abstract IsA schema", "抽象 IsA"]], a=0, x="原典冒頭：XformCommonAPI is a non-applied API schema."),
        dict(d="Debugging and Troubleshooting", en="UsdGeom.XformCommonAPI(prim) evaluates to False. What is the most likely cause?", ja="XformCommonAPI(prim) が False になる。最も考えられる原因は？", o=[["The prim is a Mesh, which the API rejects", "Mesh なので API が受け付けない"], ["Its xformOpOrder does not fit the API's fixed set", "xformOpOrder が決まった組に合わない"], ["The stage was created in memory, not from a file", "ファイルでなくメモリ上のステージだから"], ["The prim has no child prims to apply the transform to", "変換を適用する子プリムがない"]], a=1, x="Mesh も Xformable なので使えます。非互換なのは自由な op 並び（補足・実行確認済み）。"),
        dict(d="Pipeline Development", en="Which method returns a local transformation matrix that works with any xformOp order?", ja="どんな xformOp の順番でも使えるローカル行列を返すメソッドは？", o=[["UsdGeom.XformCommonAPI.SetRotate", "UsdGeom.XformCommonAPI.SetRotate"], ["Usd.Stage.Flatten on the whole stage", "ステージ全体の Usd.Stage.Flatten()"], ["Sdf.Path.GetParentPath on the prim path", "プリムパスの Sdf.Path.GetParentPath()"], ["UsdGeom.Xformable.GetLocalTransformation", "UsdGeom.Xformable.GetLocalTransformation"]], a=3, x="原典の記述どおり。"),
        dict(d="Data Modeling", en="A 'Planet' prim uses two rotations around different pivots for revolution and rotation. Which API supports this?", ja="Planet に公転と自転の2つの回転を持たせたい。対応するのは？", o=[["UsdGeom.XformCommonAPI with one extra pivot op", "ピボットを1つ足した UsdGeom.XformCommonAPI"], ["UsdGeom.Xformable with an arbitrary op order", "任意の op 並びを持てる UsdGeom.Xformable"], ["UsdGeom.Scope with nested child prims", "子をネストした UsdGeom.Scope"], ["UsdLux with a light-linking collection", "ライトリンクのコレクションを持つ UsdLux"]], a=1, x="自由な並びは Xformable。強力だが単純な問い合わせが難しくなる、というトレードオフ。"),
    ],
    summary=[
        "XformCommonAPI＝非適用 API スキーマ。移動・回転・スケール・ピボットを各1つ",
        "op の種類と順番を限定 → 多くのツールと互換で、交換が簡単",
        "Xformable は自由な並び（柔軟だが問い合わせが複雑）",
        "使う前に bool で互換性チェック。変換値の編集はこの API 経由がよい",
        "どんな順番でも行列は <code>GetLocalTransformation</code>",
    ],
    new_terms="非適用 API スキーマ（Non-applied API schema）／ピボット（Pivot）／回転順（Rotation order）",
    next="<p>第2部の4章目。次は <b>2-5 ライト（Lights / UsdLux）</b>です。</p>",
)
