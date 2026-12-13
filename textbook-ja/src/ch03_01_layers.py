"""3-1 レイヤー（Layers）"""

BODY = r"""
<div class="box note"><span class="lbl">第3部のねらい</span>合成（Composition）は、USD を「ただの 3D ファイル形式」から<b>共同作業のプラットフォーム</b>に変えるしくみです。上書きで元データを壊す「破壊的」編集ではなく、<b>非破壊ワークフロー／リアルタイムの共同作業／アセットの再利用／バリアント管理／スケールするパイプライン</b>を可能にします。第3部ではレイヤー、強さの順序（LIVERPS）、指定子、リファレンス、デフォルトプリム、バリアントセットを学びます。</div>

<h3>レイヤーとは</h3>
<p>OpenUSD のシーンは<b class="k">レイヤー（Layer）</b>で構成されます。各レイヤーはシーン全体のデータの一部（ジオメトリ、マテリアル、アニメーションなど）を持ち、それらを組み合わせたり上書きしたりして、合成されたシーンができます。</p>
<p>あるレイヤーへの変更はほかのレイヤーに影響しないので、<b class="k">非破壊編集</b>ができます。レイヤーは、合成すると完全なシーンになる「モジュール部品」と考えられます。</p>

<h3>レイヤーの実体はファイルとは限らない</h3>
<p>レイヤーは、シーン記述データを持つ<b>1つのファイルまたはリソース</b>です。</p>
<ul>
<li>USD ファイル（.usd / .usda / .usdc）</li>
<li>プラグインが対応するファイル形式（例：.gltf、.fbx など）</li>
<li>ファイルではないリソース（例：データベース）</li>
</ul>
<p>各ステージは、実行時に合成される<b class="k">レイヤースタック（Layer Stack）</b>からできています。</p>

<h3>Photoshop のレイヤーと同じ？ → 違う</h3>
<figure class="diagram">
<svg viewBox="0 0 340 170" role="img" aria-label="Photoshop の重ね方と USD の合成の違い">
 <g font-size="10.5">
  <text x="80" y="16" text-anchor="middle" font-weight="700" fill="#1d2330">Photoshop</text>
  <g fill-opacity=".85"><rect x="30" y="28" width="100" height="22" rx="3" fill="#ffd8a8" stroke="#e8590c"/><rect x="30" y="56" width="100" height="22" rx="3" fill="#d0ebff" stroke="#1c7ed6"/><rect x="30" y="84" width="100" height="22" rx="3" fill="#d3f9d8" stroke="#2f9e44"/></g>
  <text x="80" y="128" text-anchor="middle" fill="#5b6475">上のレイヤーを下に</text><text x="80" y="142" text-anchor="middle" fill="#5b6475">順に重ねるだけ</text>
  <text x="255" y="16" text-anchor="middle" font-weight="700" fill="#1d2330">USD の合成</text>
  <rect x="200" y="28" width="110" height="20" rx="3" fill="#d0ebff" stroke="#1c7ed6"/><text x="255" y="42" text-anchor="middle" fill="#1d2330">sublayers（L）</text>
  <g fill="#fff" stroke="#adb5bd"><rect x="186" y="56" width="40" height="18" rx="3"/><rect x="230" y="56" width="40" height="18" rx="3"/><rect x="274" y="56" width="50" height="18" rx="3"/><rect x="186" y="80" width="60" height="18" rx="3"/><rect x="250" y="80" width="74" height="18" rx="3"/></g>
  <g fill="#1d2330" font-size="9" text-anchor="middle"><text x="206" y="69">inherits</text><text x="250" y="69">variants</text><text x="299" y="69">relocates</text><text x="216" y="93">references</text><text x="287" y="93">payload/spec.</text></g>
  <text x="255" y="128" text-anchor="middle" fill="#5b6475">いろいろな合成アークを</text><text x="255" y="142" text-anchor="middle" fill="#5b6475">強さの順序（LIVERPS）で解決</text>
 </g>
</svg>
<figcaption>図1　Photoshop のたとえはサブレイヤーしか説明できないので、原典では避けている</figcaption>
</figure>
<p>USD のレイヤーを Photoshop のレイヤーにたとえたくなりますが、原典はこのたとえを避けています。それが説明できるのは<b>サブレイヤー（sublayering）</b>という合成アークの1つだけだからです。Photoshop は各レイヤーを下のレイヤーに重ねて完成品を作りますが、USD の合成エンジンは、<b class="k">合成アーク（composition arcs）をまたいで、決まった強さの順序（strength ordering）に従って</b>データを組み合わせ、衝突を解決します。この順序が <b>LIVERPS</b>（「リバーピーズ」）で、次の章で学びます。</p>

<h3>レイヤーの使い道</h3>
<ul>
<li>分野（ディシプリン）ごとにシーンデータを分け、並行でモジュール化された作業の流れ（ワークストリーム）を作る</li>
<li>複数のシーンから参照できる、再利用可能なアセットライブラリを作る</li>
<li>チームやアーティストが別々のレイヤーで同時に作業する</li>
<li>効率的な読み込みとインスタンス化のためにデータを構造化する（ペイロードやリファレンス）</li>
<li>変更用の新しいレイヤーを足して、非破壊で編集する</li>
</ul>
"""

CH = dict(
    id="3-1", part=3, title="レイヤー", title_en="Layers",
    domains=["comp", "agg", "pipe"],
    sources=[("Composition Basics", "composition-basics/index.html"), ("Layers", "composition-basics/layers.html")],
    learn=[
        "レイヤー（Layer）＝シーンデータの一部を持つファイルやリソース",
        "レイヤーの実体：USD ファイル・プラグイン対応形式・データベースなど",
        "ステージはレイヤースタックから実行時に合成される",
        "Photoshop のたとえが不十分な理由（合成アークと LIVERPS）",
        "<code>layer.Save()</code> と <code>layer.Reload()</code>",
    ],
    body=BODY,
    examples=[
        dict(title="例1：分野ごとのレイヤーを重ねて1つのシーンに（補足）", run=True, py='''
from pxr import Usd, Sdf, UsdGeom

# モデリング担当のレイヤー
model = Sdf.Layer.CreateNew("model.usda")
s = Usd.Stage.Open(model)
UsdGeom.Sphere.Define(s, "/World/Ball").GetRadiusAttr().Set(1.0)
model.Save()

# ライティング担当のレイヤー（モデルとは別ファイル）
light = Sdf.Layer.CreateNew("lighting.usda")
s = Usd.Stage.Open(light)
s.DefinePrim("/World/Sun", "DistantLight")
light.Save()

# ショットのレイヤー：2つをサブレイヤーとして重ねる
shot = Sdf.Layer.CreateNew("shot.usda")
shot.subLayerPaths = ["./lighting.usda", "./model.usda"]
shot.Save()

stage = Usd.Stage.Open("shot.usda")
print([str(p.GetPath()) for p in stage.Traverse()])
print("layer stack:", [l.identifier.split("/")[-1] for l in stage.GetLayerStack(includeSessionLayers=False)])
''', usda_title="shot.usda", usda='''
#usda 1.0
(
    # 上ほど強い（lighting が model より強い）
    subLayers = [
        @./lighting.usda@,
        @./model.usda@
    ]
)
'''),
        dict(title="例2：Save と Reload", run=True, py='''
from pxr import Usd, Sdf

layer = Sdf.Layer.CreateNew("notes.usda")
stage = Usd.Stage.Open(layer)
stage.DefinePrim("/Saved")
# ディスクに保存
layer.Save()

# 保存していない編集を加える
stage.DefinePrim("/Unsaved")
print("before reload:", [str(p.GetPath()) for p in stage.Traverse()])

# Reload：保存されていない内容（オピニオン）をすべて捨てる
layer.Reload()
print("after reload: ", [str(p.GetPath()) for p in stage.Traverse()])
''', note="<code>Reload()</code> は、そのレイヤーで保存されていない内容をすべて消します。"),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>Sdf.Layer.CreateNew(path)</code> / <code>FindOrOpen(path)</code></td><td>レイヤーを作る／開く</td></tr>
<tr><td><code>layer.Save()</code></td><td>そのレイヤーの内容をディスクへ</td></tr>
<tr><td><code>layer.Reload()</code></td><td>保存していない内容を捨てる</td></tr>
<tr><td><code>layer.subLayerPaths</code></td><td>サブレイヤーのパス一覧</td></tr>
<tr><td><code>stage.GetLayerStack()</code></td><td>ステージのレイヤースタック</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="layers", title="🧩 分野ごとのレイヤーをオン/オフ", desc="各チームのレイヤーを外すと、その分野のデータだけが合成結果から消えます。",
             root="shot.usda（ルート）", rootFile="shot.usda", base={"/World": "Xform"},
             order=["/World/Robot", "/World/Robot/Body", "/World/Sun", "/World/Cam"],
             layers=[
                 dict(file="anim.usda", vals={"/World/Robot": {"translate": "(0, 0, 5) @t=24"}}),
                 dict(file="lighting.usda", prims={"/World/Sun": "DistantLight"}),
                 dict(file="camera.usda", prims={"/World/Cam": "Camera"}),
                 dict(file="model.usda", prims={"/World/Robot": "Xform", "/World/Robot/Body": "Mesh"}),
             ],
             note="anim.usda はモデルがあるときだけ値を足します（オーバー）。合成のルールは次章で。"),
    ],
    cards=[
        ["Layer", "レイヤー", "シーン記述データを持つ1つのファイル／リソース。"],
        ["Layer Stack", "レイヤースタック", "ルートレイヤーとサブレイヤーを並べたもの。"],
        ["Composition Arc", "合成アーク", "レイヤーやプリムを組み合わせる種類（sublayer・reference など）。"],
        ["Strength Ordering", "強さの順序", "どの意見が勝つかの順番。LIVERPS。"],
        ["Opinion", "オピニオン", "レイヤーに書かれた値の主張。"],
        ["Workstream", "ワークストリーム", "分野ごとの並行した作業の流れ。"],
        ["Reload", "リロード", "保存していない内容を捨てて読み直す。"],
    ],
    traps=[
        ("Photoshop のたとえは不十分", "Photoshop の重ね方で説明できるのはサブレイヤーだけ。USD は複数の合成アークを LIVERPS で解決する。"),
        ("レイヤー＝ファイルとは限らない", "プラグイン形式やデータベースなど、ファイルでないリソースもレイヤーになり得る。"),
        ("Reload は未保存を捨てる", "<code>layer.Reload()</code> は保存していない内容を消す。保存は <code>Save()</code>。"),
        ("非破壊", "あるレイヤーの変更はほかのレイヤーに影響しない。"),
    ],
    quiz=[
        dict(d="Composition", en="Why does Learn OpenUSD avoid comparing USD layers to Photoshop layers?", ja="原典が USD のレイヤーを Photoshop のレイヤーにたとえない理由は？",
             o=[["Photoshop layers cannot be hidden", "Photoshop は非表示にできない"], ["The analogy only covers sublayering, which is just one of many composition arcs", "そのたとえはサブレイヤーしか説明できず、合成アークの1つにすぎないから"], ["USD layers are always binary", "USD は常にバイナリ"], ["USD layers cannot override each other", "USD は上書きできない"]], a=1,
             x="USD は複数の合成アークを LIVERPS で解決します。"),
        dict(d="Data Exchange", en="Which can serve as a USD layer?", ja="USD のレイヤーになり得るのは？",
             o=[["Only .usda files", ".usda だけ"], ["Only native USD files", "ネイティブ USD だけ"], ["USD files, plugin-supported formats such as glTF, or even non-file resources like a database", "USD ファイル、glTF などプラグイン対応形式、データベースのような非ファイルも"], ["Only files inside a usdz", "usdz の中だけ"]], a=2,
             x="原典の定義どおり。"),
        dict(d="Pipeline Development", en="What does layer.Reload() do?", ja="layer.Reload() は何をする？",
             o=[["Saves the layer to disk", "保存"], ["Clears all content and opinions not saved on that layer", "そのレイヤーの未保存の内容をすべて消す"], ["Reloads all layers on the stage", "全レイヤーを再読込"], ["Flattens the layer stack", "フラット化"]], a=1,
             x="原典：Clears all content/opinions not saved on that layer."),
        dict(d="Content Aggregation", en="Modeling, lighting and animation teams must work on the same shot at the same time. What layer strategy supports this?", ja="モデル・ライティング・アニメのチームが同じショットを同時に作業したい。適したレイヤー戦略は？",
             o=[["Everyone edits one shared layer", "全員が1つのレイヤーを編集"], ["Separate scene data by discipline into layers that are composed together", "分野ごとにレイヤーを分けて合成する"], ["Convert the shot to usdz", "usdz に変換"], ["Use one stage per artist without composition", "合成せずに各自のステージ"]], a=1,
             x="分野ごとのレイヤーで並行・モジュール化したワークストリームを作ります。"),
        dict(d="Composition", en="What determines which opinion wins when layers conflict?", ja="レイヤー同士が衝突したとき、どの意見が勝つかを決めるのは？",
             o=[["The file modification time", "更新日時"], ["Strength ordering of composition arcs (LIVERPS)", "合成アークの強さの順序（LIVERPS）"], ["Alphabetical order of layer names", "名前のアルファベット順"], ["The file size", "ファイルサイズ"]], a=1,
             x="強さの順序で衝突を解決します。"),
        dict(d="Composition", en="Which statement about layers and editing is correct?", ja="レイヤーと編集について正しいのは？",
             o=[["Editing one layer modifies all layers in the stack", "1つ編集すると全部変わる"], ["Changes made to one layer do not affect the other layers", "あるレイヤーの変更は他のレイヤーに影響しない"], ["Layers must be flattened before editing", "編集前にフラット化が必要"], ["Only the session layer can be edited", "セッションレイヤーだけ編集可"]], a=1,
             x="非破壊編集の基本。"),
        dict(d="Content Aggregation", en="A stage is described as being made of what, composed at runtime?", ja="ステージは実行時に何が合成されてできている？",
             o=[["Materials", "マテリアル"], ["Layer stacks", "レイヤースタック"], ["Hydra render delegates", "Hydra のレンダーデリゲート"], ["Metadata dictionaries", "メタデータの辞書"]], a=1,
             x="原典：Each USD stage is made of layer stacks composed at runtime."),
        dict(d="Composition", en="How is 'LIVERPS' pronounced, and what does it describe?", ja="LIVERPS は何を表す？",
             o=[["A file format", "ファイル形式"], ["The strength ordering of composition arcs (pronounced 'liver peas')", "合成アークの強さの順序（リバーピーズ）"], ["A renderer", "レンダラー"], ["A layer naming convention", "レイヤー名の規約"]], a=1,
             x="次章で詳しく学びます。"),
    ],
    summary=[
        "レイヤー＝シーンデータの一部を持つファイル／リソース（DB なども可）",
        "ステージはレイヤースタックから実行時に合成される",
        "Photoshop のたとえはサブレイヤーしか説明できない。USD は合成アークを LIVERPS で解決",
        "使い道：分野ごとの分割、アセットライブラリ、同時作業、効率的な読み込み、非破壊編集",
        "<code>Save()</code> で保存、<code>Reload()</code> で未保存を破棄",
    ],
    new_terms="合成アーク（Composition Arc）／オピニオン（Opinion）／ワークストリーム（Workstream）",
    next="<p>第3部の1章目。次は <b>3-2 合成アークと強さの順序（LIVERPS）</b>。試験で最重要のテーマです。</p>",
)
