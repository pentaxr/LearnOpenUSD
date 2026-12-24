"""4-5 カスタムプロパティ（Custom Properties）"""

BODY = r"""
<h3>何のためにあるのか</h3>
<p>センサーの温度や、社内の管理番号のように、標準のスキーマにはないデータをプリムに持たせたいことがあります。Unity なら自作のスクリプトにフィールドを足すところです。USD では、スキーマを作らなくても、好きな名前と型のアトリビュートをその場で足せます。これがカスタムプロパティです。手軽な反面、名前の付け方や型を誰も保証しないので、名前空間で整理するなどの工夫が要ります。</p>

<h3>カスタムプロパティとは</h3>
<p>カスタムプロパティ（Custom Properties）は、プリムに追加データを持たせるための<b>ユーザー定義のプロパティ</b>です。あらかじめ決まっていて標準化されたスキーマの属性とは違い、自分の要件に合わせて USD を拡張できます。属性・リレーションシップのどちらも作れますが、数値・文字列・配列などを持て、時間サンプルも使える<b>カスタム属性</b>のほうがよく使われます。</p>

<h3>カスタムスキーマとの比較</h3>
<p>原典はケーキの注文ページでたとえています。</p>
<div class="cols2">
<div class="box note"><span class="lbl">カスタムプロパティ＝自由記述欄</span>「どんなケーキ？」という1つの大きな入力欄。何を書くかは利用者が決める。<b>簡単で、いつでも定義できる</b>。USD に慣れていない、すぐに項目が必要なときに。</div>
<div class="box tip"><span class="lbl">カスタムスキーマ＝専用フォーム</span>種類・アイシング・サイズ・トッピング…と項目が決まったフォーム。<b>関連データのまとまりと標準化</b>が強み。ただし計画が必要で実装に時間がかかる。</div>
</div>

<h3>使いどころ</h3>
<ul>
<li><b>メタデータ的な情報の保存</b>：作者名・作成日・タグなど</li>
<li><b>アニメーションデータ</b>：標準スキーマにない曲線やパラメーター</li>
<li><b>シミュレーションのパラメーター</b>：物理やプロシージャル生成の設定</li>
<li><b>任意のエンドユーザーデータ</b>：実行時に簡単に定義できるので、利用者が自由にデータを足すのに最適</li>
</ul>
<p>製造・製品設計・建築・エンジニアリングなどで、センサーや IoT とつないだデジタルツイン、部品番号・メーカー・ライフサイクルコスト・炭素データを持つモデル（BOM や排出量計算との同期）などに使えます。</p>
<div class="box note"><span class="lbl">原典の推奨</span>プロトタイピングでは、メタデータや <code>customData</code> よりも<b>カスタムプロパティ</b>を勧める。メタデータはプラグインによるスキーマ開発が必要で移植性が低く、<code>customData</code> は合成できる辞書型なので<b>合成のコストが高い</b>。</div>

<h3>名前空間でまとめる</h3>
<p>USD には構造体（struct）型がないので、<b class="k">名前空間の接頭辞</b>で関連するプロパティをまとめるのが標準的な慣習です。入れ子もできます。</p>
<figure class="diagram">
<svg viewBox="0 0 340 110" role="img" aria-label="名前空間の入れ子">
 <g font-size="12" font-family="monospace">
  <text x="20" y="30"><tspan fill="#7048e8" font-weight="700">acme:</tspan><tspan fill="#1c7ed6" font-weight="700">sensor:</tspan><tspan fill="#1d2330">temperature</tspan></text>
  <text x="20" y="52"><tspan fill="#7048e8" font-weight="700">acme:</tspan><tspan fill="#1c7ed6" font-weight="700">sensor:</tspan><tspan fill="#1d2330">humidity</tspan></text>
  <text x="20" y="74"><tspan fill="#7048e8" font-weight="700">acme:</tspan><tspan fill="#1c7ed6" font-weight="700">sensor:</tspan><tspan fill="#1d2330">pressure</tspan></text>
 </g>
 <g font-size="11"><text x="20" y="100" fill="#7048e8">組織（出どころ）</text><text x="140" y="100" fill="#1c7ed6">グループ</text><text x="230" y="100" fill="#1d2330">プロパティ</text></g>
</svg>
<figcaption>図1　organization:group:property の入れ子の名前空間</figcaption>
</figure>
<ul>
<li>自分の組織のカスタムプロパティやスキーマには<b>名前空間を付けるのがよい習慣</b>：名前の衝突を避け、出どころが分かる（NVIDIA は <code>omni:</code>）</li>
<li><code>custom=True</code> は USD の扱いを<b class="k">何も変えない</b>。「既存スキーマの一部ではない」ことを人や開発者に伝えるメタデータ</li>
<li><code>SetDocumentation()</code> で説明を付けると、アプリのツールチップなどで表示できる</li>
</ul>
"""

BOX = {"cubebox_a02/cubebox_a02.usd": '#usda 1.0\n(\n    defaultPrim = "cubebox_a02"\n)\ndef Xform "cubebox_a02"\n{\n    def Cube "Geom"\n    {\n    }\n}\n'}

CH = dict(
    id="4-5", part=4, title="カスタムプロパティ", title_en="Custom Properties",
    domains=["cust", "model", "dx"],
    sources=[("Custom Properties", "beyond-basics/custom-properties.html")],
    learn=[
        "カスタムプロパティ＝ユーザー定義のプロパティ（主にカスタム属性）",
        "カスタムスキーマとの違い（手軽さ vs 標準化）",
        "プロトタイプでは customData より推奨される理由",
        "名前空間 organization:group:property でまとめる",
        "<code>CreateAttribute(..., custom=True)</code> / <code>IsCustom</code> / <code>SetDocumentation</code>",
    ],
    body=BODY,
    examples=[
        dict(title="例1：荷物アセットにカスタム属性を足す", run=True, files=BOX, py='''
from pxr import Usd, UsdGeom, Sdf

stage = Usd.Stage.CreateNew("custom_attributes.usda")
box = UsdGeom.Xform.Define(stage, "/World/Packages/Box").GetPrim()
box.GetReferences().AddReference("./cubebox_a02/cubebox_a02.usd")

# 組織名の名前空間 acme: を付ける
weight = box.CreateAttribute("acme:weight", Sdf.ValueTypeNames.Float, custom=True)
category = box.CreateAttribute("acme:category", Sdf.ValueTypeNames.String, custom=True)
hazard = box.CreateAttribute("acme:hazardous_material", Sdf.ValueTypeNames.Bool, custom=True)
weight.SetDocumentation("The weight of the package in kilograms.")  # 説明

weight.Set(5.5)
category.Set("Cosmetics")
hazard.Set(False)
stage.Save()
print("IsCustom:", weight.IsCustom(), "doc:", weight.GetDocumentation())

# 例2：開き直して値を変える
stage = Usd.Stage.Open("custom_attributes.usda")
w = stage.GetPrimAtPath("/World/Packages/Box").GetAttribute("acme:weight")
w.Set(4.25)
print("Weight of Box:", w.Get())
''', usda_title="custom_attributes.usda（抜粋）", usda='''
def Xform "Box" (
    prepend references = @./cubebox_a02/cubebox_a02.usd@
)
{
    # custom はスキーマ外であることの印
    custom string acme:category = "Cosmetics"
    custom bool acme:hazardous_material = 0
    # doc はドキュメント文字列
    custom float acme:weight = 4.25 (
        doc = "The weight of the package in kilograms."
    )
}
'''),
        dict(title="例3：センサー値を名前空間でまとめる", run=True, py='''
from pxr import Usd, Sdf

stage = Usd.Stage.CreateNew("sensor_data.usda")
sensor = stage.DefinePrim("/EnvironmentSensor", "Xform")

readings = {
    "temperature": (Sdf.ValueTypeNames.Float, 22.5, "Temperature in degrees Celsius"),
    "humidity": (Sdf.ValueTypeNames.Float, 45.0, "Relative humidity (0-100)"),
    "pressure": (Sdf.ValueTypeNames.Float, 101.3, "Pressure in kPa"),
    "timestamp": (Sdf.ValueTypeNames.String, "2025-01-09T14:30:00Z", "ISO 8601 timestamp"),
}
for name, (vtype, value, doc) in readings.items():
    attr = sensor.CreateAttribute(f"acme:sensor:{name}", vtype, custom=True)
    attr.SetDocumentation(doc)
    attr.Set(value)

# 名前空間でまとめて取り出す（補足）
for prop in sensor.GetPropertiesInNamespace("acme:sensor"):
    print(prop.GetName(), "=", prop.Get())
stage.Save()
'''),
        dict(title="補足：custom フラグは扱いを変えない", run=True, py='''
from pxr import Usd, Sdf

stage = Usd.Stage.CreateInMemory()
prim = stage.DefinePrim("/ExamplePrim", "Xform")
a = prim.CreateAttribute("x", Sdf.ValueTypeNames.Float)               # 既定は custom=True
b = prim.CreateAttribute("y", Sdf.ValueTypeNames.Float, custom=False)
a.Set(1.0); b.Set(2.0)
print("x custom:", a.IsCustom(), "y custom:", b.IsCustom(), "values:", a.Get(), b.Get())
print(stage.GetRootLayer().ExportToString())
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>prim.CreateAttribute(name, Sdf.ValueTypeNames.X, custom=True)</code></td><td>カスタム属性を作る</td></tr>
<tr><td><code>attr.IsCustom()</code></td><td>custom の印があるか</td></tr>
<tr><td><code>attr.SetDocumentation(text)</code></td><td>説明（doc メタデータ）</td></tr>
<tr><td><code>prim.GetAttribute(name)</code></td><td>取得</td></tr>
<tr><td><code>prim.GetPropertiesInNamespace("acme:sensor")</code></td><td>名前空間で絞り込む（補足）</td></tr>
<tr><td><code>Sdf.ValueTypeNames</code></td><td>属性の型（Float, String, Bool…）</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="choice", title="🧭 どれを使う？", desc="追加データの置き場所を選ぶと、原典の考え方に沿った向き・不向きを表示します。",
             prompt="データの置き場所は…", start=0,
             options=[
                 dict(label="カスタム属性", html="<b>おすすめ（プロトタイプ・任意データ）</b>：いつでも定義でき、時間サンプルも使える。<code>acme:</code> のように名前空間を付ける。"),
                 dict(label="customData", html="合成できる<b>辞書</b>なので合成のコストが高い。原典はプロトタイプにはカスタムプロパティを推奨。"),
                 dict(label="新しいメタデータ", html="<b>プラグインによるスキーマ開発</b>が必要で移植性が低い（1-9 参照）。"),
                 dict(label="カスタムスキーマ", html="関連データをまとめて<b>標準化</b>したいとき。計画と実装の手間がかかる（Customizing USD の領域）。"),
             ]),
    ],
    cards=[
        ["Custom Property", "カスタムプロパティ", "ユーザー定義のプロパティ。スキーマ外。"],
        ["Custom attribute", "カスタム属性", "最もよく使うカスタムプロパティ。時間サンプル可。"],
        ["custom=True", "custom フラグ", "スキーマ外である印。USD の扱いは変わらない。"],
        ["Namespace prefix", "名前空間の接頭辞", "acme:sensor: のようにまとめる。struct の代わり。"],
        ["SetDocumentation", "SetDocumentation", "属性の説明文。UI のツールチップに使える。"],
        ["omni:", "omni: 名前空間", "NVIDIA が使う名前空間の例。"],
        ["Digital twin", "デジタルツイン", "センサー・IoT とつながった現実の写し。"],
    ],
    traps=[
        ("custom=True は機能を変えない", "情報のための印にすぎない。"),
        ("struct はない", "USD に構造体型はない→名前空間の接頭辞でまとめる。"),
        ("customData より属性", "プロトタイプでは、合成コストの高い customData より カスタム属性を推奨。"),
        ("スキーマとの違い", "プロパティは手軽・いつでも、スキーマはまとまりと標準化。"),
    ],
    quiz=[
        dict(d="Customizing USD", en="What effect does custom=True have when creating an attribute?", ja="属性作成時の custom=True の効果は？", o=[["Nothing for USD; it only marks it non-schema", "何も変わらず、スキーマ外の印になるだけ"], ["It stops the attribute from composing at all", "属性がまったく合成されなくなる"], ["It registers a new schema for the prim", "プリムに新しいスキーマを登録する"], ["It hides the attribute from usdview", "usdview の一覧で属性を隠す"]], a=0, x="Setting custom=True has no impact on the way that OpenUSD treats the attribute."),
        dict(d="Data Exchange", en="How should a struct-like record from another format be represented in USD?", ja="他形式の構造体のようなレコードを USD でどう表す？", o=[["As one string attribute holding JSON", "JSON を入れた string 属性1つ"], ["As a new prim type for every field", "フィールドごとの新しいプリム型"], ["As entries in the prim's customData only", "プリムの customData のエントリだけ"], ["As namespaced attributes (acme:sensor:temp)", "名前空間付き属性（acme:sensor:temp）"]], a=3, x="USD doesn't have a native struct type."),
        dict(d="Customizing USD", en="Why does Learn OpenUSD recommend custom properties over customData for prototyping?", ja="プロトタイプで customData よりカスタムプロパティを勧める理由は？", o=[["customData cannot hold any string values at all", "customData は文字列の値をまったく持てない"], ["customData is deprecated in recent releases", "最近のリリースで非推奨になったから"], ["customData is a composed dictionary that costs more", "customData は合成される辞書で、コストが高いから"], ["Custom properties render faster in Hydra", "カスタムプロパティは Hydra で速く描けるから"]], a=2, x="the latter is more costly for composition because it is a composable dictionary data type."),
        dict(d="Customizing USD", en="What is the main strength of custom schemas compared with custom properties?", ja="カスタムプロパティと比べたカスタムスキーマの強みは？", o=[["They can be defined instantly at runtime", "実行時にその場ですぐ定義できる"], ["Grouping related data and standardizing it", "関連データをまとめて標準化できる"], ["They need no up-front planning at all", "事前の計画がまったく不要"], ["They make namespaces unnecessary", "名前空間がまったく不要になる"]], a=1, x="ケーキの専用フォームのたとえ。"),
        dict(d="Pipeline Development", en="Why prefix custom attributes with an organization namespace like 'acme:'?", ja="カスタム属性に acme: のような組織の名前空間を付ける理由は？", o=[["The usda parser requires a namespace there", "usda パーサーがそこに名前空間を必須とするから"], ["To make the attributes time-sampled", "属性を時間サンプルにするため"], ["To enable instancing of the prim", "プリムのインスタンス化を有効にするため"], ["To avoid name clashes and show the source", "名前の衝突を避け、出どころを示すため"]], a=3, x="NVIDIA は omni: を使う。"),
        dict(d="Data Modeling", en="Which API documents a custom attribute so applications can show it as a tooltip?", ja="カスタム属性に説明を付け、アプリのツールチップに出せるようにする API は？", o=[["attr.SetDocumentation()", ""], ["attr.SetCustomData()", ""], ["attr.SetDisplayName()", ""], ["prim.SetAssetInfo()", ""]], a=0, x="UsdObject::SetDocumentation。"),
        dict(d="Customizing USD", en="Which use case best suits custom properties?", ja="カスタムプロパティが最も向く用途は？", o=[["Defining new composition arcs for a pipeline", "パイプライン用の新しい合成アークを定義する"], ["Letting end users define arbitrary data at runtime", "利用者が実行時に任意のデータを定義する"], ["Replacing Hydra with a custom renderer at runtime", "実行時に Hydra を独自レンダラーへ置き換える"], ["Changing the file format of existing layers", "既存レイヤーのファイル形式を変える"]], a=1, x="custom properties are the best way to allow end users to define arbitrary custom data."),
    ],
    summary=[
        "カスタムプロパティ＝スキーマ外のユーザー定義プロパティ（主に属性）",
        "スキーマ＝標準化、プロパティ＝手軽でいつでも",
        "プロトタイプでは customData・新メタデータよりカスタムプロパティ",
        "organization:group:property の名前空間でまとめる（struct の代わり）",
        "<code>custom=True</code> は印だけ。<code>SetDocumentation</code> で説明",
    ],
    new_terms="名前空間の接頭辞（Namespace prefix）／デジタルツイン（Digital twin）",
    next="<p>第4部の5章目。次は <b>4-6 アセット情報（Asset Info）</b>です。</p>",
)
