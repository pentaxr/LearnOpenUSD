"""5-2 サブレイヤー（Sublayers）＋演習・FAQ"""

BODY = r"""
<h3>何に困っていたのか</h3>
<p>1つのショットを、レイアウト担当とライティング担当が同時に仕上げるとします。1つのファイルを共有すると、片方が保存している間はもう片方が待つか、あとで手作業で混ぜることになります（補足：一般的な問題）。サブレイヤーを使うと、担当ごとに別のファイルへ書き、ショットのファイルがそれらを重ねて1つのシーンにします。3-1 で見た「重ねる」しくみを、この章では実際に組み立てます。</p>
<h3>全体の流れ</h3>
<ol>
<li>ショットのファイル（ルートレイヤー）に <code>subLayers = [@lighting.usd@, @layout.usd@]</code> と並べる</li>
<li>ステージを開くと、ルートと並べたファイルが全部読み込まれ、<b>同じパスどうし</b>がそのまま重なる（パスの付け替えはない）</li>
<li>同じ属性が複数のファイルにあれば、リストの前にあるファイル（強い側）の値が勝つ。片方にしかない属性やプリムは、そのまま足される</li>
</ol>
<p>先頭ほど強い理由は、ショットに近い仕上げ工程のファイルを前に置いて、前の工程の結果を上書きできるようにするためと考えると分かりやすいです（補足）。</p>

<h3>サブレイヤーとは</h3>
<p>サブレイヤー（Sublayers）は、<b>オピニオンの強さの順に並んだ USD レイヤーのリスト</b>です（<b class="k">先頭が最も強い</b>）。各レイヤーが重なり合ってオピニオン（スペック）を出します。サブレイヤーとして合成されたレイヤーの中身は、<b>パスの付け替えなし</b>で、そのまま「インクルード」するように取り込まれます。</p>

<h3>いつ・なぜ使う？</h3>
<p>大きなシーンでは、各ワークストリームが自分の小さく扱いやすいサブレイヤーで作業すると楽になります。たとえばライティングとレイアウトを別のサブレイヤーにすれば、レイアウトにアセットが増えてもライティングは変えずに済み、お互いを待たずに作業できます。</p>

<figure class="diagram">
<svg viewBox="0 0 340 170" role="img" aria-label="sublayerA と sublayerB の合成">
 <g font-size="10.5">
  <rect x="5" y="8" width="105" height="70" rx="8" fill="#f8f9fa" stroke="#adb5bd"/>
  <text x="57" y="24" text-anchor="middle" font-weight="700" fill="#1d2330">root</text>
  <text x="12" y="40" fill="#1d2330" font-family="monospace" font-size="9.5">subLayers = [</text>
  <text x="18" y="53" fill="#1c7ed6" font-family="monospace" font-size="9.5">@sublayerB@ 強</text>
  <text x="18" y="66" fill="#76b900" font-family="monospace" font-size="9.5">@sublayerA@ 弱]</text>
  <rect x="118" y="8" width="105" height="70" rx="8" fill="#e7f5ff" stroke="#1c7ed6"/>
  <text x="170" y="24" text-anchor="middle" font-weight="700" fill="#1d2330">sublayerB</text>
  <text x="125" y="42" fill="#1d2330" font-family="monospace" font-size="9.5">def Sphere r=50</text>
  <text x="125" y="58" fill="#1c7ed6" font-family="monospace" font-size="9.5">over Cube size=50</text>
  <rect x="231" y="8" width="105" height="70" rx="8" fill="#ebfbee" stroke="#76b900"/>
  <text x="283" y="24" text-anchor="middle" font-weight="700" fill="#1d2330">sublayerA</text>
  <text x="238" y="42" fill="#1d2330" font-family="monospace" font-size="9.5">def Cube size=100</text>
  <rect x="60" y="96" width="220" height="64" rx="8" fill="#fff" stroke="#1d2330"/>
  <text x="170" y="114" text-anchor="middle" font-weight="700" fill="#1d2330">合成結果</text>
  <text x="170" y="132" text-anchor="middle" fill="#1d2330">Sphere（r=50）＋ Cube</text>
  <text x="170" y="150" text-anchor="middle" fill="#1c7ed6">Cube の size は B の 50（B が強い）</text>
 </g>
</svg>
<figcaption>図1　両方のプリムが合成され、同じ属性は強い sublayerB が勝つ</figcaption>
</figure>

<h3>演習のポイント：なぜ over？</h3>
<p>原典の sublayerA.usda では、<code>World</code> と <code>Geometry</code> が <b>over</b> になっています。sublayerB.usda では Sphere を <b>def</b> し、Cube には <b>over</b> を書いています。</p>
<ul>
<li>over は「override（上書き）」「compose over（上に重ねる）」の略。上書きのオピニオンを入れる<b>中立の入れ物</b></li>
<li>強いレイヤーの over は、弱い側が def でも class でも書けて、値の上書きは効く。ただし同じプリムの<b>合成後の指定子（def / class）は変えない</b></li>
<li>だから sublayerB は Geometry に over で上書きしつつ、その下に Sphere を定義できる</li>
</ul>
<div class="box tip"><span class="lbl">usdview で確かめる</span><code>usdview sublayers_simple.usd</code> を開き、ビューポートの下の <b>Layer Stack</b> タブでプリムを選ぶ。Cube は sublayerB と sublayerA の両方、Sphere は sublayerB だけからオピニオンが来ているのが分かる。ルートを選んで <b>Meta Data</b> タブを見ると <code>subLayers</code> が表示される。</div>

<h3>演習：建物のジオメトリとマテリアルをまとめる</h3>
<p>別々のワークストリームから届いた <code>geometry.usd</code>（建物の形）と <code>shading.usd</code>（マテリアル）を、新しいレイヤーのサブレイヤーとして組み合わせます。サブレイヤーの追加は <b><code>Sdf.Layer</code> の API</b>（<code>subLayerPaths</code>）で行います。<b>最初に append したものが最も強い</b>点に注意。</p>

<h3>FAQ</h3>
<ul>
<li><b>subLayerPaths とは？</b>：<code>Sdf.Layer</code> のプロパティで、そのレイヤーのサブレイヤーのリスト。Python の Sdf API は pythonic（Python らしい書き方）なので、C++ の <code>SetSubLayerPaths</code> や <code>InsertSubLayerPath</code> のようなメソッドを呼ぶ代わりに、<code>layer.subLayerPaths</code> を<b>ふつうの変数のように読み書き</b>する（<code>layer.subLayerPaths.append(...)</code> など）。この「プロパティ」は Python の書き方の用語で、USD のプロパティ（属性・リレーションシップ）とは別の意味（章末の質疑応答コラム）</li>
<li><b>削除は？</b>：<code>root_layer.subLayerPaths.remove("./contents/shading.usd")</code></li>
<li><b>サブレイヤーのサブレイヤーは？</b>：各サブレイヤーを開いて、その <code>subLayerPaths</code> を見ればよい（再帰的に）</li>
</ul>
<div class="box warn"><span class="lbl">補足（4-8 より）</span><code>subLayerPaths</code> は Python のリストに見えて違う：ない項目の <code>remove()</code> は<b>無言で何もしない</b>。パスのタイプミスに気づきにくい。</div>
"""

CH = dict(
    id="5-2", part=5, title="サブレイヤー", title_en="Sublayers",
    domains=["comp", "pipe", "agg"],
    sources=[("Sublayers", "creating-composition-arcs/sublayers/what-are-sublayers.html"), ("Exercise: Working with Sublayers", "creating-composition-arcs/sublayers/working-with-sublayers.html"), ("Sublayers FAQ", "creating-composition-arcs/sublayers/sublayers-faq.html")],
    learn=[
        "サブレイヤー＝強さの順に並んだレイヤーのリスト（先頭が最強）",
        "中身はパスの付け替えなしでインクルードされる",
        "ワークストリームごとのサブレイヤー分割",
        "over が中立の入れ物である理由",
        "<code>Sdf.Layer.subLayerPaths</code> の追加・削除・たどり方",
    ],
    body=BODY,
    examples=[
        dict(title="演習の再現：sublayerA と sublayerB", run=True, files={
            "sublayerA.usda": '#usda 1.0\nover "World"\n{\n    over "Geometry"\n    {\n        def Cube "Cube"\n        {\n            double size = 100\n        }\n    }\n}\n',
            "sublayerB.usda": '#usda 1.0\nover "World"\n{\n    over "Geometry"\n    {\n        def Sphere "Sphere"\n        {\n            double radius = 50\n        }\n        over "Cube"\n        {\n            double size = 50\n        }\n    }\n}\n'}, py='''
from pxr import Usd, UsdGeom, Sdf

stage = Usd.Stage.CreateNew("sublayers_simple.usda")
root = stage.GetRootLayer()
root.subLayerPaths.append("./sublayerB.usda")   # 先に入れた方が強い
root.subLayerPaths.append("./sublayerA.usda")
UsdGeom.Xform.Define(stage, "/World")
UsdGeom.Scope.Define(stage, "/World/Geometry")
stage.Save()

for path in ["/World/Geometry/Cube", "/World/Geometry/Sphere"]:
    prim = stage.GetPrimAtPath(path)
    layers = [s.layer.identifier.split("/")[-1] for s in prim.GetPrimStack()]
    print(path, prim.GetTypeName(), "layer stack:", layers)
print("Cube size:", stage.GetPrimAtPath("/World/Geometry/Cube").GetAttribute("size").Get())
print("specifier of Geometry:", stage.GetPrimAtPath("/World/Geometry").GetSpecifier())
''', usda_title="sublayers_simple.usda", usda='''
#usda 1.0
(
    # 先頭が最も強い
    subLayers = [
        @./sublayerB.usda@,
        @./sublayerA.usda@
    ]
)

# ルートでは World と Geometry を def
def Xform "World"
{
    def Scope "Geometry"
    {
    }
}
'''),
        dict(title="演習：geometry と shading を組み合わせる＋FAQ", run=True, files={
            "contents/geometry.usd": '#usda 1.0\ndef Xform "Building"\n{\n    def Cube "Tower"\n    {\n        double size = 10\n    }\n}\n',
            "contents/shading.usd": '#usda 1.0\n(\n    subLayers = [@./textures.usda@]\n)\nover "Building"\n{\n    over "Tower" (\n        prepend apiSchemas = ["MaterialBindingAPI"]\n    )\n    {\n        rel material:binding = </Looks/Glass>\n    }\n}\ndef Scope "Looks"\n{\n    def Material "Glass"\n    {\n    }\n}\n',
            "contents/textures.usda": '#usda 1.0\n'}, py='''
from pxr import Usd, UsdGeom, Sdf

stage = Usd.Stage.CreateNew("my_skyscraper.usda")
UsdGeom.SetStageMetersPerUnit(stage, UsdGeom.LinearUnits.centimeters)
UsdGeom.SetStageUpAxis(stage, UsdGeom.Tokens.y)

root_layer = stage.GetRootLayer()
root_layer.subLayerPaths.append("./contents/shading.usd")    # 強い
root_layer.subLayerPaths.append("./contents/geometry.usd")   # 弱い
stage.Save()
print("subLayers:", list(root_layer.subLayerPaths))
print("Tower binding:", stage.GetPrimAtPath("/Building/Tower").GetRelationship("material:binding").GetTargets())

# FAQ：サブレイヤーのサブレイヤーをたどる
for p in root_layer.subLayerPaths:
    sub = Sdf.Layer.FindOrOpenRelativeToLayer(root_layer, p)
    print(" ", p, "->", list(sub.subLayerPaths))

# FAQ：削除
root_layer.subLayerPaths.remove("./contents/shading.usd")
print("after remove:", list(root_layer.subLayerPaths))
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>stage.GetRootLayer()</code></td><td>ルートレイヤー（Sdf.Layer）</td></tr>
<tr><td><code>layer.subLayerPaths.append(path)</code></td><td>末尾に追加（＝より弱い）</td></tr>
<tr><td><code>layer.subLayerPaths.insert(0, path)</code></td><td>先頭に追加（＝最強）</td></tr>
<tr><td><code>layer.subLayerPaths.remove(path)</code></td><td>削除（ない項目は無言で無視）</td></tr>
<tr><td><code>Sdf.Layer.FindOrOpenRelativeToLayer(anchor, path)</code></td><td>相対パスのサブレイヤーを開く（補足）</td></tr>
<tr><td><code>stage.GetLayerStack()</code></td><td>ルートレイヤースタック全体</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="layers", title="🧪 sublayerA と sublayerB", desc="原典の例を再現。レイヤーを ON/OFF したり、順序を思い浮かべながら Cube の size を確かめます。",
             root="sublayers_simple.usda の subLayers（強い順）", rootFile="sublayers_simple.usda", base={"/World": "Xform", "/World/Geometry": "Scope"},
             overCreates=False,
             layers=[
                 dict(file="sublayerB.usda", prims={"/World/Geometry/Sphere": "Sphere"}, vals={"/World/Geometry/Sphere": {"radius": "50"}, "/World/Geometry/Cube": {"size": "50"}}),
                 dict(file="sublayerA.usda", prims={"/World/Geometry/Cube": "Cube"}, vals={"/World/Geometry/Cube": {"size": "100"}}),
             ],
             note="sublayerA を外すと Cube は over だけになり、定義されなくなります。"),
    ],
    cards=[
        ["Sublayer", "サブレイヤー", "強さ順のレイヤーのリスト。先頭が最強。"],
        ["subLayerPaths", "subLayerPaths", "Sdf.Layer のサブレイヤーのリスト（プロパティ）。"],
        ["Include", "インクルード", "パスの付け替えなしでそのまま取り込む。"],
        ["over", "over（compose over）", "上書きのための中立の入れ物。指定子を変えない。"],
        ["Layer Stack tab", "Layer Stack タブ", "usdview でプリムに寄与するレイヤーを見るタブ。"],
    ],
    traps=[
        ("先頭が最強", "subLayers の最初が最も強い。append すると弱い側に足される。"),
        ("付け替えなし", "サブレイヤーはパスをそのまま取り込む（リファレンスのような付け替えはない）。"),
        ("over は合成後の指定子を変えない", "over は弱い側が def でも class でも書けて、値の上書きは効く。ただし合成後の指定子は弱い側の def（または class）のまま。over だけしかないと over のままで、Traverse に出ない。"),
        ("リスト編集ではない", "subLayers は prepend / delete できない（4-8）。"),
        ("remove は無言", "ない項目を remove してもエラーにならない。"),
    ],
    quiz=[
        dict(d="Composition", en="subLayers = [@B.usda@, @A.usda@]. Both author Cube.size. Which wins?", ja="subLayers = [B, A]。両方 Cube.size を書く。勝つのは？", o=[["A", ""], ["B", ""], ["The average", "平均"], ["The last one appended", "最後に追加した方"]], a=1, x="先頭が最強。"),
        dict(d="Composition", en="How are a sublayer's contents brought into the destination layer?", ja="サブレイヤーの中身はどう取り込まれる？", o=[["Remapped under a new prim path", "新しいパスへ付け替える"], ["Only the metadata is imported, not prims", "メタデータだけが入り、プリムは入らない"], ["Included as-is without any remapping", "付け替えずにそのまま入る"], ["Loaded lazily like payloads", "ペイロードのように遅延"]], a=2, x="in an include fashion without any remapping."),
        dict(d="Pipeline Development", en="root_layer.subLayerPaths.append('shading.usd') then append('geometry.usd'). Which is stronger?", ja="shading を append し、次に geometry を append。強いのは？", o=[["shading.usd", ""], ["geometry.usd", ""], ["Equal", "同じ"], ["Depends on file size", "サイズ次第"]], a=0, x="The first appended sublayer will have the highest opinion."),
        dict(d="Composition", en="sublayerB (stronger) authors 'over \"Cube\"' and sublayerA authors 'def Cube \"Cube\"'. What is the resolved specifier?", ja="強い B が over Cube、弱い A が def Cube。解決された指定子は？", o=[["over", ""], ["class", ""], ["None", "なし"], ["def", ""]], a=3, x="over does not change the resolved specifier."),
        dict(d="Debugging and Troubleshooting", en="In usdview, how can you see which layers contribute opinions to a selected prim?", ja="usdview で選んだプリムに寄与するレイヤーを見るには？", o=[["The Meta Data tab for the prim", "プリムの Meta Data タブ"], ["Only through the Python interpreter", "Python インタープリターだけ"], ["The Layer Stack tab below the viewport", "下部の Layer Stack タブ"], ["The render settings dialog", "レンダー設定のダイアログ画面"]], a=2, x="演習の手順 3。"),
        dict(d="Pipeline Development", en="How do you remove a sublayer in Python?", ja="Python でサブレイヤーを削除するには？", o=[["root_layer.RemoveSubLayer(path)", ""], ["root_layer.subLayerPaths.remove(path)", ""], ["stage.MuteLayer(path); stage.Save()", ""], ["del root_layer.subLayers[path]", ""]], a=1, x="FAQ。ミュートは削除ではない。"),
        dict(d="Pipeline Development", en="Why is subLayerPaths a property in Python rather than SetSubLayerPaths()?", ja="Python で subLayerPaths が SetSubLayerPaths() でなくプロパティなのは？", o=[["There is no such call anywhere in the C++ API", "C++ API のどこにもその呼び出しがないから"], ["The value is read-only once a layer opens", "レイヤーを開くと読み取り専用になるから"], ["Properties are faster than method calls", "プロパティのほうが呼び出しより速いから"], ["Sdf's Python API is pythonic and uses properties", "Sdf の Python API は代入で読み書きする形だから"]], a=3, x="FAQ。"),
        dict(d="Content Aggregation", en="Lighting and layout teams work on the same shot. What sublayer setup lets them avoid blocking each other?", ja="ライティングとレイアウトが同じショットを作業。お互いを待たないための構成は？", o=[["Each team writes its own sublayer of the shot", "各チームがショットの自分用サブレイヤーに書く"], ["Both teams edit the root layer directly", "両チームがルートレイヤーを直接編集する"], ["Both teams switch one shared variant set", "両チームで1つのバリアントセットを切り替える"], ["Flatten the shot into one layer after every edit", "編集のたびにショットを1レイヤーにフラット化する"]], a=0, x="When and Why Do You Use Them?"),
    ],
    summary=[
        "サブレイヤー＝強さ順のレイヤーのリスト（先頭が最強）",
        "中身はパスの付け替えなしでインクルード",
        "ワークストリームごとに分けて独立作業",
        "over は中立の入れ物。def / class の解決結果を変えない",
        "<code>subLayerPaths.append / insert / remove</code>（最初に append したものが最強）",
    ],
    new_terms="インクルード（Include）",
    next="<p>第5部の2章目。次は <b>5-3 リファレンス（References）</b>です。</p>",
)
