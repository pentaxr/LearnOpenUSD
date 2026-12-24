"""1-8 OpenUSD のモジュール"""

BODY = r"""
<h3>何のためにあるのか</h3>
<p>USD のライブラリはとても大きいので、役割ごとに小さなモジュールに分かれています。どのモジュールに何があるかが分かると、コードの <code>from pxr import ...</code> を見ただけで何をしているか見当がつきます。たとえば、合成結果を見る Usd、1枚のレイヤーとパスを扱う Sdf、数学の Gf、ジオメトリの UsdGeom です。</p>

<h3>4つのコアパッケージ</h3>
<p>USD のコードリポジトリは <b>base</b>・<b>usd</b>・<b>imaging</b>・<b>usdImaging</b> の4つのコアパッケージでできています。<b class="k">USD データを書いたり読んだりするだけなら、base と usd の2つで足ります。</b></p>
<figure class="diagram">
<svg viewBox="0 0 340 150" role="img" aria-label="4つのコアパッケージ">
 <g font-size="11">
  <rect x="10" y="10" width="155" height="130" rx="10" fill="#ebfbee" stroke="#76b900" stroke-width="2"/>
  <text x="87" y="28" text-anchor="middle" font-weight="700" fill="#4e7a00">読み書きに必要</text>
  <rect x="22" y="38" width="130" height="40" rx="6" fill="#fff" stroke="#1c7ed6"/><text x="87" y="55" text-anchor="middle" font-weight="700" fill="#1d2330">usd</text><text x="87" y="70" text-anchor="middle" fill="#5b6475">Usd / Sdf / UsdGeom…</text>
  <rect x="22" y="88" width="130" height="40" rx="6" fill="#fff" stroke="#1c7ed6"/><text x="87" y="105" text-anchor="middle" font-weight="700" fill="#1d2330">base</text><text x="87" y="120" text-anchor="middle" fill="#5b6475">Gf / Tf / Vt…</text>
  <rect x="175" y="10" width="155" height="130" rx="10" fill="#f1f3f5" stroke="#adb5bd"/>
  <text x="252" y="28" text-anchor="middle" font-weight="700" fill="#5b6475">描画（imaging）</text>
  <rect x="187" y="38" width="130" height="40" rx="6" fill="#fff" stroke="#adb5bd"/><text x="252" y="62" text-anchor="middle" fill="#1d2330">usdImaging</text>
  <rect x="187" y="88" width="130" height="40" rx="6" fill="#fff" stroke="#adb5bd"/><text x="252" y="112" text-anchor="middle" fill="#1d2330">imaging（Hydra など）</text>
 </g>
</svg>
<figcaption>図1　この章では base と usd パッケージのモジュールに注目する（Tf / Vt / Hydra は補足）</figcaption>
</figure>

<h3>API は多くのモジュールに分かれている</h3>
<p>USD の API は目的の違う多くのモジュールからなります：USD データの作成・読み込み・合成、合成済みシーンの描画（imaging）、USD を拡張するためのプラグインインターフェースなど。</p>
<p>データを書く・問い合わせるときは、ほぼ必ず <b class="k">Usd・Sdf・Gf</b> と、いくつかの<b>スキーマモジュール</b>を使います。スキーマは<b>スキーマドメイン（schema domain）</b>ごとにまとまり、ドメインごとに独自のモジュールがあります。</p>

<table>
<tr><th>モジュール</th><th>役割</th></tr>
<tr><td><b>Usd</b></td><td>USD を作成・合成・読み込むための<b class="k">中心的なクライアント向けモジュール</b>。ステージの作成・オープン、プリム・プロパティ・メタデータ・合成アークを扱う汎用インターフェース</td></tr>
<tr><td><b>Sdf</b><br><span class="en">Scene Description Foundation</span></td><td>シーン記述をテキスト形式に<b>シリアライズ</b>する土台。シーン記述の一部を保存する<b class="k">レイヤー（SdfLayer）</b>を実装。<b>パス</b>の管理とレイヤー作成でよく使う</td></tr>
<tr><td><b>Gf</b><br><span class="en">Graphics Foundation</span></td><td>線形代数・基本的な数学演算・基本的な幾何などのグラフィックスの基礎クラス。アトリビュートの読み書きで使う <b>3D データ型</b>（例：<code>Gf.Vec3d</code>）</td></tr>
<tr><td><b>UsdGeom</b></td><td>ジオメトリのスキーマ</td></tr>
<tr><td><b>UsdShade</b></td><td>マテリアルとシェーダーのスキーマ</td></tr>
<tr><td><b>UsdPhysics</b></td><td>物理のシーン記述のスキーマ</td></tr>
</table>

<div class="box analogy"><span class="lbl">覚え方（補足）</span><b>Usd</b> は「合成後の世界（ステージ）」を見る窓、<b>Sdf</b> は「1枚のレイヤーとパス」という素材、<b>Gf</b> は「数学の道具箱」。前の章で使った <code>Usd.Stage</code> と <code>Sdf.Layer</code> の違いはここから来ています。</div>
"""

CH = dict(
    id="1-8", part=1, title="OpenUSD のモジュール", title_en="OpenUSD Modules",
    domains=["pipe", "cust", "model"],
    sources=[("OpenUSD Modules", "stage-setting/usd-modules.html")],
    learn=[
        "4つのコアパッケージ（base / usd / imaging / usdImaging）",
        "読み書きに必要なのは base と usd だけ",
        "Usd・Sdf・Gf の役割の違い",
        "スキーマドメインとスキーマモジュール（UsdGeom / UsdShade / UsdPhysics）",
    ],
    body=BODY,
    examples=[
        dict(title="例：Usd・Sdf・Gf・UsdGeom を1つのスクリプトで使い分ける", run=True, py='''
from pxr import Usd, Sdf, Gf, UsdGeom

# Usd：ステージ（合成後の世界）を作る
stage = Usd.Stage.CreateInMemory()

# Sdf：パスを組み立てる
path = Sdf.Path("/World").AppendChild("Ball")

# UsdGeom：ジオメトリのスキーマでプリムを定義
ball = UsdGeom.Sphere.Define(stage, path)

# Gf：3D の数学型（ベクトル）で値を渡す
UsdGeom.XformCommonAPI(ball).SetTranslate(Gf.Vec3d(1, 2, 3))

# Sdf：ルートレイヤー（Sdf.Layer）を取り出す
layer = stage.GetRootLayer()
print(type(stage).__module__, type(layer).__module__)
print(layer.ExportToString())
''', usda_title="出力されるレイヤー", usda='''
#usda 1.0

# Sdf.Path("/World") 由来のプリム（型なし）
def "World"
{
    # UsdGeom.Sphere で定義
    def Sphere "Ball"
    {
        # Gf.Vec3d(1, 2, 3) が double3 として保存
        double3 xformOp:translate = (1, 2, 3)
        uniform token[] xformOpOrder = ["xformOp:translate"]
    }
}
''', note="<code>World</code> は <code>Define</code> の途中で自動的に作られた親で、型なしの <code>def</code> になっています（補足）。"),
    ],
    widgets=[
        dict(kind="choice", title="🧰 このクラスはどのモジュール？",
             prompt="クラス名をタップ。",
             options=[
                 dict(label="Stage", html="<b>Usd</b>：<code>Usd.Stage</code>。合成済みのシーン。"),
                 dict(label="Layer", html="<b>Sdf</b>：<code>Sdf.Layer</code>。シーン記述の一部を保存。"),
                 dict(label="Path", html="<b>Sdf</b>：<code>Sdf.Path</code>。"),
                 dict(label="Vec3d / Matrix4d", html="<b>Gf</b>：<code>Gf.Vec3d</code> など 3D の数学型。"),
                 dict(label="Mesh / Xform / Sphere", html="<b>UsdGeom</b>：ジオメトリのスキーマ。"),
                 dict(label="Material / Shader", html="<b>UsdShade</b>：マテリアルとシェーダーのスキーマ。"),
                 dict(label="RigidBodyAPI", html="<b>UsdPhysics</b>：物理のスキーマ。"),
                 dict(label="ValueTypeNames", html="<b>Sdf</b>：<code>Sdf.ValueTypeNames.Float</code> など、アトリビュートの型名。"),
             ]),
        dict(kind="sorter", title="📦 抽象度の順に並べる（補足）", desc="「合成後の世界」に近いものを上に。",
             top="合成後（ステージ）側", bottom="土台（数学）側",
             items=[["Usd", "ステージ・プリム・合成"], ["Sdf", "レイヤー・パス・シリアライズ"], ["Gf", "ベクトル・行列・数学"]]),
    ],
    cards=[
        ["Usd", "Usd モジュール", "作成・合成・読み込みの中心。Stage や Prim。"],
        ["Sdf", "Scene Description Foundation", "レイヤーとパス、シリアライズの土台。"],
        ["Gf", "Graphics Foundation", "線形代数など。Vec3d・Matrix4d。"],
        ["Schema domain", "スキーマドメイン", "スキーマのまとまり。ドメインごとにモジュールがある。"],
        ["UsdGeom", "UsdGeom", "ジオメトリのスキーマモジュール。"],
        ["UsdShade", "UsdShade", "マテリアル・シェーダーのスキーマモジュール。"],
        ["UsdPhysics", "UsdPhysics", "物理のスキーマモジュール。"],
        ["pxr", "pxr 名前空間", "Python で from pxr import Usd のように使う。"],
    ],
    traps=[
        ("読み書きに imaging は不要", "USD データの作成・読み込みに必要なのは base と usd パッケージだけ。"),
        ("レイヤーは Sdf", "レイヤーを実装するのは Sdf（SdfLayer）。Usd ではない。"),
        ("パスも Sdf", "Sdf.Path。Usd.Path というクラスはない（補足）。"),
        ("Gf は数学", "Gf はグラフィックスの数学基礎。シェーダーやジオメトリのスキーマではない。"),
    ],
    quiz=[
        dict(d="Pipeline Development", en="Which core packages are sufficient to author and read USD data?", ja="USD データの作成と読み込みに十分なコアパッケージは？", o=[["usd and imaging", ""], ["usdImaging only", ""], ["All four packages are always required", ""], ["base and usd", ""]], a=3, x="原典：To author and read USD data, you only need the base and usd packages."),
        dict(d="Pipeline Development", en="Which module implements scene description layers and is commonly used for managing paths?", ja="レイヤーを実装し、パスの管理でよく使われるモジュールは？", o=[["Usd", ""], ["Gf", ""], ["Sdf", ""], ["UsdGeom", ""]], a=2, x="Sdf（scene description foundation）が SdfLayer と Sdf.Path を提供します。"),
        dict(d="Pipeline Development", en="You need a 3D vector type to set a translate value. Which module provides it?", ja="translate に渡す 3D ベクトル型を提供するモジュールは？", o=[["Sdf", ""], ["Gf", ""], ["Usd", ""], ["UsdShade", ""]], a=1, x="Gf（graphics foundation）の Gf.Vec3d など。"),
        dict(d="Customizing USD", en="How are schema modules organized?", ja="スキーマモジュールはどのようにまとめられている？", o=[["By schema domain, each in its own module such as UsdGeom", "UsdGeom などスキーマドメインごとのモジュール"], ["All schemas live together in a single shared Python module", "全スキーマが1つの共有 Python モジュールにまとまっている"], ["By file format, with one module per extension", "ファイル形式ごと（拡張子ごとに1モジュール）"], ["By renderer, with one module per Hydra delegate", "レンダラーごと（Hydra デリゲートごと）"]], a=0, x="Schemas are grouped into schema domains and each domain has its own module."),
        dict(d="Pipeline Development", en="Which module is the core client-facing module for creating or opening a stage?", ja="ステージの作成・オープンを担う中心的なクライアント向けモジュールは？", o=[["Sdf", ""], ["Gf", ""], ["Usd", ""], ["Tf", ""]], a=2, x="Usd が core client-facing module。"),
    ],
    summary=[
        "コアパッケージは base / usd / imaging / usdImaging。読み書きは base と usd で足りる",
        "<b>Usd</b>：ステージ・プリム・合成の中心",
        "<b>Sdf</b>：レイヤー（SdfLayer）・パス・シリアライズ",
        "<b>Gf</b>：ベクトル・行列などの数学",
        "スキーマはドメインごとのモジュール（UsdGeom / UsdShade / UsdPhysics）",
    ],
    new_terms="スキーマドメイン（Schema domain）／シリアライズ（Serialize）／コアパッケージ（Core package）",
    next="<p>第1部の8章目。次は第1部の最後、<b>1-9 メタデータ（Metadata）</b>です。</p>",
)
