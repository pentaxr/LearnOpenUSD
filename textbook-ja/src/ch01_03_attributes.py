"""1-3 プロパティとアトリビュート（Properties / Attributes）"""

BODY = r"""
<h3>何のためにあるのか</h3>
<p>プリムは入れ物にすぎず、球の半径や物の色などの「本当の数字」はアトリビュートに入ります。Unity の Inspector に並ぶ Position や Radius の欄、Blender のプロパティパネルの各項目にあたります。USD のアトリビュートは、そこに<b>型が決まっていること</b>と、<b>時間で変わる値（キーフレーム）も同じ欄に持てること</b>が特徴です。</p>

<h3>プロパティ（Property）＝プリムの「中身のデータ」</h3>
<p>プロパティは、シーン内のプリムの特徴を記述するものです。プリムが持てるプロパティは<b class="k">2種類だけ</b>です。</p>
<figure class="diagram">
<svg viewBox="0 0 340 150" role="img" aria-label="Property は Attribute と Relationship に分かれる">
 <g font-size="11">
  <rect x="110" y="8" width="120" height="30" rx="6" fill="#ebfbee" stroke="#76b900" stroke-width="2"/><text x="170" y="28" text-anchor="middle" font-weight="700" fill="#1d2330">Property</text>
  <path d="M150 38 L80 66 M190 38 L260 66" stroke="#76b900" stroke-width="2"/>
  <rect x="10" y="66" width="150" height="76" rx="8" fill="#e7f5ff" stroke="#1c7ed6"/>
  <text x="85" y="86" text-anchor="middle" font-weight="700" fill="#1d2330">Attribute</text>
  <text x="85" y="104" text-anchor="middle" fill="#1d2330">値を持つ</text><text x="85" y="120" text-anchor="middle" fill="#5b6475">radius = 2</text><text x="85" y="135" text-anchor="middle" fill="#5b6475">見た目・振る舞い</text>
  <rect x="180" y="66" width="150" height="76" rx="8" fill="#fff4e6" stroke="#e8590c"/>
  <text x="255" y="86" text-anchor="middle" font-weight="700" fill="#1d2330">Relationship</text>
  <text x="255" y="104" text-anchor="middle" fill="#1d2330">ほかを指す</text><text x="255" y="120" text-anchor="middle" fill="#5b6475">material:binding</text><text x="255" y="135" text-anchor="middle" fill="#5b6475">→ /Looks/Mat</text>
 </g>
</svg>
<figcaption>図1　プロパティは「値を持つ」アトリビュートと、「ほかを指す」リレーションシップの2種類</figcaption>
</figure>
<p>プリムがシーンを<b>整理し索引をつける</b>役割なのに対して、プロパティは<b class="k">「本当のデータ」</b>を持ちます。この章はアトリビュート、次章はリレーションシップです。</p>

<h3>アトリビュートとは</h3>
<p>アトリビュート（Attribute）は、シーン作りで最もよく使うプロパティです。<b class="k">名前と値の組（name-value pair、key-value pair とも）</b>で、プリムに関するデータを保存します。</p>
<ul>
<li>各アトリビュートは<b class="k">データ型（data type）を1つだけ</b>持つ（数値、文字列、ベクトルなど）。型は一般に <code>Sdf</code> ライブラリで定義される</li>
<li><b>デフォルト値（default value）</b>を持てる</li>
<li>時刻ごとに違う値＝<b>タイムサンプル（time samples）</b>も持てる（1-5 で学ぶ）</li>
<li>1つのアトリビュートで、ジオメトリの頂点・マテリアルの拡散色・物体の質量など、さまざまなものを表せる</li>
</ul>
<table>
<tr><th>よく使うアトリビュート</th><th>意味</th></tr>
<tr><td><b>visibility</b>（可視性）</td><td>シーン内でプリムを表示するかどうか</td></tr>
<tr><td><b>displayColor</b>（表示色）</td><td>ジオメトリに使う表示用の色</td></tr>
<tr><td><b>extent</b>（範囲）</td><td>ジオメトリの境界（バウンディング）</td></tr>
</table>

<h3>アトリビュートはレイヤーに書かれ、合成される</h3>
<p>アトリビュートは USD のレイヤーに書かれ（author）、保存されます。ステージを合成するとき、複数のレイヤーにある値は<b>合成のルール</b>に従って組み合わされます。</p>

<h3>フォールバック値と値の解決（Value Resolution）</h3>
<p>アトリビュートに何も書いていなくても、<code>Get()</code> は値を返すことがあります。これは<b class="k">スキーマが定めたフォールバック値（fallback value）</b>です。たとえば Sphere の radius は何も書かなければ <code>1.0</code>。このとき usda ファイルには radius は現れません。</p>
<figure class="diagram">
<svg viewBox="0 0 340 120" role="img" aria-label="値の解決：書かれた値があればそれ、なければスキーマのフォールバック">
 <g font-size="11">
  <rect x="10" y="10" width="150" height="40" rx="6" fill="#ebfbee" stroke="#76b900"/><text x="85" y="27" text-anchor="middle" fill="#1d2330" font-weight="700">書かれた値（authored）</text><text x="85" y="42" text-anchor="middle" fill="#5b6475">radius = 100</text>
  <rect x="10" y="66" width="150" height="40" rx="6" fill="#f1f3f5" stroke="#adb5bd"/><text x="85" y="83" text-anchor="middle" fill="#1d2330" font-weight="700">フォールバック（schema）</text><text x="85" y="98" text-anchor="middle" fill="#5b6475">radius = 1.0</text>
  <path d="M160 30 H220" stroke="#76b900" stroke-width="2.5"/><path d="M160 86 H190 V30" stroke="#adb5bd" stroke-dasharray="4 3" fill="none"/>
  <rect x="220" y="12" width="110" height="36" rx="8" fill="#e7f5ff" stroke="#1c7ed6"/><text x="275" y="35" text-anchor="middle" fill="#1d2330" font-weight="700">Get() の結果</text>
  <text x="250" y="80" fill="#5b6475">書かれていれば</text><text x="250" y="95" fill="#5b6475">そちらが優先</text>
 </g>
</svg>
<figcaption>図2　Get() は値の解決（value resolution）をして答えを返す（詳しくは 4-2）</figcaption>
</figure>

<h3>Python での扱い方：スキーマ専用 API を優先</h3>
<p>アトリビュートは一般に<b>スキーマ専用の API</b>で扱います。汎用の <code>UsdAttribute</code> API もありますが、スキーマ専用メソッドがあるならそちらが<b class="k">明確で壊れにくい</b>ので推奨されます。</p>
<table>
<tr><th>コード</th><th>返すもの</th></tr>
<tr><td><code>sphere.GetRadiusAttr()</code></td><td><code>Usd.Attribute</code> オブジェクト（<b>値ではない</b>）</td></tr>
<tr><td><code>sphere.GetRadiusAttr().Get()</code></td><td>解決済みの値</td></tr>
<tr><td><code>sphere.GetRadiusAttr().Set(100.0)</code></td><td>値を書き込む（現在の編集先レイヤーへ）</td></tr>
</table>
"""

CH = dict(
    id="1-3", part=1, title="プロパティとアトリビュート", title_en="Properties / Attributes",
    domains=["model", "pipe", "dbg"],
    sources=[("Properties", "stage-setting/properties/index.html"), ("Attributes", "stage-setting/properties/attributes.html")],
    learn=[
        "プロパティ（Property）の2種類：アトリビュート（Attribute）とリレーションシップ（Relationship）",
        "アトリビュート＝名前と値の組。データ型は1つだけ",
        "デフォルト値・タイムサンプル・スキーマのフォールバック値の違い",
        "<code>GetRadiusAttr()</code>（オブジェクト）と <code>.Get()</code>（値）の違い",
        "<code>GetPropertyNames</code> / <code>GetAttributes</code> / <code>Get</code> / <code>Set</code> の使い方",
    ],
    body=BODY,
    examples=[
        dict(title="例1：プリムのプロパティ名を取得する", run=True, py='''
from pxr import Usd, UsdGeom, Gf

stage = Usd.Stage.CreateNew("attributes_ex1.usda")
world = UsdGeom.Xform.Define(stage, "/World")
sphere = UsdGeom.Sphere.Define(stage, "/World/Sphere")
cube = UsdGeom.Cube.Define(stage, "/World/Cube")
# Cube を x 方向に 5 動かす
UsdGeom.XformCommonAPI(cube).SetTranslate(Gf.Vec3d(5, 0, 0))

# プロパティ「名」の一覧（プロパティ本体は GetProperties）
for name in cube.GetPrim().GetPropertyNames():
    print(name)
stage.Save()
''', usda_title="attributes_ex1.usda（Cube 部分）", usda='''
def Cube "Cube"
{
    # SetTranslate で書かれたアトリビュート
    double3 xformOp:translate = (5, 0, 0)
    # 変換の適用順（uniform＝時間で変わらない）
    uniform token[] xformOpOrder = ["xformOp:translate"]
}
''', note="出力には size・extent・visibility・primvars:displayColor など、<b>書いていないスキーマのプロパティ</b>も並びます。usda に現れるのは書いた（authored）ものだけです。"),
        dict(title="例2：アトリビュートの値を取得する（フォールバック）", run=True, py='''
from pxr import Usd, UsdGeom

stage = Usd.Stage.CreateInMemory()
cube = UsdGeom.Cube.Define(stage, "/World/Cube")

# Get*Attr() はアトリビュート「オブジェクト」を返す
size = cube.GetSizeAttr()
print(type(size).__name__, size.GetTypeName())

# 何も書いていないので、スキーマのフォールバック値
print("Size:", size.Get())
print("Extent:", cube.GetExtentAttr().Get())
print("Display Color:", cube.GetDisplayColorAttr().Get())
# 書かれた値があるか？
print("authored?", size.HasAuthoredValue())
''', usda_title="ファイル上の姿", usda='''
#usda 1.0

def "World"
{
    # size も extent も書かれていない
    # → Get() はスキーマのフォールバック値を返す
    def Cube "Cube"
    {
    }
}
''', note="displayColor はフォールバックを持たないため <code>None</code> になります（補足・実行確認済み）。<code>HasAuthoredValue()</code> は原典外の補足 API です。"),
        dict(title="例3：アトリビュートの値を設定する", run=True, py='''
from pxr import Usd, UsdGeom

stage = Usd.Stage.CreateNew("attributes_ex3.usda")
cube = UsdGeom.Cube.Define(stage, "/World/Cube")
size = cube.GetSizeAttr()
extent = cube.GetExtentAttr()
color = cube.GetDisplayColorAttr()

# size と extent を2倍に、表示色を緑に
size.Set(size.Get() * 2)
extent.Set(extent.Get() * 2)
color.Set([(0.0, 1.0, 0.0)])
stage.Save()
print(stage.GetRootLayer().ExportToString())
''', usda_title="attributes_ex3.usda", usda='''
#usda 1.0

def "World"
{
    def Cube "Cube"
    {
        # 型 float3[]（配列）の extent
        float3[] extent = [(-2, -2, -2), (2, 2, 2)]
        # primvars: で始まる表示色（4-1 で学ぶ）
        color3f[] primvars:displayColor = [(0, 1, 0)]
        # 2 倍になった size
        double size = 4
    }
}
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>prim.GetProperties()</code> / <code>GetPropertyNames()</code></td><td>全プロパティ／その名前</td></tr>
<tr><td><code>prim.GetAttributes()</code></td><td>アトリビュートだけ</td></tr>
<tr><td><code>schema.GetXxxAttr()</code></td><td>スキーマ専用のアトリビュート取得（推奨）</td></tr>
<tr><td><code>schema.CreateXxxAttr()</code></td><td>スキーマ専用のアトリビュート作成</td></tr>
<tr><td><code>attr.Get()</code> / <code>attr.Set(v)</code></td><td>値の取得（解決済み）／設定</td></tr>
<tr><td><code>prim.GetAttribute(name)</code></td><td>汎用 API で名前から取得</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="choice", title="🧮 Get() は何を返す？ 値の解決を体験",
             prompt="Sphere の radius の状態を選んでください。",
             options=[
                 dict(label="何も書いていない", html="<code>radius.Get()</code> → <b>1.0</b>（Sphere スキーマのフォールバック）。usda には radius が現れない。<code>HasAuthoredValue()</code> は False。"),
                 dict(label="radius = 100 と書いた", html="<code>radius.Get()</code> → <b>100.0</b>（書かれた値が優先）。usda に <code>double radius = 100</code> が現れる。"),
                 dict(label="GetRadiusAttr() だけ呼んだ", html="返るのは <b>Usd.Attribute オブジェクト</b>で、値ではない。値が欲しければ <code>.Get()</code> まで呼ぶ。"),
                 dict(label="displayColor を何も書かない", html="<code>GetDisplayColorAttr().Get()</code> → <b>None</b>（補足・実行確認済み）。フォールバックのないアトリビュートもある。"),
             ]),
        dict(kind="sorter", title="🧩 usda の1行を読む順番",
             desc="<code>uniform token[] xformOpOrder = [\"xformOp:translate\"]</code> を、左から順に意味で並べてください。",
             top="左（行頭）", bottom="右（行末）",
             items=[["uniform", "変動性：時間で変わらない"], ["token[]", "データ型：token の配列"], ["xformOpOrder", "アトリビュート名"], ["= [\"xformOp:translate\"]", "値"]]),
    ],
    cards=[
        ["Property", "プロパティ", "プリムの特徴を記述するデータ。Attribute と Relationship の2種類。"],
        ["Attribute", "アトリビュート", "名前と値の組。データ型は1つ。最もよく使うプロパティ。"],
        ["Relationship", "リレーションシップ", "ほかのプリムやプロパティを指すプロパティ。"],
        ["Default Value", "デフォルト値", "時刻に依存しない値。"],
        ["Fallback Value", "フォールバック値", "何も書かれていないときにスキーマが返す値。"],
        ["Value Resolution", "値の解決", "複数の候補から最終的な値を決める処理。"],
        ["Authored", "オーサリングされた（書かれた）", "レイヤーに明示的に書かれていること。"],
        ["Extent", "エクステント（範囲）", "ジオメトリの境界ボックス。"],
    ],
    traps=[
        ("Get*Attr() は値ではない", "<code>GetRadiusAttr()</code> は <code>Usd.Attribute</code> を返す。値は <code>.Get()</code>。"),
        ("usda に出ない＝値がない、ではない", "書いていないアトリビュートも Get() でスキーマのフォールバック値を返す。usda に出るのは authored な値だけ。"),
        ("データ型は1つ", "1つのアトリビュートが複数の型を持つことはない。"),
        ("推奨はスキーマ専用 API", "汎用の UsdAttribute API より、スキーマ専用メソッドのほうが明確で壊れにくい（原典）。"),
    ],
    quiz=[
        dict(d="Data Modeling", en="What are the two kinds of properties a prim can have?", ja="プリムが持てるプロパティの2種類は？", o=[["Attributes and relationships", "アトリビュートとリレーションシップ"], ["Attributes and metadata", "アトリビュートとメタデータ"], ["Relationships and variants", "リレーションシップとバリアント"], ["Primvars and xformOps", "primvar と xformOp"]], a=0, x="プロパティは attribute と relationship の2種類。メタデータはプロパティではありません（1-9）。"),
        dict(d="Pipeline Development", en="What does sphere.GetRadiusAttr() return?", ja="sphere.GetRadiusAttr() が返すのは？", o=[["The radius value itself as a plain Python float", "半径の数値そのもの（Python の float）"], ["A Usd.Attribute; call Get() to read the value", "Usd.Attribute（値は Get() で読む）"], ["Only the opinion authored in the root layer", "ルートレイヤーに書かれた値だけ"], ["None when the radius has not been authored", "未記述なら None"]], a=1, x="Get*Attr() はアトリビュートのオブジェクト。値は .Get()。"),
        dict(d="Debugging and Troubleshooting", en="A Sphere prim has no authored radius, yet radius.Get() returns 1.0 and the .usda file shows no radius. Why?", ja="radius を書いていないのに Get() が 1.0 を返し、usda にも radius がない。なぜ？", o=[["The layer is corrupted and hides the authored value", "レイヤーが壊れて値が隠れている"], ["USD caches the last radius used during the session", "セッション中に使った最後の値をキャッシュしている"], ["Value resolution falls back to the schema's fallback value", "値の解決でスキーマのフォールバック値が使われる"], ["The session layer stores a hidden radius opinion for it", "セッションレイヤーに隠れた半径の値がある"]], a=2, x="authored な値がないとき、Get() はスキーマのフォールバック値を返します。"),
        dict(d="Data Modeling", en="How many data types can a single attribute have?", ja="1つのアトリビュートが持てるデータ型はいくつ？", o=[["One per layer that authors an opinion for it", "値を書くレイヤーごとに1つ"], ["One per time sample, so types may change over time", "タイムサンプルごとに1つ（時間で変わる）"], ["Any number, chosen by whoever reads the value", "いくつでも（読む側が選ぶ）"], ["Exactly one, defined when the attribute is created", "ちょうど1つ（作成時に決まる）"]], a=3, x="原典：Any given attribute has a single, defined data type."),
        dict(d="Pipeline Development", en="Why does Learn OpenUSD recommend schema-specific methods (e.g., GetRadiusAttr) over the generic UsdAttribute API?", ja="汎用 API より GetRadiusAttr などスキーマ専用メソッドが推奨される理由は？", o=[["They are clearer and less brittle", "より明確で壊れにくい"], ["They are faster to compile", "コンパイルが速い"], ["They write to every layer at once", "全レイヤーに書く"], ["The generic API is deprecated", "汎用 API は廃止予定"]], a=0, x="原典：more clear and less brittle。名前の打ち間違いなどを防げます。汎用 API が廃止されるわけではありません。"),
    ],
    summary=[
        "プロパティ＝アトリビュート（値）＋リレーションシップ（参照先）",
        "アトリビュート＝名前と値の組。<b>データ型は1つ</b>",
        "デフォルト値とタイムサンプルを持てる。レイヤーに書かれ、合成される",
        "未記述でも <code>Get()</code> はスキーマのフォールバック値を返す（値の解決）",
        "<code>GetXxxAttr()</code> はオブジェクト、<code>.Get()</code> / <code>.Set()</code> で値を読み書き",
    ],
    new_terms="フォールバック値（Fallback Value）／オーサリング（Authored）／エクステント（Extent）／表示色（displayColor）",
    next="<p>第1部の3章目。次は <b>1-4 リレーションシップ（Relationships）</b>で、プロパティのもう1つの種類を学びます。</p>",
)
