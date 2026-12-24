"""3-4 リファレンスの基本（Referencing Basics）"""

BODY = r"""
<h3>何に困っていたのか</h3>
<p>部屋に同じ椅子を10脚置きたいとします。椅子のデータを10回コピーして貼ると、ファイルは大きくなり、椅子の形を直したいときは10か所を直すことになります（補足：コピー方式の一般的な問題）。</p>
<p>3-1 のサブレイヤーで椅子のファイルを重ねる手も思いつきますが、サブレイヤーは中身を<b>同じパスのまま</b>重ねるだけです。椅子のファイルの <code>/Chair</code> は、ステージでも <code>/Chair</code> のまま1脚にしかなりません。3回重ねても、同じ1脚を3回定義し直すだけです。</p>
<p>リファレンスは、<b>別ファイルのプリムを、こちらの好きなパスに「つなぎ込む」</b>ことで、この2つを解決します。椅子の実体は1ファイルのままなので、直すのも1か所です。</p>

<h3>全体の流れ：部屋に椅子を2脚置く</h3>
<ol>
<li><code>chair.usda</code> には <code>/Chair</code>（defaultPrim）として椅子が1脚だけ入っている</li>
<li>部屋のファイルで <code>/Room/Chair_1</code> と <code>/Room/Chair_2</code> を作り、どちらにも <code>references = @chair.usda@</code> と書く</li>
<li>USD は、まず chair.usda 側を合成して椅子を組み立て、その中身を <b>/Room/Chair_1 の下と /Room/Chair_2 の下に</b>それぞれ付け替えて入れる（<code>/Chair/Seat</code> は <code>/Room/Chair_1/Seat</code> になる）</li>
<li>最後に、部屋のファイルで Chair_2 にだけ書いた位置などの上書きを重ねる</li>
</ol>
<p>椅子のファイルを直せば、2脚とも次に開いたときに直っています。部屋の側で書いた上書きは、部屋のファイルにしか残りません。</p>

<h3>なぜ参照する側（ローカル）が参照先より強いのか</h3>
<p>アセットは「標準の椅子」で、それを使う側は「この部屋ではこう置く・こう変える」を決める人です。使う側の意見が負けたら、アセットを持ち込んだ後に何も変えられません。だから LIVERPS では L が R より強く、参照先の値は<b>使う側が何も書かなかったときの値</b>として働きます（この理由づけは本書の補足）。</p>

<h3>リファレンスの定義</h3>
<p>リファレンス（Reference）は LIVERPS の <b>R</b> にあたる合成アークです。プリムとその子孫を<b class="k">別のプリムの上に合成</b>できるので、小さなモジュール単位のシーン記述から大きなシーンを組み立てられます。</p>
<ul>
<li><b>外部リファレンス（external reference）</b>：ほかのファイルからデータを接ぎ木（graft）する</li>
<li><b>内部リファレンス（internal reference）</b>：同じ階層のほかの場所からデータを接ぎ木する</li>
</ul>
<p>リファレンスは合成システムの基本で、モジュール化と再利用を可能にします。<b class="k">USD でサブレイヤーの次に重要な合成アーク</b>とされています。</p>

<h3>リファレンスアークの中身</h3>
<figure class="diagram">
<svg viewBox="0 0 340 120" role="img" aria-label="リファレンスはアセットパスとプリムパスからなる">
 <g font-size="11">
  <text x="170" y="22" text-anchor="middle" font-family="monospace" font-size="12.5" fill="#1d2330"><tspan fill="#1c7ed6">@./chair.usda@</tspan><tspan fill="#e8590c">&lt;/Chair&gt;</tspan></text>
  <path d="M70 32 H200" stroke="#1c7ed6" stroke-width="3"/><path d="M205 32 H270" stroke="#e8590c" stroke-width="3"/>
  <text x="135" y="52" text-anchor="middle" fill="#1c7ed6">レイヤーの識別子／パス</text>
  <text x="135" y="68" text-anchor="middle" fill="#5b6475" font-size="10">内部リファレンスなら省略</text>
  <text x="250" y="52" text-anchor="middle" fill="#e8590c">プリムのパス</text>
  <text x="250" y="68" text-anchor="middle" fill="#5b6475" font-size="10">defaultPrim があれば省略可</text>
  <rect x="40" y="84" width="260" height="28" rx="6" fill="#f8f9fa" stroke="#adb5bd"/>
  <text x="170" y="102" text-anchor="middle" fill="#1d2330" font-family="monospace" font-size="10.5">prepend references = @./chair.usda@</text>
 </g>
</svg>
<figcaption>図1　プリムパスを省くと、参照先レイヤーのデフォルトプリム（3-5）が使われる</figcaption>
</figure>

<h3>合成の手順</h3>
<ol>
<li>参照先のプリムの<b>レイヤースタックをまず合成</b>する</li>
<li>その結果のプリムスペックを<b>参照元（destination）のプリムに追加</b>する</li>
<li>参照元のプリムにある<b>上書きやほかの合成アーク</b>を適用する</li>
</ol>
<p>つまり、参照元のローカルなオピニオンは参照先より強くなります（L &gt; R）。</p>

<h3>使いどころ</h3>
<ul>
<li>小さなサブシーンや部品を参照して、大きく複雑なシーンを作る</li>
<li><b>アセットライブラリ</b>：アセット・マテリアル・小道具を多くのシーンで再利用（コピーせずにリンク）</li>
<li>部門や制作工程をまたいだ効率的な共同作業</li>
</ul>
"""

CH = dict(
    id="3-4", part=3, title="リファレンスの基本", title_en="Referencing Basics",
    domains=["comp", "agg", "pipe"],
    sources=[("Referencing Basics", "composition-basics/references.html")],
    learn=[
        "リファレンス（Reference）＝プリムとその子孫を別のプリムに合成するアーク（LIVERPS の R）",
        "外部リファレンスと内部リファレンス",
        "リファレンスの中身：レイヤーのパス＋プリムのパス（省略のルール）",
        "合成の手順（参照先のレイヤースタック → 参照元に追加 → 参照元の上書き）",
        "<code>GetReferences</code> / <code>AddReference</code> / <code>ClearReferences</code>",
    ],
    body=BODY,
    examples=[
        dict(title="例1：リファレンスを追加する", run=True, py='''
from pxr import Usd, UsdGeom, Gf

# 参照される側：Cube を defaultPrim に
stage = Usd.Stage.CreateNew("cube.usda")
cube = UsdGeom.Cube.Define(stage, "/Cube")
stage.SetDefaultPrim(cube.GetPrim())
stage.Save()

# 参照する側
stage = Usd.Stage.CreateNew("shapes.usda")
UsdGeom.Xform.Define(stage, "/World")
UsdGeom.Sphere.Define(stage, "/World/Sphere")
ref = stage.DefinePrim("/World/Cube_Ref")
# プリムパスを省略 → cube.usda の defaultPrim を参照
ref.GetReferences().AddReference("./cube.usda")
# 参照元でのローカルな上書き（位置）
UsdGeom.XformCommonAPI(ref).SetTranslate(Gf.Vec3d(5, 0, 0))
stage.Save()

print("Cube_Ref type:", ref.GetTypeName())
print(stage.GetRootLayer().ExportToString())
''', usda_title="shapes.usda（抜粋）", usda='''
def Xform "World"
{
    def Sphere "Sphere"
    {
    }

    # 型なしで def → 型は参照先（Cube）から来る
    def "Cube_Ref" (
        prepend references = @./cube.usda@
    )
    {
        # 参照元のローカルなオピニオン（L > R）
        double3 xformOp:translate = (5, 0, 0)
        uniform token[] xformOpOrder = ["xformOp:translate"]
    }
}
'''),
        dict(title="例2：外部アセットと内部リファレンス（補足）", run=True, files={"cubebox_a02/cubebox_a02.usd": '#usda 1.0\n(\n    defaultPrim = "cubebox_a02"\n)\ndef Xform "cubebox_a02"\n{\n    def Cube "Geom"\n    {\n        double size = 0.5\n    }\n}\n'}, py='''
from pxr import Usd, UsdGeom, Sdf

stage = Usd.Stage.CreateInMemory()
box = UsdGeom.Xform.Define(stage, "/World/Geometry/Box").GetPrim()
# 外部リファレンス：別フォルダのアセット
box.GetReferences().AddReference("./cubebox_a02/cubebox_a02.usd")
print([str(p.GetPath()) for p in stage.Traverse()])

# 内部リファレンス：同じステージ内の /World/Geometry/Box を複製のように使う
box2 = stage.DefinePrim("/World/Geometry/Box2")
box2.GetReferences().AddInternalReference(Sdf.Path("/World/Geometry/Box"))
print("Box2 children:", [c.GetName() for c in box2.GetChildren()])

# すべてのリファレンスを外す
box2.GetReferences().ClearReferences()
print("after clear:", [c.GetName() for c in box2.GetChildren()])
''', note="<code>AddInternalReference</code> は原典外の補足 API です（内部リファレンスの概念は原典にあり）。"),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>prim.GetReferences()</code></td><td>UsdReferences オブジェクト</td></tr>
<tr><td><code>refs.AddReference(assetPath, primPath)</code></td><td>リファレンスを追加（primPath は省略可）</td></tr>
<tr><td><code>refs.AddInternalReference(primPath)</code></td><td>内部リファレンス（補足）</td></tr>
<tr><td><code>refs.ClearReferences()</code></td><td>すべて外す</td></tr>
<tr><td><code>stage.SetDefaultPrim(prim)</code></td><td>参照時の既定プリムを決める（3-5）</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="layers", title="🪑 リファレンス＋ローカルの上書き", desc="room.usda の Chair_1 は chair.usda を参照しています。ローカルの上書き（color）を外すと、参照先の値が見えます。",
             root="room.usda の Chair_1 に寄与するもの（強い順）", rootFile="room.usda", base={"/Room": "Xform", "/Room/Chair_1": "Xform"},
             overCreates=False,
             layers=[
                 dict(file="room.usda（Local）", vals={"/Room/Chair_1/Seat": {"color": "red"}}),
                 dict(file="chair.usda（Reference）", prims={"/Room/Chair_1/Seat": "Mesh", "/Room/Chair_1/Legs": "Mesh"}, vals={"/Room/Chair_1/Seat": {"color": "blue"}}),
             ],
             note="room.usda（Local）は over なので、参照を外すと Seat 自体がなくなります。"),
    ],
    cards=[
        ["Reference", "リファレンス", "プリムと子孫を別のプリムに合成するアーク。LIVERPS の R。"],
        ["External reference", "外部リファレンス", "ほかのファイルからデータを接ぎ木する。"],
        ["Internal reference", "内部リファレンス", "同じ階層の別の場所から接ぎ木する。"],
        ["Asset path", "アセットパス", "@...@ で書くファイルの場所。"],
        ["Destination prim", "参照元プリム", "リファレンスを書いた側のプリム。"],
        ["Asset library", "アセットライブラリ", "多くのシーンで参照して再利用する部品の集まり。"],
        ["ClearReferences", "ClearReferences", "プリムのリファレンスをすべて外す。"],
    ],
    traps=[
        ("参照元が強い", "参照元のローカルなオピニオン（L）は参照先（R）に勝つ。"),
        ("プリムパスの省略", "プリムパスを省略できるのは、参照先レイヤーに defaultPrim があるとき。"),
        ("内部リファレンスはレイヤーパス省略", "同じレイヤー内を参照するときはレイヤーのパスを省く。"),
        ("2番目に重要なアーク", "原典：リファレンスはサブレイヤーの次に重要な合成アーク。"),
        ("コピーではない", "リファレンスはリンク。参照先を直せば、参照しているすべてに反映される。"),
    ],
    quiz=[
        dict(d="Composition", en="When composing a reference, what does USD do first?", ja="リファレンスを合成するとき、USD が最初にすることは？", o=[["Applies the destination prim's local overrides", "参照元プリムのローカルな上書きを適用する"], ["Composes the referenced prim's own layer stack", "参照先プリムのレイヤースタックを合成する"], ["Flattens the destination layer into one", "参照元のレイヤーを1つにフラット化する"], ["Loads every payload found in the scene", "シーン内の全ペイロードを読み込む"]], a=1, x="参照先のレイヤースタック → 参照元に追加 → 参照元の上書き・アーク。"),
        dict(d="Composition", en="A reference arc omits the prim path: references = @./chair.usda@. What is required for this to work?", ja="プリムパスを省いたリファレンスが動くために必要なのは？", o=[["chair.usda must be binary", "ファイルがバイナリであること"], ["The destination must be a class", "参照元が class"], ["Nothing; USD picks the first prim alphabetically", "不要（アルファベット順で決まる）"], ["chair.usda must define a default prim", "chair.usda の defaultPrim"]], a=3, x="原典：can be omitted if you want to load an entire external layer which has a default prim defined."),
        dict(d="Composition", en="The referenced asset authors color = blue, and the destination prim authors color = red locally. What is the composed color?", ja="参照先は青、参照元のローカルは赤。合成結果は？", o=[["Red", "赤"], ["Blue", "青"], ["Purple", "紫"], ["An error", "エラー"]], a=0, x="L > R。"),
        dict(d="Content Aggregation", en="Which use case best fits references?", ja="リファレンスが最も向いている用途は？", o=[["Storing baked per-frame animation data", "焼き込んだフレームごとのアニメ"], ["Defining stage-wide metadata like upAxis", "upAxis などステージ全体のメタデータ"], ["Reusing library assets across many scenes", "ライブラリのアセットを多くのシーンで再利用"], ["Compressing heavy geometry for delivery", "配布用に重いジオメトリを圧縮"]], a=2, x="アセットライブラリはリファレンスの代表的な用途。"),
        dict(d="Composition", en="What is an internal reference?", ja="内部リファレンスとは？", o=[["A reference to another file in the same folder", "同じフォルダのファイルへの参照"], ["A reference that is stored only in the session layer", "セッションレイヤーにだけ保存された参照"], ["A payload that is always loaded with the stage", "ステージと一緒に常にロードされるペイロード"], ["A reference to a prim in the same layer, no file path", "ファイルパスなしで同じレイヤーのプリムを指す参照"]], a=3, x="外部はほかのファイル、内部は同じ階層から。"),
        dict(d="Pipeline Development", en="Which call removes all references from a prim?", ja="プリムからすべてのリファレンスを外す呼び出しは？", o=[["prim.GetReferences().ClearReferences()", ""], ["prim.ClearReferences(recursive=True)", ""], ["stage.RemovePrim(prim.GetPath())", ""], ["prim.GetReferences().SetActive(False)", ""]], a=0, x="UsdReferences の ClearReferences。"),
        dict(d="Composition", en="According to Learn OpenUSD, references are the second most important composition arc after which arc?", ja="原典によると、リファレンスはどのアークに次いで2番目に重要？", o=[["Payloads", ""], ["Sublayers", ""], ["Inherits", ""], ["Variant sets", ""]], a=1, x="the second most important composition arc in USD, after sublayers."),
        dict(d="Debugging and Troubleshooting", en="A prim was authored as 'def \"Cube_Ref\" (prepend references = @./cube.usda@)' with no type. Its composed type is Cube. Why?", ja="型なしの def \"Cube_Ref\" にリファレンスを付けたら、合成後の型が Cube になった。なぜ？", o=[["USD guesses the type from the prim's name", "プリム名から型を推測するから"], ["A reference always creates a Cube prim by default", "リファレンスは既定で必ず Cube のプリムを作る"], ["The type comes from the referenced spec", "型は参照先のスペックから来る"], ["It is a known composition bug in usd-core", "usd-core の既知の合成バグだから"]], a=2, x="参照元に typeName のオピニオンがないので、参照先のオピニオンが残ります（実行確認済み）。"),
    ],
    summary=[
        "リファレンス＝プリムと子孫を別のプリムに合成する（LIVERPS の R）",
        "外部（ほかのファイル）と内部（同じ階層）",
        "中身はレイヤーのパス＋プリムのパス。defaultPrim があればプリムパス省略可",
        "参照先のレイヤースタックを合成 → 参照元へ追加 → 参照元の上書き（L > R）",
        "<code>GetReferences().AddReference()</code> / <code>ClearReferences()</code>",
    ],
    new_terms="外部リファレンス（External reference）／内部リファレンス（Internal reference）／参照元プリム（Destination prim）／アセットパス（Asset path）",
    next="<p>第3部の4章目。次は <b>3-5 デフォルトプリム（Default Prim）</b>です。</p>",
)
