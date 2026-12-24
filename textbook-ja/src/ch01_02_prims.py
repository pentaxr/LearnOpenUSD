"""1-2 プリム（Prims）"""

BODY = r"""
<h3>何のためにあるのか</h3>
<p>シーンの中の「もの」を、メッシュでもライトでもカメラでも同じ形で扱えるようにするための入れ物がプリムです。Unity の GameObject、Blender のオブジェクトにあたります。どのプリムも、<b>名前と場所（パス）</b>、<b>種類（型）</b>、<b>データ（プロパティ）</b>、<b>子のプリム</b>を持てます。この共通の形のおかげで、どのツールも同じやり方でシーンをたどれます。</p>

<h3>プリムとは</h3>
<p>プリム（Prim。Primitive の略）は、あらゆる USD シーンの<b class="k">基本の構成要素</b>です。プリムは、さまざまなデータ・アトリビュート（Attribute）・リレーションシップ（Relationship）を入れる<b class="k">入れ物（container）</b>で、シーン内のオブジェクトや実体を定義します。</p>
<p>プリムは目に見えるものでも、見えないものでもかまいません。たとえばメッシュ（Mesh）、マテリアル（Material）、ライト（Light）、Xform などです。プリムは階層構造に並び、オブジェクト同士の関係や変換を表すシーングラフを作ります。</p>
<div class="box analogy"><span class="lbl">たとえ（補足）</span>Unity の GameObject に近い存在です。ただし GameObject にコンポーネントを付けるのと違い、USD のプリムは<b>型（Type）</b>によって持てるデータが決まります（例：Sphere 型なら radius を持つ）。型の仕組みは 2-1 スキーマで学びます。</div>

<h3>パス（Path）で場所を表す</h3>
<p>各プリムは、シーングラフ内の位置を示す一意の識別子＝<b class="k">パス（Path）</b>を持ちます。</p>
<figure class="diagram">
<svg viewBox="0 0 340 150" role="img" aria-label="パス /World/BuildingA/Geometry/building_geo の分解図">
 <g font-size="11">
  <text x="10" y="22" font-family="monospace" font-size="12.5" fill="#1d2330">/World/BuildingA/Geometry/building_geo</text>
  <g fill="#ebfbee" stroke="#76b900">
   <rect x="10" y="40" width="70" height="26" rx="5"/><rect x="40" y="74" width="84" height="26" rx="5"/><rect x="70" y="108" width="80" height="26" rx="5"/><rect x="190" y="108" width="140" height="26" rx="5" fill="#e7f5ff" stroke="#1c7ed6"/>
  </g>
  <g fill="#1d2330" font-family="monospace"><text x="45" y="57" text-anchor="middle">World</text><text x="82" y="91" text-anchor="middle">BuildingA</text><text x="110" y="125" text-anchor="middle">Geometry</text><text x="260" y="125" text-anchor="middle">building_geo</text></g>
  <g stroke="#adb5bd" fill="none"><path d="M24 66 v21 h16"/><path d="M54 100 v21 h16"/><path d="M150 121 h40"/></g>
  <text x="200" y="60" fill="#5b6475">親 → 子 の順に</text><text x="200" y="76" fill="#5b6475">「/」でつなぐ</text>
 </g>
</svg>
<figcaption>図1　building_geo は Geometry の子、Geometry は BuildingA の子…という意味</figcaption>
</figure>
<p>先頭の <code>/</code> は<b>疑似ルート（pseudo-root）</b>を表します。<code>/Geometry</code> のように疑似ルートの直下にあるプリムを<b>ルートプリム（root prim）</b>と呼びます。パスの詳しい書き方は 1-6 で学びます。</p>

<h3>プリムが持つもの・できること</h3>
<ul>
<li>位置・回転・スケール、マテリアル情報、アニメーションデータなどのアトリビュートを持てる</li>
<li>データを<b class="k">カプセル化（encapsulate）</b>できるので、シーンやファイルをまたいで<b>共有・参照（reference）・インスタンス化（instance）</b>できる</li>
<li>典型的な用途：モデル（Model）、カメラ、ライト、ほかのプリムのグループ</li>
<li>これらを<b>非破壊で</b>効率よく扱えることが USD の強み</li>
</ul>

<h3>型あり・型なし</h3>
<p><code>stage.DefinePrim(path)</code> だけで作ったプリムは<b class="k">型なし（typeless）</b>で、ただの空の入れ物です。型を与えると、どんなデータを持つプリムか（立方体、ライト、メッシュ…）が決まります。多くの型には専用のクラス（例：<code>UsdGeom.Sphere</code>）があり、<code>CreateRadiusAttr()</code> のように分かりやすい API で扱えます。</p>
<table>
<tr><th>作り方</th><th>特徴</th></tr>
<tr><td><code>stage.DefinePrim(path, "Sphere")</code></td><td>汎用 API。型名を文字列で渡す（省略で型なし）</td></tr>
<tr><td><code>UsdGeom.Sphere.Define(stage, path)</code></td><td>スキーマ専用 API。型ごとの便利メソッドが使える</td></tr>
</table>

<h3>この章で出てくる3つの型</h3>
<table>
<tr><th>型</th><th>役割</th></tr>
<tr><td><b>Xform</b></td><td>変換（移動・回転・スケール）を定義する</td></tr>
<tr><td><b>Scope</b></td><td>変換データを持たない、単純な入れ物</td></tr>
<tr><td><b>Cube</b></td><td>直方体のプリミティブ形状</td></tr>
</table>

<h3>プリムは存在する？（有効性の確認）</h3>
<p>大量のデータを扱うときは、上書きする前にプリムが<b class="k">存在するか確かめる</b>ことが大切です。<code>prim.GetChild(name)</code> は子が見つからないと<b>無効な（invalid）UsdPrim</b>を返します。無効なプリムは真偽値として <code>False</code> になり、<code>IsValid()</code> でも確かめられます。</p>
<div class="box trap"><span class="lbl">注意</span><code>GetChild()</code> が返すのは<b>直下の子だけ</b>です。孫（ネストした子）は見つかりません。</div>
"""

CH = dict(
    id="1-2", part=1, title="プリム", title_en="Prims",
    domains=["model", "pipe", "dbg"],
    sources=[("Setting the Stage › Prims", "stage-setting/prims.html")],
    learn=[
        "プリム（Prim）が USD シーンの基本構成要素である意味",
        "パス（Path）・疑似ルート（pseudo-root）・ルートプリム（root prim）",
        "型なしプリムと型つきプリム、<code>DefinePrim</code> と <code>UsdGeom.Sphere.Define</code> の違い",
        "プリム階層（namespace hierarchy）の作り方：Scope / Xform / Cube",
        "<code>GetChild</code> と有効性チェック（<code>IsValid</code>）",
    ],
    body=BODY,
    examples=[
        dict(title="例1：プリムを定義する（型なし・型あり）", run=True, py='''
from pxr import Usd

stage = Usd.Stage.CreateNew("prims.usda")
# 型を指定しない → 型なし（空の入れ物）
stage.DefinePrim("/hello")
# 型を "Sphere" に指定
stage.DefinePrim("/world", "Sphere")
stage.Save()
print(stage.GetRootLayer().ExportToString())
''', usda_title="prims.usda", usda='''
#usda 1.0

# 型名がない＝型なしプリム
def "hello"
{
}

# 型名 Sphere がついたプリム
def Sphere "world"
{
}
'''),
        dict(title="例2：スキーマ専用 API で Sphere を作る", run=True, py='''
from pxr import Usd, UsdGeom

stage = Usd.Stage.CreateNew("sphere_prim.usda")
# UsdGeom.Sphere クラスで Sphere 型のプリムを定義
sphere = UsdGeom.Sphere.Define(stage, "/hello")
# 型専用の便利メソッドで radius を作って 2 に
sphere.CreateRadiusAttr().Set(2)
stage.Save()
print(stage.GetRootLayer().ExportToString())
''', usda_title="sphere_prim.usda", usda='''
#usda 1.0

def Sphere "hello"
{
    # Sphere スキーマの radius アトリビュート
    double radius = 2
}
'''),
        dict(title="例3：プリム階層を作る", run=True, py='''
from pxr import Usd, UsdGeom

stage = Usd.Stage.CreateNew("prim_hierarchy.usda")
# ルートプリム /Geometry（Scope＝変換なしの入れ物）
geom = UsdGeom.Scope.Define(stage, "/Geometry")
# 子：/Geometry/GroupTransform（Xform＝変換あり）
xform = UsdGeom.Xform.Define(
    stage, geom.GetPath().AppendPath("GroupTransform"))
# 孫：/Geometry/GroupTransform/Box（Cube）
cube = UsdGeom.Cube.Define(
    stage, xform.GetPath().AppendPath("Box"))
stage.Save()
print(stage.GetRootLayer().ExportToString())
''', usda_title="prim_hierarchy.usda", usda='''
#usda 1.0

# 疑似ルート / の直下＝ルートプリム
def Scope "Geometry"
{
    # Geometry の子
    def Xform "GroupTransform"
    {
        # GroupTransform の子（Geometry の孫）
        def Cube "Box"
        {
        }
    }
}
'''),
        dict(title="例4：プリムは存在する？", run=True, files={"prim_hierarchy.usda": '#usda 1.0\ndef Scope "Geometry"\n{\n    def Xform "GroupTransform"\n    {\n        def Cube "Box"\n        {\n        }\n    }\n}\n'}, py='''
from pxr import Usd

stage = Usd.Stage.Open("prim_hierarchy.usda")
prim = stage.GetPrimAtPath("/Geometry")

# Box は孫なので GetChild では見つからない
box = prim.GetChild("Box")
print("Box:", bool(box), box.IsValid())

# GroupTransform は直下の子なので見つかる
grp = prim.GetChild("GroupTransform")
print("GroupTransform:", bool(grp), grp.GetTypeName())

# 子の一覧と、存在しないパスの取得
print([c.GetName() for c in prim.GetChildren()])
print(stage.GetPrimAtPath("/Nope").IsValid())
''', note="<code>GetPrimAtPath</code> も、存在しないパスでは例外ではなく無効なプリムを返します（補足・実行確認済み）。"),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>stage.DefinePrim(path, type)</code></td><td>汎用のプリム定義。型は省略可</td></tr>
<tr><td><code>UsdGeom.Xform.Define(stage, path)</code></td><td>型専用の定義（Xform）</td></tr>
<tr><td><code>stage.GetPrimAtPath(path)</code></td><td>パスからプリムを取得</td></tr>
<tr><td><code>prim.GetChildren()</code></td><td>直下の子プリム一覧</td></tr>
<tr><td><code>prim.GetChild(name)</code></td><td>直下の子を名前で取得（なければ無効）</td></tr>
<tr><td><code>prim.GetTypeName()</code></td><td>型名を返す</td></tr>
<tr><td><code>prim.GetProperties()</code></td><td>全プロパティを返す</td></tr>
<tr><td><code>prim.IsValid()</code></td><td>有効（存在する）か</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="tree", title="🌳 プリム階層を開閉して、パスを確かめる",
             hint="プリムをタップすると、そのパスと型の説明が出ます。",
             tree=[dict(n="/（疑似ルート）", i="<b>pseudo-root</b>：すべてのプリムの親。パスの先頭の / はこれ。", c=[
                 dict(n="World", t="Xform", i="<code>/World</code>：ルートプリム（疑似ルートの直下）。", c=[
                     dict(n="BuildingA", t="Xform", i="<code>/World/BuildingA</code>：建物アセットのまとまり。", c=[
                         dict(n="Geometry", t="Scope", i="<code>/World/BuildingA/Geometry</code>：Scope は変換を持たない入れ物。", c=[
                             dict(n="building_geo", t="Mesh", i="<code>/World/BuildingA/Geometry/building_geo</code>：実際の形状。Geometry の子。")]),
                         dict(n="Looks", t="Scope", i="<code>/World/BuildingA/Looks</code>：マテリアルを入れる場所によく使う名前。", c=[
                             dict(n="BrickMat", t="Material", i="<code>/World/BuildingA/Looks/BrickMat</code>：目に見えないプリムの例（マテリアル）。")])]),
                     dict(n="Sun", t="DistantLight", i="<code>/World/Sun</code>：ライトもプリム。"),
                     dict(n="Cam", t="Camera", i="<code>/World/Cam</code>：カメラもプリム。")])])]),
        dict(kind="choice", title="🔎 GetChild クイズ：/Geometry から呼んだら？",
             prompt="<code>stage.GetPrimAtPath(\"/Geometry\").GetChild(…)</code> の引数を選んでください。",
             options=[
                 dict(label='"GroupTransform"', html="✅ <b>有効</b>：直下の子なので見つかる。"),
                 dict(label='"Box"', html="❌ <b>無効</b>：Box は孫。GetChild は直下の子だけを探す。"),
                 dict(label='"GroupTransform/Box"', html="❌ <b>無効</b>（補足）：GetChild は名前1つを受け取る。孫を取るなら <code>stage.GetPrimAtPath(\"/Geometry/GroupTransform/Box\")</code>。"),
             ]),
    ],
    cards=[
        ["Prim", "プリム", "シーンの基本構成要素。データ・アトリビュート・リレーションシップの入れ物。"],
        ["Path", "パス", "シーングラフ内でプリムを一意に示す識別子。例 /World/Geo。"],
        ["Pseudo-root", "疑似ルート", "パス / が指す、全プリムの親。"],
        ["Root prim", "ルートプリム", "疑似ルートの直下にあるプリム。"],
        ["Typeless prim", "型なしプリム", "型名のないプリム。空の入れ物。"],
        ["Namespace hierarchy", "名前空間の階層", "プリムが入れ子になってできる階層。"],
        ["Xform / Scope", "Xform／Scope", "Xform は変換あり、Scope は変換なしの入れ物。"],
        ["IsValid()", "有効性チェック", "プリムが存在するか。無効なプリムは False と評価される。"],
    ],
    traps=[
        ("GetChild は直下だけ", "<code>GetChild(\"Box\")</code> は孫を探さない。無効なプリムが返り、例外は出ない。"),
        ("DefinePrim の型は任意", "型を省略すると型なしプリム（usda では <code>def \"hello\"</code>）。エラーにはならない。"),
        ("Scope と Xform", "Scope は変換を持たない。移動・回転・スケールが必要なグループは Xform。"),
        ("無効なプリムは False", "<code>if prim:</code> で存在チェックできる。<code>IsValid()</code> と同じ意味。"),
    ],
    quiz=[
        dict(d="Data Modeling", en="What does stage.DefinePrim(\"/hello\") create when no type name is given?", ja="型名なしで DefinePrim(\"/hello\") を呼ぶと何ができる？", o=[["A typeless prim, which is an empty container", "型なしプリム（空の入れ物）"], ["An Xform prim with an identity transform", "単位行列の Xform プリム"], ["Nothing; a type name is required, so it raises an error", "型名が必須なのでエラーになる"], ["A Scope prim used only for grouping", "グループ化専用の Scope プリム"]], a=0, x="型を省略すると typeless。usda では <code>def \"hello\"</code> と型名なしで書かれます。"),
        dict(d="Pipeline Development", en="Given /Geometry/GroupTransform/Box, what does stage.GetPrimAtPath(\"/Geometry\").GetChild(\"Box\") return?", ja="/Geometry/GroupTransform/Box があるとき、/Geometry の GetChild(\"Box\") は？", o=[["The Box prim, found by searching descendants", "子孫を探して見つけた Box プリム"], ["The GroupTransform prim, its nearest parent", "最も近い親の GroupTransform プリム"], ["Nothing; it raises a KeyError exception", "何も返さず KeyError 例外になる"], ["An invalid UsdPrim that evaluates to False", "False と評価される無効な UsdPrim"]], a=3, x="GetChild は直下の子だけを探します。Box は孫なので無効なプリムが返ります。"),
        dict(d="Data Modeling", en="Which prim type groups children without holding any transform data?", ja="変換データを持たずに子をまとめる型は？", o=[["Xform", "Xform"], ["Cube", "Cube"], ["Scope", "Scope"], ["Mesh", "Mesh"]], a=2, x="Scope は変換を持たない単純な入れ物。Xform は移動・回転・スケールを持ちます。"),
        dict(d="Data Modeling", en="In the path /World/BuildingA/Geometry/building_geo, what is the parent of building_geo?", ja="/World/BuildingA/Geometry/building_geo で building_geo の親は？", o=[["World", "World"], ["Geometry", "Geometry"], ["BuildingA", "BuildingA"], ["The pseudo-root", "疑似ルート"]], a=1, x="パスは親→子の順。直前の要素 Geometry が親です。"),
        dict(d="Pipeline Development", en="What is an advantage of UsdGeom.Sphere.Define(stage, path) over stage.DefinePrim(path, \"Sphere\")?", ja="DefinePrim(path, \"Sphere\") より UsdGeom.Sphere.Define を使う利点は？", o=[["It always writes the prim to a binary .usdc file", "プリムを必ず .usdc に書き出す"], ["It marks the new prim as instanceable automatically too", "新しいプリムを自動でインスタンス可能にもする"], ["It defines the prim in every layer of the layer stack", "レイヤースタックの全レイヤーに定義する"], ["It returns a schema object with typed methods", "型専用メソッドを持つスキーマオブジェクトを返す"]], a=3, x="スキーマクラスは型に合わせた分かりやすいインターフェースを提供します。どちらも同じ Sphere 型のプリムを作ります。"),
    ],
    summary=[
        "プリム＝データ・アトリビュート・リレーションシップの<b>入れ物</b>。シーンの基本構成要素",
        "パスで一意に特定。先頭の / は疑似ルート、その直下がルートプリム",
        "型なし（<code>def \"hello\"</code>）と型つき（<code>def Sphere \"world\"</code>）",
        "<code>DefinePrim</code>（汎用）と <code>UsdGeom.X.Define</code>（型専用）",
        "<code>GetChild</code> は直下のみ。見つからなければ無効なプリム（False）",
    ],
    new_terms="疑似ルート（Pseudo-root）／ルートプリム（Root prim）／型なしプリム（Typeless prim）／名前空間の階層（Namespace hierarchy）",
    next="<p>第1部の2章目。次は <b>1-3 アトリビュート（Properties / Attributes）</b>で、プリムに入れるデータを学びます。</p>",
)
