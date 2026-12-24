"""4-12 Hydra"""

BODY = r"""
<h3>何に困っていたのか</h3>
<p>シーンの形式とレンダラーが1対1で結びついていると、新しいレンダラーを使うたびに、シーンの読み込みから作り直す必要があります。USD のシーンを Storm でも Arnold でも RenderMan でも描きたいなら、間に共通の窓口が欲しくなります。</p>
<p>Hydra はその窓口です。<b>シーンの側（シーンデリゲート）</b>がデータを渡し、<b>真ん中（レンダーインデックス）</b>が変更を追いかけ、<b>描く側（レンダーデリゲート）</b>が絵にします。真ん中の形が決まっているので、シーンの種類とレンダラーを自由に組み合わせられます。</p>

<h3>Hydra とは</h3>
<p>Hydra は、OpenUSD に含まれる<b>レンダリングのアーキテクチャ</b>です。大きな 3D シーンを描画するための、高性能でスケーラブルで拡張可能なしくみで、USD のような<b>シーン記述のデータ</b>と、OpenGL や DirectX のような<b>レンダリングのバックエンド</b>の<b class="k">橋渡し</b>をします。</p>
<p>オープンで拡張可能なので、Arnold や RenderMan など多くのレンダラーに対応します。OpenUSD 付属の <b>HdStorm</b> を使えば、開発者はすぐにデータを可視化できます。</p>

<h3>3つの部品</h3>
<figure class="diagram">
<svg viewBox="0 0 340 200" role="img" aria-label="Hydra の構成">
 <defs><marker id="hyA" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#5b6475"/></marker></defs>
 <g font-size="11" text-anchor="middle">
  <rect x="10" y="10" width="100" height="44" rx="8" fill="#f8f9fa" stroke="#adb5bd"/><text x="60" y="30" fill="#1d2330" font-weight="700">USD ステージ</text><text x="60" y="46" fill="#5b6475" font-size="10">シーンデータ</text>
  <rect x="10" y="74" width="100" height="50" rx="8" fill="#ebfbee" stroke="#76b900" stroke-width="2"/><text x="60" y="94" fill="#1d2330" font-weight="700">シーン</text><text x="60" y="108" fill="#1d2330" font-weight="700">デリゲート</text><text x="60" y="120" fill="#4e7a00" font-size="9.5">シーン情報を提供</text>
  <rect x="120" y="74" width="100" height="50" rx="8" fill="#e7f5ff" stroke="#1c7ed6" stroke-width="2"/><text x="170" y="94" fill="#1d2330" font-weight="700">レンダー</text><text x="170" y="108" fill="#1d2330" font-weight="700">インデックス</text><text x="170" y="120" fill="#1c7ed6" font-size="9.5">変更を追跡・管理</text>
  <rect x="230" y="74" width="100" height="50" rx="8" fill="#fff4e6" stroke="#e8590c" stroke-width="2"/><text x="280" y="94" fill="#1d2330" font-weight="700">レンダー</text><text x="280" y="108" fill="#1d2330" font-weight="700">デリゲート</text><text x="280" y="120" fill="#e8590c" font-size="9.5">最終画像を作る</text>
  <path d="M60 54 V72" stroke="#5b6475" marker-end="url(#hyA)"/><path d="M110 99 H118" stroke="#5b6475" marker-end="url(#hyA)"/><path d="M220 99 H228" stroke="#5b6475" marker-end="url(#hyA)"/>
  <g font-size="10"><rect x="200" y="140" width="60" height="22" rx="5" fill="#fff" stroke="#e8590c"/><text x="230" y="155" fill="#1d2330">HdStorm</text>
  <rect x="265" y="140" width="65" height="22" rx="5" fill="#fff" stroke="#e8590c"/><text x="297" y="155" fill="#1d2330">HdEmbree</text>
  <rect x="200" y="168" width="60" height="22" rx="5" fill="#fff" stroke="#e8590c"/><text x="230" y="183" fill="#1d2330">HdTiny</text>
  <rect x="265" y="168" width="65" height="22" rx="5" fill="#fff" stroke="#e8590c" stroke-dasharray="3 2"/><text x="297" y="183" fill="#1d2330">他社製</text></g>
  <path d="M280 124 V138" stroke="#e8590c" stroke-dasharray="3 2"/>
  <text x="95" y="160" fill="#5b6475" font-size="10.5">レンダーデリゲートは</text><text x="95" y="175" fill="#5b6475" font-size="10.5">プラグインで差し替え可能</text>
 </g>
</svg>
<figcaption>図1　シーンデリゲート → レンダーインデックス → レンダーデリゲート</figcaption>
</figure>
<ul>
<li><b>シーンデリゲート（scene delegate）</b>：シーンの情報を提供する</li>
<li><b>レンダーインデックス（render index）</b>：変更を追跡し、シーンを管理する</li>
<li><b>レンダーデリゲート（render delegate）</b>：レンダーインデックスとシーンデリゲートを使って最終画像を作る</li>
</ul>

<h3>しくみ</h3>
<p>Hydra は1つ以上のシーンデリゲート（シーンデータの階層的な表現）を、<b>抽象的な描画可能シーン</b>に変換します。レンダーデリゲートはそれを使って、特定のバックエンド向けの描画命令を作ります。これにより<b class="k">シーンデータとレンダリングのバックエンドが切り離され</b>、柔軟さと拡張性が生まれます。</p>
<ul>
<li>レンダーデリゲートは<b>プラグイン</b>。独自のバックエンドを作ったり既存のものを拡張したりできる</li>
<li><b>HdStorm</b>：OpenUSD 付属のリアルタイム（OpenGL / Metal / Vulkan）のレンダーデリゲート。<b>usdview</b> などが使う</li>
<li><b>HdTiny</b> と <b>HdEmbree</b>：レンダーデリゲートの実装例として付属</li>
<li>ラスタライズやレイトレーシングなど、さまざまな手法に対応</li>
</ul>
<div class="box note"><span class="lbl">補足</span>pip の usd-core には Hydra の描画モジュール（UsdImagingGL など）が含まれていないため、このテキストでは描画そのものは実行していません。下の Python 例は、シーンデリゲートが描画のために読む「描画に関わる情報」（可視性・purpose・境界）を usd-core で確かめるものです。</div>
"""

CH = dict(
    id="4-12", part=4, title="Hydra", title_en="Hydra",
    domains=["vis", "cust", "pipe"],
    sources=[("Hydra", "beyond-basics/hydra.html")],
    learn=[
        "Hydra＝シーンデータとレンダリングのバックエンドをつなぐアーキテクチャ",
        "シーンデリゲート・レンダーインデックス・レンダーデリゲート",
        "レンダーデリゲートはプラグイン（HdStorm / HdTiny / HdEmbree）",
        "データとバックエンドの分離による拡張性",
    ],
    body=BODY,
    examples=[
        dict(title="補足：描画に関わる情報を問い合わせる", run=True, py='''
from pxr import Usd, UsdGeom

stage = Usd.Stage.CreateInMemory()
world = UsdGeom.Xform.Define(stage, "/World")
cube = UsdGeom.Cube.Define(stage, "/World/Cube")
proxy = UsdGeom.Sphere.Define(stage, "/World/Proxy")
proxy.CreatePurposeAttr(UsdGeom.Tokens.proxy)      # プロキシ用
hidden = UsdGeom.Cone.Define(stage, "/World/Hidden")
hidden.MakeInvisible()                              # 不可視

for prim in stage.Traverse():
    img = UsdGeom.Imageable(prim)
    if not img:
        continue
    print(f"{prim.GetPath()}: visibility={img.ComputeVisibility()} purpose={img.ComputePurpose()}")

bbox = UsdGeom.BBoxCache(Usd.TimeCode.Default(), [UsdGeom.Tokens.default_])
print("World bound:", bbox.ComputeWorldBound(world.GetPrim()).ComputeAlignedRange())
''', usda_title="描画に関わる属性（例）", usda='''
def Xform "World"
{
    # 既定：visible / purpose default
    def Cube "Cube"
    {
    }
    def Sphere "Proxy"
    {
        # 軽い表示用。レンダラーが選ぶ
        uniform token purpose = "proxy"
    }
    def Cone "Hidden"
    {
        # 描画しない（合成はされる）
        token visibility = "invisible"
    }
}
''', note="Hydra の描画は usdview などで確認できます（usd-core には含まれません）。"),
    ],
    api_table="""<div class="box note"><span class="lbl">用語の早見表</span><div class="scroll-x"><table>
<tr><th>名前</th><th>役割</th></tr>
<tr><td>Scene delegate</td><td>シーンの情報を提供（USD なら UsdImaging）</td></tr>
<tr><td>Render index</td><td>変更の追跡とシーン管理</td></tr>
<tr><td>Render delegate</td><td>バックエンド向けの描画命令を作り最終画像へ</td></tr>
<tr><td>HdStorm</td><td>付属のリアルタイムレンダーデリゲート（usdview）</td></tr>
<tr><td>HdTiny / HdEmbree</td><td>実装例のレンダーデリゲート</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="choice", title="🧩 Hydra のどの部品？", desc="役割を選ぶと、担当する部品が分かります。",
             prompt="この仕事をするのは…", start=0,
             options=[
                 dict(label="USD のシーン情報を渡す", html="<b>シーンデリゲート</b>：シーンデータの階層的な表現を Hydra に提供する。"),
                 dict(label="何が変わったか追跡する", html="<b>レンダーインデックス</b>：変更を追跡し、シーンを管理する。"),
                 dict(label="GPU やレイトレーサーで画像を作る", html="<b>レンダーデリゲート</b>：バックエンド固有の描画命令を作る。HdStorm・HdEmbree・Arnold など、プラグインで差し替え可能。"),
                 dict(label="usdview の標準のビューポート", html="<b>HdStorm</b>：OpenGL / Metal / Vulkan のリアルタイムのレンダーデリゲート。"),
             ]),
    ],
    cards=[
        ["Hydra", "Hydra", "シーンデータと描画バックエンドの橋渡しをするアーキテクチャ。"],
        ["Scene delegate", "シーンデリゲート", "シーンの情報を提供する。"],
        ["Render index", "レンダーインデックス", "変更を追跡しシーンを管理する。"],
        ["Render delegate", "レンダーデリゲート", "最終画像を作る。プラグイン。"],
        ["HdStorm", "HdStorm", "付属のリアルタイムレンダーデリゲート。usdview で使う。"],
        ["HdEmbree / HdTiny", "HdEmbree / HdTiny", "実装例として付属するレンダーデリゲート。"],
    ],
    traps=[
        ("Hydra はレンダラーそのものではない", "アーキテクチャ。実際に描くのはレンダーデリゲート。"),
        ("部品の役割を混同しない", "情報を出す＝シーンデリゲート、変更管理＝レンダーインデックス、画像＝レンダーデリゲート。"),
        ("HdStorm の用途", "リアルタイム（OpenGL / Metal / Vulkan）。usdview のビューポート。"),
        ("拡張はプラグイン", "独自のバックエンドはレンダーデリゲートのプラグインとして作る。"),
    ],
    quiz=[
        dict(d="Visualization", en="Which Hydra component produces the final image for a specific backend?", ja="特定のバックエンド向けに最終画像を作る Hydra の部品は？", o=[["Scene delegate", "シーンデリゲート"], ["Render index", "レンダーインデックス"], ["Render delegate", "レンダーデリゲート"], ["Stage cache", "ステージキャッシュ"]], a=2, x="the render delegate ... create the final image."),
        dict(d="Visualization", en="What is the role of the render index?", ja="レンダーインデックスの役割は？", o=[["Tracks changes and manages the scene", "変更を追跡しシーンを管理する"], ["Provides the scene data to Hydra's renderer", "Hydra のレンダラーにシーンデータを渡す"], ["Compiles shaders for the GPU", "GPU 用にシェーダーをコンパイルする"], ["Resolves asset paths to files", "アセットパスをファイルに解決する"]], a=0, x="three main parts のうちの2番目。"),
        dict(d="Visualization", en="Which render delegate ships with OpenUSD and is used by usdview for real-time display?", ja="OpenUSD 付属で usdview のリアルタイム表示に使われるレンダーデリゲートは？", o=[["HdEmbree", ""], ["Arnold", ""], ["HdTiny", ""], ["HdStorm", ""]], a=3, x="HdStorm（OpenGL/Metal/Vulkan）。"),
        dict(d="Customizing USD", en="How do you add support for a new rendering backend in Hydra?", ja="Hydra に新しい描画バックエンドを足すには？", o=[["Modify the USD file format itself", "USD のファイル形式そのものを変える"], ["Implement a render delegate plugin", "レンダーデリゲートを実装"], ["Write a new composition arc", "新しい合成アークを作る"], ["Change the scene delegate only", "シーンデリゲートだけ変える"]], a=1, x="Hydra supports various render delegate plugins."),
        dict(d="Visualization", en="What key benefit does Hydra's architecture provide?", ja="Hydra のアーキテクチャの主な利点は？", o=[["It decouples scene data from the renderer", "シーンデータとレンダラーを切り離す"], ["It stores scene data on disk for reuse", "シーンデータを再利用のためディスクに保存する"], ["It replaces composition with a scene index", "合成をシーンインデックスで置き換える"], ["It supports rasterization renderers only", "ラスタライズのレンダラーだけに対応する"]], a=0, x="allowing for flexibility and extensibility."),
        dict(d="Visualization", en="Which render delegates ship with OpenUSD as implementation examples?", ja="実装例として付属するレンダーデリゲートは？", o=[["RenderMan and Arnold", ""], ["HdStorm only", ""], ["HdTiny and HdEmbree", ""], ["Cycles", ""]], a=2, x="It also ships with HdTiny and HdEmbree."),
    ],
    summary=[
        "Hydra＝シーンデータと描画バックエンドの橋渡し",
        "シーンデリゲート（情報）→ レンダーインデックス（変更管理）→ レンダーデリゲート（画像）",
        "レンダーデリゲートはプラグイン。HdStorm（usdview）、HdTiny / HdEmbree（例）",
        "ラスタライズもレイトレーシングも。データとバックエンドの分離が強み",
    ],
    new_terms="シーンデリゲート（Scene delegate）／レンダーインデックス（Render index）／レンダーデリゲート（Render delegate）",
    next="<p>第4部の12章目。次は <b>4-13 単位（Units）</b>で第4部が終わります。</p>",
)
