"""5-3 リファレンス（References）＋演習・FAQ"""

BODY = r"""
<h3>なぜサブレイヤーではだめ？</h3>
<p>シーンに<b>同じプリムを3つ</b>置きたいとします。同じレイヤーを3回サブレイヤーしても、同じ球が<b>同じパスに3回定義される</b>だけです。コピーを別々のパス（兄弟など）に置く方法がサブレイヤーにはありません。</p>
<p>そこで<b>リファレンス（Reference）</b>を使い、1つのレイヤーを複数のプリムに参照します。リファレンスは、あるレイヤーのプリム階層を別のレイヤーのプリムに<b class="k">接ぎ木（graft）</b>するので、モジュール化と再利用に最適です。</p>
<ul>
<li>参照されたプリムは、接ぎ木先の名前空間に合わせて<b>名前が変わり</b>、<b>パスの変換（Path Translation）</b>が行われる</li>
<li>例：Prim.usda の内容を、名前の違う3つのプリムで参照</li>
</ul>
<figure class="diagram">
<svg viewBox="0 0 340 150" role="img" aria-label="リファレンスによる接ぎ木">
 <g font-size="11">
  <rect x="10" y="40" width="100" height="60" rx="8" fill="#ebfbee" stroke="#76b900" stroke-width="2"/>
  <text x="60" y="60" text-anchor="middle" font-weight="700" fill="#1d2330">red_cube.usd</text>
  <text x="60" y="78" text-anchor="middle" fill="#1d2330" font-family="monospace" font-size="10">/World</text>
  <text x="60" y="92" text-anchor="middle" fill="#1d2330" font-family="monospace" font-size="10">  └ Cube</text>
  <g fill="none" stroke="#76b900" stroke-width="1.8"><path d="M110 60 C150 30, 170 25, 200 25"/><path d="M110 70 H200"/><path d="M110 80 C150 110, 170 115, 200 115"/></g>
  <g font-family="monospace" font-size="10" fill="#1d2330">
   <rect x="200" y="12" width="135" height="26" rx="6" fill="#fff" stroke="#adb5bd"/><text x="208" y="29">/World/red_cube_01/Cube</text>
   <rect x="200" y="57" width="135" height="26" rx="6" fill="#fff" stroke="#adb5bd"/><text x="208" y="74">/World/red_cube_02/Cube</text>
   <rect x="200" y="102" width="135" height="26" rx="6" fill="#fff" stroke="#adb5bd"/><text x="208" y="119">/World/blue_cube_02/…</text>
  </g>
  <text x="170" y="145" text-anchor="middle" fill="#5b6475">名前の変更＋パスの変換で、別々の場所に接ぎ木</text>
 </g>
</svg>
<figcaption>図1　サブレイヤーは「インクルード」、リファレンスは「接ぎ木」</figcaption>
</figure>

<h3>いつ・なぜ使う？</h3>
<ul>
<li>主な用途は、小さな単位（<b>アセット</b>）のシーン記述を<b>大きな集まりに組み立てる</b>こと</li>
<li>アセットライブラリを複数の人が並行して作り、モジュールとして組み合わせて大きなシーンを作れる。同じアセットを別のシーンにも再利用でき、作業の重複が減る</li>
<li>例：箱・機械・コンベア・棚などを何度も参照して作る、大きな工場の<b>デジタルツイン</b></li>
<li><b>外部リファレンス</b>（別レイヤーのプリム）が普通だが、<b>内部リファレンス</b>（同じレイヤーのプリム、例：blue_cube_02/03 が blue_cube_01 を参照）は<b>インスタンス化</b>などの目的で便利</li>
</ul>

<h3>演習のポイント</h3>
<ul>
<li>red_cube.usd はすべてのプリムが <code>World</code> の下にまとまっている（カプセル化。5-5 で扱う）</li>
<li>references_simple.usd の参照元に書いたプロパティスペック（位置など）は<b>参照元のレイヤーだけ</b>に効き、red_cube.usd は変わらない（非破壊）</li>
<li>都市の演習：<code>skyscraperA</code> を2回、<code>skyscraperE</code> を1回参照して街区を作る。同僚は各ビルのアセットの作業を続けられる</li>
</ul>
<div class="box tip"><span class="lbl">usdview で確かめる</span>プリムを選んで <b>Layer Stack</b> タブ → 参照先のレイヤー（red_cube.usd）も並ぶ。<b>Composition</b> タブ → そのプリムを作るレイヤーの一覧と、アークの種類 <code>reference</code> が見える。<b>Meta Data</b> タブ → <code>references</code> フィールド。</div>

<h3>FAQ</h3>
<ul>
<li><b>サブレイヤーではなくリファレンスにする理由は？</b> レイヤーの中身と、合成結果で何をしたいか次第。skyscraperA を2回入れたいのにサブレイヤーにすると、2つ目のビルが増えるのではなく<b>上書き</b>になる。<b class="k">サブレイヤーはインクルード、リファレンスは接ぎ木</b></li>
<li><b>なぜ prepend？</b> この層を他と合成したとき、そのリファレンスが<b>弱いサブレイヤーにあるリファレンスより前に</b>入り、より強いオピニオンになる。重ねたときの直感どおりの結果。<code>UsdReferences</code> API の既定。position 引数で変えられるが、必要になることはまれ</li>
</ul>
"""

LIB = {
    "lib/skyscraperA.usd": '#usda 1.0\n(\n    defaultPrim = "skyscraperA"\n)\ndef Xform "skyscraperA" (\n    kind = "component"\n)\n{\n    def Cube "Tower"\n    {\n        double size = 100\n    }\n}\n',
    "lib/skyscraperE.usd": '#usda 1.0\n(\n    defaultPrim = "skyscraperE"\n)\ndef Xform "skyscraperE" (\n    kind = "component"\n)\n{\n    def Cylinder "Tower"\n    {\n        double height = 200\n    }\n}\n',
}

CH = dict(
    id="5-3", part=5, title="リファレンス", title_en="References",
    domains=["comp", "agg", "pipe"],
    sources=[("References and Payloads", "creating-composition-arcs/references-payloads/index.html"), ("What Are References?", "creating-composition-arcs/references-payloads/what-are-references.html"), ("Exercise: Working With References", "creating-composition-arcs/references-payloads/working-with-references.html"), ("References FAQ", "creating-composition-arcs/references-payloads/references-faq.html")],
    learn=[
        "同じ内容を複数置くのにサブレイヤーが使えない理由",
        "リファレンス＝プリム階層の接ぎ木（名前の変更とパスの変換）",
        "外部リファレンスと内部リファレンス（インスタンス化に便利）",
        "演習：ビルを参照して街区を作る",
        "FAQ：インクルードと接ぎ木、なぜ prepend か",
    ],
    body=BODY,
    examples=[
        dict(title="演習：ビルを参照して街区を作る", run=True, files=LIB, py='''
from pxr import Usd, UsdGeom, Gf

stage = Usd.Stage.CreateNew("city.usda")
UsdGeom.SetStageMetersPerUnit(stage, 0.01)
UsdGeom.SetStageUpAxis(stage, UsdGeom.Tokens.y)
UsdGeom.Xform.Define(stage, "/World")
A, E = "./lib/skyscraperA.usd", "./lib/skyscraperE.usd"

# PART ONE：同じアセットを2回参照
s1 = UsdGeom.Xform.Define(stage, "/World/skyscraperA_01")
s1.GetPrim().GetReferences().AddReference(A)
s2 = UsdGeom.Xform.Define(stage, "/World/skyscraperA_02")
s2.GetPrim().GetReferences().AddReference(A)
UsdGeom.XformCommonAPI(s2).SetTranslate(Gf.Vec3d(180, 0, 0))

# PART TWO：別のアセット
s3 = UsdGeom.Xform.Define(stage, "/World/skyscraperE_01")
s3.GetPrim().GetReferences().AddReference(E)
UsdGeom.XformCommonAPI(s3).SetTranslate(Gf.Vec3d(340, 0, 0))
stage.Save()

for p in stage.Traverse():
    print(p.GetPath(), p.GetTypeName())
''', usda_title="city.usda（抜粋）", usda='''
def Xform "World"
{
    def Xform "skyscraperA_01" (
        # prepend＝弱い層のリファレンスより強い
        prepend references = @./lib/skyscraperA.usd@
    )
    {
    }
    def Xform "skyscraperA_02" (
        # 同じアセットを別のパスに接ぎ木
        prepend references = @./lib/skyscraperA.usd@
    )
    {
        # 参照元だけの上書き（元のファイルは不変）
        double3 xformOp:translate = (180, 0, 0)
        uniform token[] xformOpOrder = ["xformOp:translate"]
    }
}
'''),
        dict(title="外部と内部のリファレンス／サブレイヤーとの違い", run=True, files=LIB, py='''
from pxr import Usd, UsdGeom, Sdf

stage = Usd.Stage.CreateInMemory()
UsdGeom.Xform.Define(stage, "/World")
# 外部リファレンス（2つ）
for i in (1, 2):
    stage.DefinePrim(f"/World/red_cube_0{i}").GetReferences().AddReference("./lib/skyscraperA.usd")
# 内部リファレンス：blue_cube_01 を同じレイヤー内で参照
blue = UsdGeom.Cube.Define(stage, "/World/blue_cube_01")
blue.GetDisplayColorAttr().Set([(0, 0, 1)])
for i in (2, 3):
    stage.DefinePrim(f"/World/blue_cube_0{i}").GetReferences().AddInternalReference("/World/blue_cube_01")
print([f"{p.GetName()}:{p.GetTypeName()}" for p in stage.GetPrimAtPath("/World").GetChildren()])

# サブレイヤーでは同じパスに重なるだけ。同じレイヤーを2回入れることもできない
sub = Usd.Stage.CreateInMemory()
sub.GetRootLayer().subLayerPaths = ["./lib/skyscraperA.usd"]
print("as sublayer:", [str(p.GetPath()) for p in sub.Traverse()])
try:
    sub.GetRootLayer().subLayerPaths.append("./lib/skyscraperA.usd")
except Exception as e:
    print("append same sublayer again -> error:", "Duplicate item" in str(e))
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>prim.GetReferences().AddReference(assetPath[, primPath])</code></td><td>外部リファレンス（既定 prepend）</td></tr>
<tr><td><code>prim.GetReferences().AddInternalReference(primPath)</code></td><td>内部リファレンス</td></tr>
<tr><td><code>AddReference(..., position=Usd.ListPositionBackOfAppendList)</code></td><td>位置を変える（まれ）</td></tr>
<tr><td><code>prim.GetMetadata("references")</code></td><td>リスト操作を読む</td></tr>
<tr><td><code>Usd.PrimCompositionQuery(prim)</code></td><td>usdview の Composition タブ相当の情報（補足）</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="choice", title="🧭 サブレイヤーかリファレンスか", desc="やりたいことを選ぶと、どちらのアークが合うかを表示します。",
             prompt="やりたいことは…", start=0,
             options=[
                 dict(label="同じビルを3棟並べる", html="<b>リファレンス</b>：別々のパス（skyscraperA_01、_02…）に接ぎ木できる。サブレイヤーだと同じパスに重なって1棟のまま。"),
                 dict(label="ライティングと形を同じパスで重ねる", html="<b>サブレイヤー</b>：同じ名前空間のまま、部門ごとのレイヤーをインクルードして重ねる。"),
                 dict(label="同じレイヤー内のプリムを使い回す", html="<b>内部リファレンス</b>：レイヤーパスを省いて、同じレイヤーのプリムを参照。インスタンス化などに便利。"),
                 dict(label="アセットライブラリから街を組む", html="<b>リファレンス</b>：小さなアセットを大きな集まりに組み立てる主用途。"),
             ]),
    ],
    cards=[
        ["Reference", "リファレンス", "プリム階層を別のプリムに接ぎ木するアーク。"],
        ["Graft", "接ぎ木", "別のパスにプリム階層を移植すること。"],
        ["Path Translation", "パスの変換", "参照先のパスを参照元の名前空間に写すこと。"],
        ["Internal reference", "内部リファレンス", "同じレイヤーのプリムを参照。インスタンス化に便利。"],
        ["Composition tab", "Composition タブ", "usdview でアークの種類と寄与レイヤーを見るタブ。"],
        ["prepend", "prepend", "弱い層のリファレンスより前（強い）に入れる。API の既定。"],
    ],
    traps=[
        ("インクルード vs 接ぎ木", "サブレイヤーは同じパスに重ねる、リファレンスは別のパスに移植する。"),
        ("参照元の編集は元を変えない", "参照元に書いた位置などは参照元のレイヤーだけ。"),
        ("内部リファレンスの用途", "原典：インスタンス化などの目的で便利。"),
        ("prepend が既定", "UsdReferences API は prepend。position で変えることはまれ。"),
        ("defaultPrim がないと", "プリムパスなしの参照は空になる（3-5）。"),
    ],
    quiz=[
        dict(d="Composition", en="Why can't sublayering the same layer three times create three copies of a sphere?", ja="同じレイヤーを3回サブレイヤーしても球が3つにならないのは？", o=[["Sublayers cannot contain sphere prims", "サブレイヤーは球を持てないから"], ["The copies all land on the same path", "複製がすべて同じパスに重なるから"], ["A layer can sublayer at most two files", "サブレイヤーは2つまでだから"], ["Repeating a sublayer raises an error", "同じサブレイヤーの繰り返しはエラーだから"]], a=1, x="References graft a prim hierarchy onto a prim at a different path."),
        dict(d="Composition", en="What happens to a referenced prim's name and paths?", ja="参照されたプリムの名前とパスはどうなる？", o=[["It is renamed and paths map to the new namespace", "新しい名前空間へパスが変換される"], ["They stay exactly the same as in the asset", "アセット内とまったく同じパスのまま"], ["Only its metadata is copied over to the new prim", "メタデータだけが新しいプリムにコピーされる"], ["Its paths become absolute file paths", "パスが絶対ファイルパスに変わる"]], a=0, x="prim name change and path translations."),
        dict(d="Content Aggregation", en="What is the primary use of references?", ja="リファレンスの主な用途は？", o=[["Deferring the load of heavy data", "重いデータの読み込みを遅らせる"], ["Switching between levels of detail", "詳細度を切り替える"], ["Muting layers temporarily during a review", "レビュー中にレイヤーを一時的にミュートする"], ["Composing assets into larger aggregates", "アセットを大きな集まりに組み立てる"]], a=3, x="遅延読み込みはペイロード。"),
        dict(d="Composition", en="Which is a good reason to use an internal reference?", ja="内部リファレンスを使うよい理由は？", o=[["To load files over the network", "ネットワーク越しにファイルを読むため"], ["To override the sublayers' opinions", "サブレイヤーの値を上書きするため"], ["To reuse a prim from the same layer", "同じレイヤーのプリムを再利用するため"], ["To change the units of a subtree", "サブツリーの単位を変えるため"]], a=2, x="convenient ... such as instancing."),
        dict(d="Debugging and Troubleshooting", en="In usdview, which tab shows the arc type (e.g. reference) for the selected prim?", ja="usdview で選んだプリムのアークの種類（reference など）を示すタブは？", o=[["Composition", ""], ["Meta Data", ""], ["Properties", ""], ["Layer Stack only", "Layer Stack のみ"]], a=0, x="演習の手順 7。"),
        dict(d="Composition", en="Why does the UsdReferences API author 'prepend references' by default?", ja="UsdReferences API が既定で prepend を書く理由は？", o=[["Prepending loads the referenced asset faster", "prepend のほうが参照先を速く読み込めるから"], ["append is not supported for references", "リファレンスでは append が使えないから"], ["So it beats references in weaker sublayers", "弱いサブレイヤーのリファレンスより強くするため"], ["So the reference is loaded lazily", "リファレンスを遅延読み込みするため"]], a=2, x="FAQ: Why prepend?"),
        dict(d="Composition", en="A shot layer sets xformOp:translate on a prim that references skyscraperA.usd. What happens to skyscraperA.usd?", ja="skyscraperA.usd を参照するプリムに translate を書いた。skyscraperA.usd は？", o=[["It is modified to hold the new translate", "新しい translate を持つよう書き換えられる"], ["It is copied next to the shot layer", "ショットのレイヤーの隣にコピーされる"], ["It is muted for as long as the shot stays open", "ショットを開いている間はミュートされる"], ["It is unchanged; the opinion stays in the shot", "変わらない。オピニオンはショット側に残る"]], a=3, x="非破壊。"),
        dict(d="Content Aggregation", en="Two copies of skyscraperA are needed in city.usda. Why add them as references rather than sublayers?", ja="city.usda に skyscraperA を2つ。サブレイヤーでなくリファレンスにする理由は？", o=[["Sublayered files cannot be saved afterwards", "サブレイヤーにしたファイルは保存できない"], ["Sublayers would override rather than add a copy", "サブレイヤーでは2棟目が増えず上書きになる"], ["References are weaker, so they are safer", "リファレンスのほうが弱く安全だから"], ["There is no difference between the two", "両者に違いはない"]], a=1, x="Sublayers are like including, but referencing is like grafting."),
    ],
    summary=[
        "サブレイヤー＝インクルード、リファレンス＝接ぎ木（名前変更＋パス変換）",
        "主用途はアセットを大きなシーンに組み立てること（アセットライブラリ）",
        "外部が普通。内部リファレンスはインスタンス化などに便利",
        "参照元のオピニオンは参照元のレイヤーだけ（非破壊）",
        "prepend が既定：弱い層のリファレンスより強く入る",
    ],
    new_terms="接ぎ木（Graft）／パスの変換（Path Translation）",
    next="<p>第5部の3章目。次は <b>5-4 ペイロード（Payloads）</b>です。</p>",
)
