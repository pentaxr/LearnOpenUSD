"""1-7 USD のファイル形式"""

BODY = r"""
<h3>何のためにあるのか</h3>
<p>同じシーンでも、人が読んで直したいときと、巨大なメッシュを速く読みたいときで、向いている保存形式が違います。テキストは読みやすいが重く、バイナリは速いが中が見えません。USD は両方の形式を用意し、さらに「中身がどちらでも同じ拡張子」の .usd と、配布用にまとめた .usdz を足して、用途ごとに選べるようにしています。どの形式でも、開いた後の扱いは同じです。</p>

<h3>4つのネイティブ形式</h3>
<p>OpenUSD には4つのネイティブなファイル形式があります。どれもメッシュ・カメラ・ライト・シェーダーなどの 3D シーンデータを保存・交換するために使われます。</p>
<div class="scroll-x"><table>
<tr><th>形式</th><th>中身</th><th>向いている用途</th></tr>
<tr><td><b>.usda</b></td><td>ASCII テキスト。<b class="k">人が読めて編集しやすい</b></td><td>手で編集・確認する小さなファイル。外部を参照するだけのステージなど</td></tr>
<tr><td><b>.usdc</b><br><span class="en">Crate Binary Format</span></td><td>圧縮バイナリ。メモリマッピングで高速に読める</td><td><b class="k">数値の多いデータ</b>（ジオメトリ）。読み込み時間とメモリを減らす</td></tr>
<tr><td><b>.usd</b></td><td>ASCII でもバイナリでもよい</td><td>中身の形式を後で変えても<b>参照（reference）が壊れない</b>。デバッグ時にバイナリ→テキストへ切り替えやすい</td></tr>
<tr><td><b>.usdz</b></td><td><b>非圧縮の zip アーカイブ</b>（atomic）。必要なアセットをまとめて1つに</td><td>完成したアセットの配布（メッシュ＋テクスチャを1ファイルで）。基本は読み取り専用。<b>XR 向け</b></td></tr>
</table></div>

<figure class="diagram">
<svg viewBox="0 0 340 150" role="img" aria-label="usd 拡張子はテキストでもバイナリでもよいので参照が壊れない">
 <g font-size="11">
  <rect x="10" y="10" width="130" height="40" rx="6" fill="#ebfbee" stroke="#76b900"/><text x="75" y="27" text-anchor="middle" fill="#1d2330">shot.usda</text><text x="75" y="42" text-anchor="middle" font-family="monospace" font-size="9.5" fill="#5b6475">@./chair.usd@ を参照</text>
  <path d="M140 30 H190" stroke="#76b900" stroke-width="2"/>
  <rect x="190" y="10" width="140" height="40" rx="6" fill="#e7f5ff" stroke="#1c7ed6"/><text x="260" y="34" text-anchor="middle" fill="#1d2330" font-weight="700">chair.usd</text>
  <rect x="190" y="70" width="65" height="30" rx="6" fill="#fff" stroke="#adb5bd"/><text x="222" y="89" text-anchor="middle" fill="#1d2330" font-size="10">中身：binary</text>
  <rect x="265" y="70" width="65" height="30" rx="6" fill="#fff" stroke="#adb5bd"/><text x="297" y="89" text-anchor="middle" fill="#1d2330" font-size="10">中身：text</text>
  <path d="M235 52 L222 68 M285 52 L297 68" stroke="#1c7ed6"/>
  <text x="170" y="130" text-anchor="middle" fill="#4e7a00" font-weight="700">どちらに切り替えても参照パスはそのまま</text>
 </g>
</svg>
<figcaption>図1　.usd の利点：中身の形式を変えても参照を張り替えなくてよい</figcaption>
</figure>

<div class="box trap"><span class="lbl">原典の注意</span>重いデータと軽いデータを分けるようになったら、<code>.usdc</code> と <code>.usda</code> を<b>明示的に</b>使うことも検討しましょう。<code>.usd</code> だと中身が分かりにくく（obfuscation）、意図せず巨大な <code>.usda</code> を作ってしまうことがあります。</div>

<h3>本番（production）での推奨</h3>
<ul>
<li>ジオメトリやシェーディングネットワークなど<b>データの重いレイヤーはバイナリ usdc</b>（拡張子 .usd で保存することも多い）。開くのが速く、メモリも少ない</li>
<li><b>usda テキストは小さな「インターフェース」レイヤー</b>（主に他ファイルを参照・サブレイヤーするだけ）と、デバッグや差分（diff）用に</li>
<li>まとめると「大きなデータは crate、テキストは軽い集約レイヤーに」</li>
</ul>
<p class="small muted">本書（と原典）は、読みやすさのため主に usda を使います。</p>

<h3>形式はプラグインで増やせる</h3>
<ul>
<li>すべての OpenUSD 形式は、レイヤーと合成にもとづく<b>階層的で拡張可能な</b>形式。非破壊編集・共同作業・ツール間の相互運用を支える</li>
<li>ほかの 3D 形式も<b class="k">ファイルフォーマットプラグイン（file format plugin）</b>でステージに読み込める。実は .usdc / .usd / .usda / .usdz 自体もファイルフォーマットプラグイン</li>
<li>Python では、ステージ作成時のファイル名の拡張子（.usdc / .usd / .usda / .usdz）で形式を選べる</li>
</ul>
"""

CH = dict(
    id="1-7", part=1, title="USD のファイル形式", title_en="OpenUSD File Formats",
    domains=["dx", "pipe", "dbg"],
    sources=[("OpenUSD File Formats", "stage-setting/usd-file-formats.html")],
    learn=[
        "4つのネイティブ形式：.usda / .usdc / .usd / .usdz",
        "それぞれの長所と使い分け（本番での推奨を含む）",
        ".usd 拡張子の利点と注意点",
        "ファイルフォーマットプラグインで他形式も読めること",
        "Python で形式を選んで保存・変換する方法",
    ],
    body=BODY,
    examples=[
        dict(title="例1：拡張子で形式が決まる", run=True, py='''
from pxr import Usd, UsdGeom

for ext in ["usda", "usdc", "usd"]:
    stage = Usd.Stage.CreateNew(f"sphere.{ext}")
    UsdGeom.Sphere.Define(stage, "/Sphere")
    stage.Save()
    # ファイル先頭のバイトとフォーマット ID を確認
    head = open(f"sphere.{ext}", "rb").read(8)
    fmt = stage.GetRootLayer().GetFileFormat().formatId
    print(f".{ext:5} head={head} format={fmt}")
''', usda_title="sphere.usda", usda='''
#usda 1.0           # テキスト形式の目印（先頭行）

def Sphere "Sphere"
{
}
''', note="出力のとおり、<code>.usd</code> で新規作成すると既定ではバイナリ（先頭が <code>PXR-USDC</code>）になりました（補足・実行確認済み）。"),
        dict(title="例2：バイナリをテキストに書き出して中身を見る（デバッグ）", run=True, files={}, py='''
from pxr import Usd, UsdGeom, Sdf

stage = Usd.Stage.CreateNew("heavy.usdc")
UsdGeom.Cube.Define(stage, "/Box")
stage.Save()

# バイナリのレイヤーを開き、usda として書き出す
layer = Sdf.Layer.FindOrOpen("heavy.usdc")
layer.Export("heavy_debug.usda")
print(open("heavy_debug.usda").read())
''', note="レイヤー単位の <code>Export</code> は、拡張子に合わせた形式で書き出します（補足）。コマンドラインの <code>usdcat</code> でも同じことができます。"),
        dict(title="例3：完成したアセットを .usdz にまとめる", run=True, files={"chair.usda": '#usda 1.0\ndef Xform "Chair"\n{\n    def Cube "Seat"\n    {\n    }\n}\n'}, py='''
from pxr import Usd, UsdUtils

# chair.usda と依存ファイルを1つのアーカイブに
ok = UsdUtils.CreateNewUsdzPackage("chair.usda", "chair.usdz")
print("packaged:", ok)

# usdz もそのままステージとして開ける
stage = Usd.Stage.Open("chair.usdz")
print([str(p.GetPath()) for p in stage.Traverse()])
''', note="<code>UsdUtils.CreateNewUsdzPackage</code> は原典外の補足 API です（usdz は後の章でも扱われます）。"),
    ],
    widgets=[
        dict(kind="choice", title="🗂 この場面ではどの形式？",
             prompt="場面を選んでください。",
             options=[
                 dict(label="数百万頂点のジオメトリ", html="<b>.usdc</b>（または中身が crate の .usd）：圧縮・メモリマップで速く、メモリも少ない。"),
                 dict(label="いくつかのファイルを参照するだけのショット", html="<b>.usda</b>：小さく、人が読めて差分も取りやすい「インターフェース」レイヤー。"),
                 dict(label="スマホの AR でメッシュとテクスチャを配る", html="<b>.usdz</b>：必要なアセットを1つにまとめた読み取り専用アーカイブ。XR に最適。"),
                 dict(label="後で中身をテキスト⇔バイナリで切り替えたい", html="<b>.usd</b>：中身の形式を変えても参照が壊れない。"),
                 dict(label="まだ編集中のアセットを共有", html="<b>.usdz は避ける</b>：原典「編集中なら usdz は使わない」。.usda / .usdc で。"),
             ]),
    ],
    cards=[
        ["USDA", "USDA（テキスト）", "ASCII の人が読める形式。小さなファイル・デバッグ向け。"],
        ["USDC / Crate", "USDC（クレート・バイナリ）", "圧縮バイナリ。メモリマップで高速。重いデータ向け。"],
        [".usd", ".usd", "テキストでもバイナリでもよい。参照を壊さず中身を切り替え可。"],
        ["USDZ", "USDZ", "非圧縮 zip のアーカイブ。配布用・読み取り専用・XR 向け。"],
        ["File Format Plugin", "ファイルフォーマットプラグイン", "他形式を USD として読めるようにする仕組み。"],
        ["Memory mapping", "メモリマッピング", "ファイルを直接メモリに対応づけて高速に読む技術。"],
        ["Interface layer", "インターフェースレイヤー", "主に他ファイルを参照するだけの小さなレイヤー。"],
        ["usdcat", "usdcat（補足）", "USD ファイルを表示・変換するコマンドラインツール。"],
    ],
    traps=[
        ("USDZ は圧縮されていない", "USDZ は<b>非圧縮</b>の zip。「圧縮アーカイブ」は誤り。圧縮バイナリなのは USDC。"),
        ("USDZ は編集用ではない", "完成品の配布向けで、基本は読み取り専用。"),
        (".usd は形式ではなく『どちらでも』", ".usd はテキストでもバイナリでもよい。参照を張り替えずに中身を変えられるのが利点。"),
        ("本番で重いデータはバイナリ", "ジオメトリなどは usdc、usda は軽い集約レイヤーとデバッグに。"),
        ("ネイティブ形式もプラグイン", ".usda / .usdc / .usd / .usdz 自体もファイルフォーマットプラグインとして実装されている。"),
    ],
    quiz=[
        dict(d="Data Exchange", en="Which format should you prefer for a layer that contains millions of mesh points?", ja="数百万の頂点を含むレイヤーに向く形式は？", o=[[".usda (human-readable text)", "テキスト形式の .usda"], [".usdz (zip package)", "zip パッケージの .usdz"], [".usdc (crate binary)", "バイナリの .usdc（crate）"], [".obj through a file format plugin", "プラグイン経由の .obj"]], a=2, x="数値の多いデータは crate バイナリ。開くのが速くメモリも少ない。"),
        dict(d="Data Exchange", en="Which statement about USDZ is correct?", ja="USDZ について正しいのは？", o=[["An uncompressed zip archive for shipping assets", "アセット配布用の非圧縮 zip アーカイブ"], ["It is a compressed binary layer format for editing", "編集用の圧縮バイナリのレイヤー形式"], ["It is the best choice for assets still being edited", "編集中のアセットに最適な形式"], ["It is a package that may contain only text layers", "テキストレイヤーしか入らないパッケージ"]], a=0, x="USDZ は非圧縮 zip。編集中には使わない。"),
        dict(d="Pipeline Development", en="What is the main advantage of using the .usd extension instead of .usda or .usdc?", ja=".usda や .usdc ではなく .usd を使う主な利点は？", o=[["The file is always smaller than either alternative", "どちらよりも常にファイルが小さい"], ["You can switch text/binary without breaking references", "参照を壊さずにテキストとバイナリを切り替えられる"], ["It loads faster than a crate file of the same scene", "同じシーンの crate より速く読める"], ["It can store texture images inline inside the layer itself", "テクスチャ画像をレイヤー内に直接埋め込める"]], a=1, x="原典：we can change the underlying format at any point without breaking references."),
        dict(d="Debugging and Troubleshooting", en="A colleague hands you a binary .usd asset that renders incorrectly. What is a quick first step to inspect it?", ja="表示がおかしいバイナリの .usd を渡された。まず中身を見る手早い方法は？", o=[["Rename it to .usdz and open it again", "拡張子を .usdz にして開き直す"], ["Inspect the raw bytes in a hex editor", "16進エディタで生のバイトを見る"], ["Reference it again as a payload instead", "ペイロードとして参照し直す"], ["Convert it to ASCII (.usda) and read it", "ASCII（.usda）に変換して読む"]], a=3, x="原典：binary can easily be changed to ASCII to take a look at what might be causing the issue."),
        dict(d="Customizing USD", en="How can a non-USD 3D format be loaded directly onto a USD stage?", ja="USD 以外の 3D 形式をステージに直接読み込むには？", o=[["Only by converting it to .usda first", "先に .usda へ変換するしかない"], ["Through a file format plugin", "ファイルフォーマットプラグインで"], ["By packaging it in USDZ", "USDZ に入れる"], ["It is not possible", "不可能"]], a=1, x="ファイルフォーマットプラグインを実装すれば、どんなデータ提供者も USD を「話せる」ようになります。"),
    ],
    summary=[
        ".usda＝テキスト（小さい・読める）、.usdc＝crate バイナリ（重いデータ向け）",
        ".usd＝どちらでも可。参照を壊さず中身を変えられる",
        ".usdz＝非圧縮 zip のアーカイブ。完成品の配布・XR 向け・読み取り専用",
        "本番では重いデータは usdc、usda は軽い集約レイヤーとデバッグに",
        "形式はファイルフォーマットプラグインで拡張できる（ネイティブ形式もプラグイン）",
    ],
    new_terms="クレート（Crate）／ファイルフォーマットプラグイン（File Format Plugin）／インターフェースレイヤー（Interface layer）／メモリマッピング",
    next="<p>第1部の7章目。次は <b>1-8 OpenUSD のモジュール</b>（Usd / Sdf / Gf）です。</p>",
)
