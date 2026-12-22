"""0-1 OpenUSD とは"""

BODY = r"""
<h3>OpenUSD は何のためのもの？</h3>
<p>OpenUSD（Universal Scene Description）は、Pixar が開発したオープンソースのフレームワークです。3D シーンを<b class="k">記述し（describe）、合成し（compose）、シミュレーションし、共同作業する</b>ためのものです。もとは Pixar のアニメーション制作パイプライン用に作られましたが、今では業界をまたぐ標準になり、デジタルツイン（Digital Twin）や 3D 世界の AI 開発にも使われています。</p>

<h3>中心にある課題</h3>
<p>複雑な 3D シーンを大勢で扱うと、「誰かの作業が誰かの作業を上書きしてしまう」問題が起きます。OpenUSD は、<b class="k">複数チームが同じシーンの別々の側面を、破壊的な衝突なしに同時に作業できる</b>統一的な枠組みを用意することで、この問題に答えます。</p>

<figure class="diagram">
<svg viewBox="0 0 340 210" role="img" aria-label="3チームの作業がレイヤーとして重なり1つのシーンになる図">
 <g font-size="11">
  <rect x="10" y="10" width="96" height="34" rx="6" fill="#e7f5ff" stroke="#1c7ed6"/><text x="58" y="31" text-anchor="middle" fill="#1d2330">モデリング</text>
  <rect x="122" y="10" width="96" height="34" rx="6" fill="#fff4e6" stroke="#e8590c"/><text x="170" y="31" text-anchor="middle" fill="#1d2330">アニメーション</text>
  <rect x="234" y="10" width="96" height="34" rx="6" fill="#f3f0ff" stroke="#7048e8"/><text x="282" y="31" text-anchor="middle" fill="#1d2330">ライティング</text>
  <g stroke="#76b900" stroke-width="2"><line x1="58" y1="46" x2="58" y2="74"/><line x1="170" y1="46" x2="170" y2="74"/><line x1="282" y1="46" x2="282" y2="74"/></g>
  <rect x="30" y="76" width="280" height="22" rx="4" fill="#f3f0ff" stroke="#7048e8"/><text x="170" y="91" text-anchor="middle" fill="#1d2330">lighting.usda（レイヤー）</text>
  <rect x="30" y="100" width="280" height="22" rx="4" fill="#fff4e6" stroke="#e8590c"/><text x="170" y="115" text-anchor="middle" fill="#1d2330">anim.usda（レイヤー）</text>
  <rect x="30" y="124" width="280" height="22" rx="4" fill="#e7f5ff" stroke="#1c7ed6"/><text x="170" y="139" text-anchor="middle" fill="#1d2330">model.usda（レイヤー）</text>
  <path d="M170 150 v18" stroke="#76b900" stroke-width="2"/>
  <rect x="80" y="170" width="180" height="32" rx="8" fill="#ebfbee" stroke="#76b900" stroke-width="2"/><text x="170" y="191" text-anchor="middle" font-weight="700" fill="#1d2330">合成された1つのシーン</text>
 </g>
</svg>
<figcaption>図1　各チームの変更はレイヤーとして重なり、元データを壊さずに合成される</figcaption>
</figure>

<h3>3つの主要な能力（Key Capabilities）</h3>
<table>
<tr><th>能力</th><th>中身</th></tr>
<tr><td><b>非破壊コラボレーション</b><br><span class="en">Non-Destructive Collaboration</span></td><td>複数のアーティストやチームが、互いの作業を上書きせずに同じシーンへ貢献できる。変更は<b class="k">レイヤーとして重ねて合成</b>され、元データは残ったまま反復的に改善できる。</td></tr>
<tr><td><b>モジュール性とスケーラビリティ</b><br><span class="en">Modularity and Scalability</span></td><td>シーンを再利用できる部品から組み立てられる。部品は参照（reference）・インスタンス化（instance）・プロジェクト間で共有できる。単純なアセット（Asset）から、何百万ものオブジェクトを持つ巨大な仮想世界まで対応する。</td></tr>
<tr><td><b>アプリ間の相互運用性</b><br><span class="en">Cross-Application Interoperability</span></td><td>異なる 3D アプリ間の<b class="k">共通言語</b>として働き、モデリング・アニメーション・ライティング・レンダリングのツール間でデータを流せる。</td></tr>
</table>

<div class="box analogy"><span class="lbl">たとえ（補足）</span>Git が「複数人のソースコード編集を壊さずに重ねる」仕組みだとすると、USD は「3D シーンの編集を壊さずに重ねる」仕組みです。ただし Git のような差分マージではなく、<b>強さの順序（strength ordering）</b>というルールで「どの意見が勝つか」を決める点が違います（第3部で学びます）。</div>

<h3>このテキストの進み方</h3>
<p>原典 Learn OpenUSD は、基本的な構成要素から始めて、高度な合成（Composition）テクニックへと段階的に進みます。各レッスンには実例と Python コードがついています。本書もこの順番に沿って進み、各章に試験対策を加えています。</p>
<div class="box note"><span class="lbl">補足：USD は「ただのファイル形式」ではない</span>原典の認定試験ページでは「USD は単なるファイル形式ではなく、既存ファイルを .usd に置き換えるだけではパイプラインにならない」と強調されています。試験でも「フォーマット変換」ではなく「シーン記述と合成のフレームワーク」として問われます。</div>
"""

CH = dict(
    id="0-1", part=0, title="OpenUSD とは", title_en="What Is OpenUSD?",
    domains=["agg", "dx", "vis"],
    sources=[("What Is OpenUSD?", "what-openusd/index.html")],
    learn=[
        "OpenUSD（Universal Scene Description）が何のために作られたか",
        "OpenUSD が解決する中心的な課題：<b class=\"k\">大勢で同じシーンを壊さずに作業する</b>",
        "3つの主要な能力：非破壊コラボレーション／モジュール性とスケーラビリティ／アプリ間の相互運用性",
        "最小の usda と Python で「レイヤーを重ねる」感覚をつかむ（補足）",
    ],
    body=BODY,
    code_lead="<p>原典のこのページにはコードがありません。ここでは<b>補足</b>として、非破壊コラボレーションの最小例を示します（usd-core で実行確認済み）。詳しい API は次の章から学びます。</p>",
    examples=[
        dict(title="補足：2人の作業をレイヤーで重ねる", run=True, py='''
from pxr import Usd, Sdf

# モデラーのレイヤー：球を作り、半径 1
model = Sdf.Layer.CreateNew("model.usda")
stage = Usd.Stage.Open(model)
ball = stage.DefinePrim("/Ball", "Sphere")
ball.GetAttribute("radius").Set(1.0)
model.Save()

# ショット担当のレイヤー：model.usda を下に敷き、
# 半径だけを 2 に上書き（model.usda は変更しない）
shot = Sdf.Layer.CreateNew("shot.usda")
shot.subLayerPaths.append("./model.usda")
stage = Usd.Stage.Open(shot)
stage.OverridePrim("/Ball").CreateAttribute(
    "radius", Sdf.ValueTypeNames.Double).Set(2.0)
shot.Save()

# 合成結果は 2、元の model.usda は 1 のまま
print("composed radius:", stage.GetPrimAtPath("/Ball").GetAttribute("radius").Get())
print(open("model.usda").read())
''', usda_title="shot.usda（ショット担当のレイヤー）", usda='''
#usda 1.0
(
    # 下に敷くレイヤー（モデラーの作業）
    subLayers = [
        @./model.usda@
    ]
)

# over＝「定義はせず、上書きだけする」
over "Ball"
{
    # 半径だけ 2 に変える
    double radius = 2
}
''', note="ショット担当は <code>model.usda</code> に一切触れずに、合成結果だけを変えています。これが「非破壊（non-destructive）」です。<code>over</code> の意味は 3-3 指定子（Specifiers）で学びます。"),
    ],
    widgets=[
        dict(kind="layers", title="🧩 2人の作業を重ねる：レイヤーのオン/オフ",
             desc="shot.usda を外すと、合成結果の半径が model.usda の値に戻ります。元データは消えていません。",
             root="stage", rootFile="model.usda",
             layers=[
                 dict(file="shot.usda", vals={"/Ball": {"radius": "2"}}),
                 dict(file="model.usda", prims={"/Ball": "Sphere"}, vals={"/Ball": {"radius": "1"}}),
             ]),
        dict(kind="choice", title="🧭 3つの能力：どの場面の話？",
             prompt="場面を選ぶと、どの能力が効いているかが出ます。",
             options=[
                 dict(label="照明担当とアニメ担当が同時作業", html="<b>Non-Destructive Collaboration</b>：それぞれが自分のレイヤーに書き、合成で重ねる。互いのファイルを上書きしない。"),
                 dict(label="同じ椅子を工場に1万個", html="<b>Modularity and Scalability</b>：部品を参照・インスタンス化して再利用し、巨大なシーンまで拡張する。"),
                 dict(label="DCC からレンダラーへ受け渡し", html="<b>Cross-Application Interoperability</b>：USD を共通言語にして、モデリング→ライティング→レンダリングのツール間でデータを流す。"),
             ]),
    ],
    cards=[
        ["OpenUSD / USD", "ユニバーサル・シーン・ディスクリプション", "Pixar 発のオープンソース 3D シーン記述・合成フレームワーク。"],
        ["Scene Description", "シーン記述", "シーンに何があり、どんな値を持つかをデータとして書いたもの。"],
        ["Non-Destructive Collaboration", "非破壊コラボレーション", "互いの作業を上書きせず、レイヤーを重ねて合成する共同作業。"],
        ["Modularity", "モジュール性", "再利用できる部品からシーンを組み立てる性質。"],
        ["Scalability", "スケーラビリティ", "小さなアセットから何百万オブジェクトの世界まで拡張できる性質。"],
        ["Interoperability", "相互運用性", "異なるアプリ間で共通言語としてデータを流せること。"],
        ["Asset", "アセット", "再利用・参照される単位のデータ（例：車、椅子）。"],
        ["Digital Twin", "デジタルツイン", "現実の工場や設備を 3D で再現しシミュレーションするもの。"],
    ],
    traps=[
        ("USD ≠ 単なるファイル形式", "「既存ファイルを .usd に置き換えれば USD パイプラインになる」は誤り。USD は記述・合成・共同作業のためのフレームワーク。"),
        ("非破壊＝元データを残す", "非破壊コラボレーションは「変更をレイヤーとして重ねる」こと。元のレイヤーを直接書き換えるのではない。"),
        ("能力の取り違え", "部品の再利用・インスタンス化は Modularity and Scalability、ツール間の受け渡しは Interoperability、同時作業は Non-Destructive Collaboration。"),
    ],
    quiz=[
        dict(d="Content Aggregation", en="What fundamental challenge does OpenUSD primarily address?", ja="OpenUSD が主に解決する根本的な課題は？", o=[["Compressing large meshes so they can stream to game engines in real time on any device", "大きなメッシュを圧縮し、どの端末のゲームエンジンへもリアルタイム配信する"], ["Replacing every proprietary DCC file format with one shared binary format", "すべての独自DCC形式を、共通の1つのバイナリ形式に置き換える"], ["Providing a production-quality real-time path tracer for all applications", "全アプリ向けに本番品質のリアルタイムパストレーサーを提供する"], ["Letting many teams work on the same complex scene at once without destructive conflicts", "複数チームが同じ複雑なシーンを、破壊的な衝突なく同時に作業できるようにする"]], a=3, x="原典の Core Purpose そのもの。B は「USD はただのファイル形式ではない」のひっかけ。"),
        dict(d="Composition", en="How does OpenUSD preserve the original data while multiple artists contribute to one scene?", ja="複数のアーティストが1つのシーンに貢献しても、元データが保たれるのはなぜ？", o=[["Changes are layered and composed together", "変更がレイヤーとして重ねられ、合成されるから"], ["Each save creates a full copy of the scene", "保存ごとにシーン全体を複製するから"], ["Files are locked so only one artist can edit at a time", "ファイルロックで一度に1人しか編集できないから"], ["Edits are merged line-by-line like a text diff", "テキスト差分のように行単位でマージするから"]], a=0, x="変更はレイヤーとして重ねて合成されます。D の行単位マージは Git の発想で、USD は強さの順序で勝つ意見を決めます。"),
        dict(d="Data Exchange", en="Which key capability allows data to flow between modeling, animation, lighting, and rendering tools?", ja="モデリング・アニメ・ライティング・レンダリングのツール間でデータを流せる能力は？", o=[["Scenegraph instancing of prototypes", "プロトタイプのシーングラフ・インスタンシング"], ["Cross-application interoperability", "アプリ間の相互運用性"], ["Non-destructive layered collaboration", "レイヤーによる非破壊コラボレーション"], ["Value clips for animation caches", "アニメーションキャッシュ用のバリュークリップ"]], a=1, x="USD がツール間の共通言語になる＝Cross-Application Interoperability。"),
        dict(d="Content Aggregation", en="A scene must scale from a single prop to a virtual world with millions of objects by reusing components. Which capability does this describe?", ja="部品の再利用で、小道具1つから何百万オブジェクトの世界まで拡張したい。どの能力？", o=[["Cross-application interoperability", "アプリ間の相互運用性"], ["Hydra-based viewport rendering", "Hydra によるビューポート描画"], ["Modularity and scalability", "モジュール性とスケーラビリティ"], ["Session layers for temporary edits", "一時的な編集のためのセッションレイヤー"]], a=2, x="参照・インスタンス化・共有による再利用は Modularity and Scalability。"),
        dict(d="Pipeline Development", en="Which organization originally developed USD?", ja="USD を最初に開発したのは？", o=[["NVIDIA Corporation", "NVIDIA"], ["Pixar Animation Studios", "Pixar"], ["The Khronos Group", "Khronos Group"], ["Autodesk Media & Entertainment", "Autodesk"]], a=1, x="Pixar のアニメ制作パイプラインから生まれました。NVIDIA は Learn OpenUSD と認定試験を提供しています。Khronos は glTF の策定団体。"),
    ],
    summary=[
        "OpenUSD は 3D シーンを<b>記述・合成・シミュレーション・共同作業</b>するための Pixar 発オープンソース",
        "中心課題：多数のチームが同じシーンを<b>壊さずに同時作業</b>すること",
        "能力1：非破壊コラボレーション（変更はレイヤーとして重ねる）",
        "能力2：モジュール性とスケーラビリティ（参照・インスタンス・共有）",
        "能力3：アプリ間の相互運用性（ツール間の共通言語）",
    ],
    new_terms="シーン記述（Scene Description）／非破壊コラボレーション（Non-Destructive Collaboration）／相互運用性（Interoperability）／デジタルツイン（Digital Twin）／アセット（Asset）",
    next="<p>本書の入口です。次は <b>0-2 認定試験ガイド</b>で試験の形式と範囲を確認し、その後 第1部 Setting the Stage に入ります。</p>",
)
