"""3-1 レイヤー（Layers）"""

BODY = r"""
<div class="box note"><span class="lbl">第3部のねらい</span>合成（Composition）は、USD を「ただの 3D ファイル形式」から<b>共同作業のプラットフォーム</b>に変えるしくみです。上書きで元データを壊す「破壊的」編集ではなく、<b>非破壊ワークフロー／リアルタイムの共同作業／アセットの再利用／バリアント管理／スケールするパイプライン</b>を可能にします。第3部ではレイヤー、強さの順序（LIVERPS）、指定子、リファレンス、デフォルトプリム、バリアントセットを学びます。</div>

<h3>何に困っていたのか</h3>
<p>多くの 3D ツールでは、1つのシーンは1つのファイルです（補足：USD 以前の一般的な形）。モデリング、配置（レイアウト）、ライティングの担当が同じシーンを触るには、ファイルを順番に回すか、コピーして後で手作業でまとめるしかありません。誰かが保存すると別の人の変更を上書きしてしまい、「元のモデルを直したいのに、配置担当が編集したコピーにはもう戻せない」ということも起きます。</p>
<p>USD はシーンを<b>担当ごとの複数のファイル（レイヤー）に分けて持ち、開くときに重ねて1つのシーンにする</b>ことで、この問題を解きます。各担当は自分のレイヤーだけを書けばよく、ほかの人のファイルには手を触れません。</p>

<h3>全体の流れ：3人の担当が1つの箱を仕上げる</h3>
<p>ショットのファイル <code>shot.usda</code> に、3枚のレイヤーをサブレイヤーとして重ねる例です。</p>
<ol>
<li><b>model.usda</b>（モデリング担当）：<code>/World/Box</code> を定義する。サイズ 1、色はグレー</li>
<li><b>layout.usda</b>（配置担当）：同じ <code>/World/Box</code> に <code>over</code> で、位置 (3, 0, 0) だけを書く</li>
<li><b>light.usda</b>（ライティング担当）：同じ箱に <code>over</code> で、色を赤にするだけを書く</li>
<li><code>shot.usda</code> は <code>subLayers = [@light.usda@, @layout.usda@, @model.usda@]</code> と並べる。リストの<b>前にあるほど強い</b></li>
</ol>
<p>ステージを開くと、USD は3枚を重ねて、サイズ 1・位置 (3, 0, 0)・色は赤の箱を作ります。同じ「色」が model（グレー）と light（赤）の両方にあるので、強い light の赤が勝ちます。model.usda の中身はグレーのままで、light.usda を外せば元の色に戻ります（usd-core で実行確認済み）。</p>
<p>リストの前ほど強くするのは、<b>後の工程の担当が、前の工程の結果を上書きできるように</b>するためだと考えると分かりやすいです（補足）。ライティングはモデルの後に仕上げるので、ライティングのレイヤーを前（強い側）に置きます。</p>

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
        dict(d="Composition", en="Why does Learn OpenUSD avoid comparing USD layers to Photoshop layers?", ja="原典が USD のレイヤーを Photoshop のレイヤーにたとえない理由は？", o=[["The analogy covers only sublayering, one of many arcs", "そのたとえはサブレイヤーという1つのアークしか説明できないから"], ["Photoshop layers cannot be hidden, unlike USD layers", "Photoshop のレイヤーは非表示にできないから"], ["USD layers are always binary, not pixel images", "USD のレイヤーは常にバイナリで画像ではないから"], ["USD layers cannot override one another at all", "USD のレイヤーは互いに上書きできないから"]], a=0, x="USD は複数の合成アークを LIVERPS で解決します。"),
        dict(d="Data Exchange", en="Which can serve as a USD layer?", ja="USD のレイヤーになり得るのは？", o=[["Only .usda text files can be layers", "テキストの .usda だけ"], ["Only native USD files with a .usd extension", "拡張子 .usd のネイティブ USD だけ"], ["USD files, plugin formats like glTF, even a database", "USD ファイル、glTF などのプラグイン形式、データベースも"], ["Only files packaged inside a .usdz archive", "usdz に梱包されたファイルだけ"]], a=1, x="原典の定義どおり。"),
        dict(d="Pipeline Development", en="What does layer.Reload() do?", ja="layer.Reload() は何をする？", o=[["Saves the layer's current content to disk", "レイヤーの今の内容をディスクに保存する"], ["Reloads every layer used by the stage", "ステージが使う全レイヤーを再読込する"], ["Flattens the layer stack into that layer", "レイヤースタックをそのレイヤーにまとめる"], ["Discards all unsaved changes on that layer", "そのレイヤーの未保存の変更をすべて捨てる"]], a=3, x="原典：Clears all content/opinions not saved on that layer."),
        dict(d="Content Aggregation", en="Modeling, lighting and animation teams must work on the same shot at the same time. What layer strategy supports this?", ja="モデル・ライティング・アニメのチームが同じショットを同時に作業したい。適したレイヤー戦略は？", o=[["Everyone edits one shared layer at the same time", "全員が1つの共有レイヤーを同時に編集する"], ["Convert the whole shot into a single .usdz package file", "ショット全体を1つの .usdz パッケージにまとめる"], ["Split data into one layer per discipline and compose them", "分野ごとのレイヤーに分けて合成する"], ["Give each artist a separate, uncomposed stage", "各自に合成しない別のステージを渡す"]], a=2, x="分野ごとのレイヤーで並行・モジュール化したワークストリームを作ります。"),
        dict(d="Composition", en="What determines which opinion wins when layers conflict?", ja="レイヤー同士が衝突したとき、どの意見が勝つかを決めるのは？", o=[["Strength ordering of composition arcs (LIVERPS)", "合成アークの強さの順序（LIVERPS）"], ["The file modification time of each layer on disk", "ディスク上の各レイヤーの更新日時"], ["Alphabetical order of the layer file names", "レイヤーのファイル名のアルファベット順"], ["The file size, with larger layers winning", "ファイルサイズ（大きいほうが勝つ）"]], a=0, x="強さの順序で衝突を解決します。"),
        dict(d="Composition", en="Which statement about layers and editing is correct?", ja="レイヤーと編集について正しいのは？", o=[["Editing one layer modifies all layers in the stack", "1つ編集すると全部が同時に変わる"], ["Changes made to one layer do not affect the other layers", "変更は他のレイヤーに影響しない"], ["Layers must be flattened before editing", "編集する前にフラット化が必要"], ["Only the session layer can be edited while it is open", "開いている間はセッションレイヤーだけ編集できる"]], a=1, x="非破壊編集の基本。"),
        dict(d="Content Aggregation", en="A stage is described as being made of what, composed at runtime?", ja="ステージは実行時に何が合成されてできている？", o=[["Materials", "マテリアル"], ["Hydra render delegates", "Hydra のレンダーデリゲート"], ["Metadata dictionaries", "メタデータの辞書"], ["Layer stacks", "レイヤースタック"]], a=3, x="原典：Each USD stage is made of layer stacks composed at runtime."),
        dict(d="Composition", en="How is 'LIVERPS' pronounced, and what does it describe?", ja="LIVERPS は何を表す？", o=[["A file format, pronounced 'liver pass'", "ファイル形式（リバーパス）"], ["A renderer, pronounced 'live reps'", "レンダラー（ライブレップス）"], ["Arc strength ordering, pronounced 'liver peas'", "合成アークの強さの順序（リバーピーズ）"], ["A layer naming rule, pronounced 'l-i-v-e-r-p-s'", "レイヤー名の規約（エル・アイ…）"]], a=2, x="次章で詳しく学びます。"),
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
