"""5-1 プリムの合成（What Is Prim Composition?）＋モジュール概要"""

BODY = r"""
<h3>この部（Creating Composition Arcs）の目標</h3>
<p>第5部では、合成アークを1つずつ深く学び、usdview と Python の演習で実際に作って調べます。原典の学習目標は次のとおりです。</p>
<ul>
<li>レイヤーとサブレイヤーでシーンデータを整理する</li>
<li>リファレンスとペイロードでモジュール化された効率的なシーンを作る</li>
<li>適切な<b>カプセル化（encapsulation）</b>を行う</li>
<li>バリアントセットでアセットのバリエーションを作る</li>
<li>inherits と specializes で階層的な関係を作る</li>
<li><b>リロケート（relocates）</b>で、合成で入ってきたプリムを元を編集せずに改名・親替えする</li>
<li>LIVERPS の強さの順序で合成結果を予測・制御する</li>
<li>usdview と Python で複雑な合成をデバッグする</li>
</ul>
<div class="box note"><span class="lbl">演習の準備（原典 Setup）</span>原典の演習は usdview と Python を使い、<code>composition_arcs</code> の演習ファイル（zip）を <code>usd_root/</code> に置いて VS Code から実行します。このテキストでは、同じ内容を usd-core で再現した Python 例を載せています。usdview の手順は「usdview で確かめる」として要点だけ示します。</div>

<h3>プリムはスペックからできている</h3>
<p>プリムは USD の主要な入れ物で、ほかのプリムを含んで並べたり、いろいろなデータを持ったりします。そして<b class="k">プリムはプリムスペック（Prim Spec）とプロパティスペック（Property Spec）から合成</b>されます。</p>
<ul>
<li>スペックは<b>レイヤーに書かれたデータ</b>。同じレイヤーにも、別々のレイヤーにも書ける</li>
<li>スペックは、最終的に合成されたプリムがどうなるべきかという<b>オピニオン（opinion）</b>を持つ（この部では「スペック」を総称してオピニオンと呼ぶ）</li>
<li>オピニオンは、特定のレイヤーのプリムスペック／プロパティスペックに保存された<b>書かれた値</b>。合成で組み合わされる</li>
<li>プロパティは属性かリレーションシップなので、プロパティスペックには<b>属性スペック</b>と<b>リレーションシップスペック</b>がある</li>
<li>スペックは <b><code>Sdf.Spec</code></b> の API で扱い、プリムスペックとプロパティスペックはそれぞれ専用の API（<code>Sdf.PrimSpec</code> / <code>Sdf.PropertySpec</code>）を持つ</li>
</ul>
<figure class="diagram">
<svg viewBox="0 0 340 110" role="img" aria-label="プリムスペック、プロパティスペック、オピニオン">
 <g font-family="monospace" font-size="12.5">
  <text x="20" y="34"><tspan fill="#1d2330">def Sphere </tspan><tspan fill="#76b900" font-weight="700">"Sphere"</tspan><tspan fill="#1d2330"> {</tspan></text>
  <text x="40" y="58"><tspan fill="#1d2330">double </tspan><tspan fill="#1c7ed6" font-weight="700">radius</tspan><tspan fill="#1d2330"> = </tspan><tspan fill="#e8590c" font-weight="700">2</tspan></text>
  <text x="20" y="82" fill="#1d2330">}</text>
 </g>
 <g font-size="11">
  <text x="250" y="30" fill="#4e7a00">← プリムスペック</text>
  <text x="250" y="52" fill="#1c7ed6">← プロパティスペック</text>
  <text x="250" y="70" fill="#e8590c">← オピニオン（値）</text>
 </g>
</svg>
<figcaption>図1　Sphere はプリムスペック、radius はプロパティスペック、その値がオピニオン</figcaption>
</figure>

<h3>それぞれのスペックに何が書かれるか（例で見る）</h3>
<p>一言でいうと、<b>プリムスペック＝「このパスにこういうプリムがある」という記述</b>、<b>プロパティスペック＝「そのプリムのこの属性（または関係）はこうだ」という記述</b>です。どちらも<b>1枚のレイヤーの中の1か所</b>のことです。次の usda で対応を見ます。</p>
<div class="code"><div class="hd usda">asset.usda（弱い層）</div><pre><code>def Sphere "Ball" (            # ┐ プリムスペック：指定子 def・型 Sphere・名前 Ball
    kind = "component"         # │   プリムのメタデータ
)                              # │
{                              # │
    double radius = 1          # │ ← プロパティスペック（属性スペック）：型 double・名前 radius・値 1
    rel material:binding = &lt;/Mat&gt;  # ← プロパティスペック（リレーションシップスペック）：ターゲット /Mat
}                              # ┘</code></pre></div>
<div class="code"><div class="hd usda">shot.usda（強い層。asset.usda をサブレイヤー）</div><pre><code>over "Ball"                    # プリムスペック：指定子 over、型は書かない（上書きだけ）
{
    double radius = 2          # プロパティスペック：radius の値 2 という意見
}</code></pre></div>
<table>
<tr><th>スペック</th><th>書かれる主な情報</th></tr>
<tr><td>プリムスペック</td><td>パス（名前）、指定子（def / over / class）、型（Sphere など）、メタデータ（kind、references、variantSets など）、子プリムとプロパティの名前の一覧</td></tr>
<tr><td>プロパティスペック</td><td>名前、属性なら型（double など）・既定値・時間サンプル・メタデータ（interpolation など）、リレーションシップならターゲットのパス</td></tr>
</table>
<p><b>スペックと合成後のプリムの違い：</b>上の例では、<code>/Ball</code> のプリムスペックが2つ（asset と shot に1つずつ）、<code>radius</code> のプロパティスペックも2つあります。ステージを開くと、これらが強い順に重ねられて、<b>合成後のプリム <code>/Ball</code> が1つ</b>できます。型 Sphere と kind は asset のスペックから、radius は強い shot のスペックから来るので、結果は <code>Sphere</code>・<code>component</code>・<code>radius = 2</code> です（usd-core で実行確認済み）。スペックは<b>各レイヤーの「意見の紙」</b>、プリムは<b>紙を重ねて読んだ結果</b>と考えると区別できます。<code>prim.GetPrimStack()</code> や <code>attr.GetPropertyStack()</code> で、合成後のプリムや属性がどのスペックからできているかを確かめられます。</p>
<h3>レイヤーをなぜ分けるか</h3>
<p>レイヤーは USD が読める1つのドキュメント（ファイルやホストされたリソース）で、プリムとプロパティを<b>疎に（sparse）</b>スペックとして持ちます。</p>
<ul>
<li>プロジェクトには多くのデータの作り手（チーム・ユーザー・部門・サービス・アプリ）がいる。原典はこれを<b>ワークストリーム（workstream）</b>と呼ぶ</li>
<li>各ワークストリームは自分のレイヤーに独立して書き、USD がそれをまとめる＝<b>共同作業と非破壊編集</b>という USD の「超能力」</li>
<li>レイヤーに分けると、<b>遅延読み込み（ペイロード）</b>や<b>インスタンス化</b>などの最適化に向いた構成にもできる</li>
</ul>
"""

CH = dict(
    id="5-1", part=5, title="プリムの合成", title_en="What Is Prim Composition?",
    domains=["comp", "pipe", "dbg"],
    sources=[("Creating Composition Arcs", "creating-composition-arcs/index.html"), ("Module Setup", "creating-composition-arcs/setup.html"), ("What Is Prim Composition?", "creating-composition-arcs/prim-composition.html")],
    learn=[
        "第5部の学習目標と演習の進め方",
        "プリムはプリムスペックとプロパティスペックから合成される",
        "オピニオン＝レイヤーのスペックに書かれた値",
        "ワークストリームごとにレイヤーを分ける理由",
        "<code>Sdf.PrimSpec</code> / <code>Sdf.PropertySpec</code> / <code>prim.GetPrimStack()</code> / <code>attr.GetPropertyStack()</code>",
    ],
    body=BODY,
    examples=[
        dict(title="スペックとオピニオンを Sdf で見る", run=True, py='''
from pxr import Usd, Sdf

# 2つのワークストリームのレイヤー
model = Sdf.Layer.CreateAnonymous("model.usda")
look = Sdf.Layer.CreateAnonymous("look.usda")

# Sdf で直接スペックを書く（Usd を通さない）
sphere = Sdf.CreatePrimInLayer(model, "/Sphere")
sphere.specifier = Sdf.SpecifierDef
sphere.typeName = "Sphere"
radius = Sdf.AttributeSpec(sphere, "radius", Sdf.ValueTypeNames.Double)
radius.default = 2.0

over = Sdf.CreatePrimInLayer(look, "/Sphere")   # 既定は over
color = Sdf.AttributeSpec(over, "primvars:displayColor", Sdf.ValueTypeNames.Color3fArray)
color.default = [(1, 0, 0)]

root = Sdf.Layer.CreateAnonymous("root.usda")
root.subLayerPaths = [look.identifier, model.identifier]
stage = Usd.Stage.Open(root)
prim = stage.GetPrimAtPath("/Sphere")

print("prim stack:", [(s.layer.identifier.split(":")[-1], s.specifier) for s in prim.GetPrimStack()])
print("radius property stack:", [p.layer.identifier.split(":")[-1] for p in prim.GetAttribute("radius").GetPropertyStack()])
print("composed:", prim.GetTypeName(), prim.GetAttribute("radius").Get(),
      prim.GetAttribute("primvars:displayColor").Get())
''', usda_title="model.usda と look.usda", usda='''
# model.usda（形のワークストリーム）
def Sphere "Sphere"
{
    # プロパティスペックとオピニオン
    double radius = 2
}

# look.usda（見た目のワークストリーム）
over "Sphere"
{
    # 同じプリムに別のオピニオンを足す
    color3f[] primvars:displayColor = [(1, 0, 0)]
}
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>Sdf.CreatePrimInLayer(layer, path)</code></td><td>レイヤーにプリムスペックを作る（既定 over）</td></tr>
<tr><td><code>Sdf.AttributeSpec(primSpec, name, type)</code></td><td>属性スペックを作る</td></tr>
<tr><td><code>layer.GetPrimAtPath(path)</code></td><td>Sdf.PrimSpec を取得</td></tr>
<tr><td><code>prim.GetPrimStack()</code></td><td>プリムに寄与するプリムスペック（強い順）</td></tr>
<tr><td><code>attr.GetPropertyStack()</code></td><td>属性に寄与するプロパティスペック（強い順）</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="layers", title="🧱 ワークストリームのレイヤーを重ねる", desc="モデル・ルック・ライティングの3つのワークストリームのレイヤーを ON/OFF して、合成されたプリムを見ます。",
             root="shot.usda の subLayers（強い順）", rootFile="shot.usda", base={},
             overCreates=False,
             layers=[
                 dict(file="lighting.usda", prims={"/World/Key": "DistantLight"}, vals={"/World/Key": {"intensity": "3"}}),
                 dict(file="look.usda", vals={"/World/Sphere": {"displayColor": "red"}}),
                 dict(file="model.usda", prims={"/World": "Xform", "/World/Sphere": "Sphere"}, vals={"/World/Sphere": {"radius": "2"}}),
             ],
             note="look.usda は over だけなので、model.usda を外すと Sphere は定義されなくなります。"),
    ],
    cards=[
        ["Prim Spec", "プリムスペック", "レイヤー上のプリムの記述。"],
        ["Property Spec", "プロパティスペック", "レイヤー上のプロパティの記述（属性／リレーションシップ）。"],
        ["Opinion", "オピニオン", "スペックに書かれた値。合成で組み合わされる。"],
        ["Workstream", "ワークストリーム", "チーム・部門・アプリなど、データの作り手。"],
        ["Sdf.Spec", "Sdf.Spec", "スペックを扱う API の基底。"],
        ["Sparse", "疎（スパース）", "必要なところだけを書く。"],
    ],
    traps=[
        ("プリム＝スペックの合成結果", "Usd.Prim はレイヤーに直接あるものではなく、複数のスペックを合成したもの。"),
        ("Sdf と Usd", "スペック（レイヤー上の生データ）は Sdf、合成結果は Usd。"),
        ("プロパティスペックは2種類", "属性スペックとリレーションシップスペック。"),
        ("レイヤーを分ける理由", "ワークストリームの独立した作業と、ペイロード・インスタンス化などの最適化。"),
    ],
    quiz=[
        dict(d="Composition", en="A composed prim is made of which kinds of specs?", ja="合成されたプリムは何から作られる？", o=[["Only property specs from the root layer", "ルートレイヤーのプロパティスペックだけ"], ["Prim specs and property specs", "プリムスペックとプロパティスペック"], ["Layer specs and stage specs only", "レイヤースペックとステージスペックだけ"], ["Variant specs from every layer only", "全レイヤーのバリアントスペックだけ"]], a=1, x="Prims are composed of prim specs and property specs."),
        dict(d="Composition", en="In 'def Sphere \"Sphere\" { double radius = 2 }', what is the value 2?", ja="def Sphere \"Sphere\" { double radius = 2 } の 2 は？", o=[["A prim spec", "プリムスペック"], ["A property spec", "プロパティスペック"], ["An opinion", "オピニオン"], ["A layer offset", "レイヤーオフセット"]], a=2, x="Sphere はプリムスペック、radius はプロパティスペック、値がオピニオン。"),
        dict(d="Pipeline Development", en="Why do workstreams author into separate layers?", ja="ワークストリームが別々のレイヤーに書く理由は？", o=[["Only to keep each layer file's size small", "各レイヤーファイルを小さくするためだけ"], ["Because USD requires one layer per prim", "USD は1プリム1レイヤーを求めるから"], ["To avoid composition entirely", "合成をまったく使わないため"], ["To work independently, then compose them", "独立に作業し、あとで合成するため"]], a=3, x="collaborative, non-destructive editing."),
        dict(d="Debugging and Troubleshooting", en="Which method lists the attribute specs contributing to an attribute, strongest first?", ja="属性に寄与する属性スペックを強い順に返すメソッドは？", o=[["attr.GetPropertyStack()", ""], ["attr.GetConnections()", ""], ["attr.GetTimeSamples()", ""], ["attr.GetResolveInfo()", ""]], a=0, x="プリムは GetPrimStack、属性は GetPropertyStack。"),
        dict(d="Pipeline Development", en="Which module do you use to read and write raw specs on a layer?", ja="レイヤー上の生のスペックを読み書きするモジュールは？", o=[["Usd", ""], ["UsdGeom", ""], ["Pcp", ""], ["Sdf", ""]], a=3, x="SdfSpec API（Sdf.PrimSpec / Sdf.PropertySpec）。"),
        dict(d="Content Aggregation", en="Besides collaboration, what else does splitting content into layers enable?", ja="共同作業のほか、レイヤーに分けると何ができる？", o=[["Automatic unit conversion between layers", "レイヤー間の単位の自動変換"], ["Optimizations like payloads and instancing", "ペイロードやインスタンス化などの最適化"], ["Shader compilation for each layer", "レイヤーごとのシェーダーのコンパイル"], ["Nothing else beyond collaboration", "コラボレーション以外は何もない"]], a=1, x="原典 When and Why Do You Use Them?"),
        dict(d="Composition", en="Property specs can be either attribute specs or what?", ja="プロパティスペックは属性スペックか、何？", o=[["Relationship specs", "リレーションシップ"], ["Prim specs", "プリムスペック"], ["Variant specs", "バリアントスペック"], ["Pseudo-root specs", "疑似ルートスペック"]], a=0, x="プロパティ＝属性かリレーションシップ。"),
        dict(d="Composition", en="Sdf.CreatePrimInLayer(layer, '/Sphere') creates a prim spec with which specifier by default?", ja="Sdf.CreatePrimInLayer が既定で作るプリムスペックの指定子は？", o=[["def", ""], ["class", ""], ["over", ""], ["None", "なし"]], a=2, x="補足（実行確認済み）：例で look.usda に over が作られる。"),
    ],
    summary=[
        "プリム＝プリムスペック＋プロパティスペックの合成結果",
        "オピニオン＝スペックに書かれた値。レイヤーをまたいで組み合わされる",
        "ワークストリームごとにレイヤーを分けて、独立・非破壊に共同作業",
        "レイヤー分割はペイロードやインスタンス化の最適化にも効く",
        "スペックは Sdf、合成結果は Usd（GetPrimStack / GetPropertyStack）",
    ],
    new_terms="プロパティスペック（Property spec）／ワークストリーム（Workstream）",
    next="<p>第5部の1章目。次は <b>5-2 サブレイヤー（Sublayers）</b>です。</p>",
)
