"""7-1 データ交換とは（モジュール概要・What Is Data Exchange?・Anatomy of a Converter）"""
import importlib.util
from pathlib import Path
_s = importlib.util.spec_from_file_location("_obj2usd", Path(__file__).with_name("_obj2usd.py"))
O = importlib.util.module_from_spec(_s); _s.loader.exec_module(O)

BODY = r"""
<h3>第7部で学ぶこと</h3>
<p>第7部「データ交換パイプラインの開発（Developing Data Exchange Pipelines）」では、OpenUSD のデータ交換の基本、データの<b>抽出（extraction）</b>と<b>変換（transformation）</b>、<b>アセット検証（validation）</b>を学び、OBJ → USD の小さなコンバーター <code>obj2usd</code> を作ります。OpenUSD の相互運用性のおかげで、既存の 3D ツールを活かしたまま USD のワークフローを組み込めます。</p>
<p class="small">前提：第1〜6部を修了していること。演習ファイル（data_exchange フォルダ）と <code>assimp-py==1.0.8</code>（新しい版ではなくこの版）を使います。この教材の実行結果は usd-core と assimp-py 1.0.8 で確認しています。</p>

<h3>おさらい：OpenUSD は何が「Universal」か</h3>
<p>Pixar が、多くのスタジオと専門分野が1つの 3D シーンで協業する課題を解くために作りました。メッシュ・マテリアル・ライト・カメラなどを記述する<b>コアのスキーマ</b>を持ち、アプリ間の<b>共通の交換フォーマット</b>として使われてきました。さらに新しいスキーマで、物理・ロボティクス・合成データなど<b>どんな分野</b>のデータモデルにも拡張できます。</p>

<h3>データ交換とは</h3>
<ul>
<li>「データを<b>どう USD に入れるか</b>」「<b>どう USD から出すか</b>」。同じ形式で戻すことも、別形式にすることもある（STL を読み込み glTF で書き出す、など）</li>
<li>どんな実装で他形式と相互変換するか</li>
<li><b>データマッピング</b>も議論の一部。例：NeRF を USD のポリゴンメッシュで表すのが最善か？たぶん違う。そういう問題が出たら、USD でより良く表す方法を考える</li>
</ul>

<h3>4つの実装方法</h3>
<div class="scroll-x"><table>
<tr><th>方法</th><th>内容</th></tr>
<tr><td><b>インポーター（Importer）</b></td><td>OpenUSD → アプリのランタイム形式。File &gt; Import</td></tr>
<tr><td><b>エクスポーター（Exporter）</b></td><td>アプリのランタイム形式 → OpenUSD。File &gt; Export</td></tr>
<tr><td><b>スタンドアロンコンバーター</b></td><td>別ファイル形式との変換専用のスクリプト・実行ファイル・マイクロサービス。<b>片方向も双方向もある</b>ので、何をするか文書化することが大切</td></tr>
<tr><td><b>ファイルフォーマットプラグイン</b></td><td>OpenUSD 独自。追加のファイル形式や、DB・手続き生成など<b>ファイルでないソース</b>とも合成できる</td></tr>
</table></div>
<p>インポーター／エクスポーターは DCC の一部として実装され、ネイティブ機能のこともプラグイン（ファーストパーティ／サードパーティ）のこともあります。データがファイル形式かランタイム形式かが実装の種類を左右しますが、ほかの要因もあります。</p>
<div class="box tip"><span class="lbl">ファイルフォーマットプラグインのポイント</span>
<ul>
<li>ソース形式を<b>そのまま</b>リファレンス・ペイロード・サブレイヤーとして取り込める。読むときにその場で USD のレイヤーへ変換される</li>
<li>ソース形式を<b>信頼できる唯一の情報源（source of truth）</b>のまま保てる</li>
<li><b>双方向</b>（読み書き）にできる</li>
<li><code>usdcat</code> などのツールでスタンドアロンコンバーターとしても使える</li>
</ul></div>

<h3>データ交換の課題</h3>
<ul>
<li>データ交換は一般に<b>損失がある（lossy）</b>。すべてのデータモデルを直接写せるわけではない</li>
<li>すべての利用者が DCC の書き出す全データを必要とはしない（CAD アプリにアニメーションは不要、など）</li>
<li>DCC が書き出すコンテンツ構造が、すべての組織・ワークフローに合うとは限らない。万能な構造はない</li>
<li>クライアントによって扱える<b>忠実度</b>が違う（高品質オフラインレンダラー vs スマホのリアルタイム 3D アプリ）</li>
</ul>

<h3>2フェーズのデータ交換：抽出と変換</h3>
<figure class="diagram">
<svg viewBox="0 0 340 150" role="img" aria-label="抽出と変換の2フェーズ">
 <g font-size="11" text-anchor="middle">
  <rect x="4" y="40" width="70" height="40" rx="8" fill="#f8f9fa" stroke="#adb5bd"/><text x="39" y="64" fill="#1d2330">shapes.obj</text>
  <rect x="96" y="30" width="100" height="60" rx="10" fill="#e7f5ff" stroke="#1c7ed6" stroke-width="2"/><text x="146" y="54" font-weight="700" fill="#1c7ed6">Extract</text><text x="146" y="72" fill="#1d2330" font-size="10">できるだけ直接</text>
  <rect x="218" y="30" width="118" height="60" rx="10" fill="#fff4e6" stroke="#e8590c" stroke-width="2"/><text x="277" y="54" font-weight="700" fill="#e8590c">Transform</text><text x="277" y="72" fill="#1d2330" font-size="10">任意・複数ステップ</text>
  <path d="M74 60 L94 60 M196 60 L216 60" stroke="#495057" stroke-width="2"/>
  <text x="146" y="112" fill="#5b6475" font-size="10">ソースへの忠実さを保つ</text>
  <text x="277" y="112" fill="#5b6475" font-size="10">オプション・構造変更・最適化</text>
  <text x="170" y="140" fill="#5b6475" font-size="10">（データ分析の ETL：Extract-Transform-Load に着想）</text>
 </g>
</svg>
<figcaption>図1　変換フェーズは必要に応じて足す</figcaption>
</figure>
<ul>
<li><b>抽出フェーズ</b>：ソース形式への忠実さを保つため、<b>できるだけ直接</b> USD へ訳す。ソースの概念を USD の概念に写して、データの完全性と構造を保つ</li>
<li><b>変換フェーズ</b>：エンドクライアントやユーザーのニーズに合わせる<b>任意</b>のステップ（1つ以上）。ユーザーの<b>エクスポートオプション</b>の適用、ソースと異なる<b>コンテンツ構造への変更</b>、クライアントやワークフローのための<b>最適化</b></li>
</ul>

<h3>OpenUSD Exchange SDK</h3>
<p>独自の USD 入出力ソリューションを設計・開発するための SDK。低レベルな USD の概念の上に高レベルの便利関数を提供し、ネイティブデータを OpenUSD で読みやすいデータモデルへ写すときのベストプラクティスを素早く取り入れられます。この部の概念はすべて Exchange SDK にも当てはまります。</p>

<h3>演習：コンバーターの骨格（Anatomy of a Converter）</h3>
<p><code>obj2usd.py</code> を作ります。OBJ の読み込みには <b>Assimp</b>（Open Asset Import Library）を使い、USD の書き込みには pxr の Python API を使います。コマンドライン引数は <code>input</code>（OBJ のパス）、<code>--output</code>（省略時は OBJ と同じ場所の .usda）、<code>--up-axis</code>（エクスポートオプション）。<code>main()</code> は <code>extract()</code> → <code>transform()</code> → <code>stage.Save()</code> の順に呼びます。この構造は必須ではありませんが、2フェーズを意識させてくれます。</p>
"""

SKELETON = O.HEAD + O.extract(geometry=False, materials=False, metadata=False) + O.transform() + O.MAIN

CH = dict(
    id="7-1", part=7, title="データ交換とは", title_en="What Is Data Exchange?",
    domains=["dx", "pipe", "cust"],
    sources=[("Developing Data Exchange Pipelines", "data-exchange/index.html"), ("Module Setup", "data-exchange/setup.html"), ("Data Exchange", "data-exchange/data-exchange/index.html"), ("What Is Data Exchange?", "data-exchange/data-exchange/what-is-data-exchange.html"), ("Exercise: Anatomy of a Converter", "data-exchange/data-exchange/exercise.html")],
    learn=[
        "データ交換＝USD へ入れる／USD から出す、とデータマッピング",
        "4つの実装：インポーター／エクスポーター／スタンドアロンコンバーター／ファイルフォーマットプラグイン",
        "データ交換の4つの課題",
        "2フェーズ：抽出（できるだけ直接）と変換（任意）",
        "演習：obj2usd の骨格（main → extract → transform）",
    ],
    body=BODY,
    examples=[
        dict(title="演習：コンバーターの骨格を作って動かす", run=True, files=O.FILES, py=SKELETON + O.run() + '''
print("prims:", [str(p.GetPath()) for p in stage.Traverse()])   # まだ空
print(Path("shapes.usda").exists())
''', note="原典では <code>if __name__ == \"__main__\":</code> で argparse を使います。ここでは同じ引数を <code>argparse.Namespace</code> で作って <code>main()</code> を呼んでいます。"),
        dict(title="CLI の入口（原典の argparse 部分）", run=False, py='''
if __name__ == "__main__":
    logging.basicConfig(level=logging.DEBUG)
    parser = argparse.ArgumentParser("obj2usd", description="An OBJ to USD converter script.")
    parser.add_argument("input", help="Input OBJ file", type=Path)
    parser.add_argument("-o", "--output", help="Specify an output USD file", type=Path)
    export_opts = parser.add_argument_group("Export Options")
    export_opts.add_argument("-u", "--up-axis", type=UpAxis, choices=list(UpAxis),
                             default=UpAxis.Y, help="Specify the up axis for the exported USD stage.")
    args = parser.parse_args()
    if args.output is None:
        args.output = args.input.parent / f"{args.input.stem}.usda"
    main(args)
''', usda_title="ファイルフォーマットプラグインのイメージ（補足）", usda='''
#usda 1.0
def Xform "World"
{
    def "Robot" (
        # プラグインがあれば非 USD 形式も直接参照できる
        # 読むときにその場で USD レイヤーへ変換される
        prepend references = @./robot.urdf@
    )
    {
    }
}
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">obj2usd の構成</span><div class="scroll-x"><table>
<tr><th>関数</th><th>役割</th></tr>
<tr><td><code>main(args)</code></td><td>入口。extract → transform → Save</td></tr>
<tr><td><code>extract(input, output)</code></td><td>Assimp で OBJ を読み、<code>Usd.Stage.CreateNew</code> へできるだけ直接書く（7-2, 7-3）</td></tr>
<tr><td><code>transform(stage, args)</code></td><td>構造変更・エクスポートオプション（7-4）</td></tr>
<tr><td><code>assimp_py.ImportFile(path, flags)</code></td><td>OBJ を解析（1.0.8 の API）</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="raw", title="🔌 どの実装方法？", desc="場面を選ぶと、合う実装方法と理由を表示します。",
             html="""<div class="chips" id="dxM"><button type="button" data-v="0">Maya の File &gt; Export で USD を書く</button><button type="button" data-v="1">クラウドで STL を一括で USD 化</button><button type="button" data-v="2">DB の設備データをそのまま参照して合成</button><button type="button" data-v="3">USD を読んでゲームエンジンの形式に</button></div><div class="log" id="dxO"></div>""",
             js="""{const R=[['エクスポーター','アプリのランタイム形式 → OpenUSD。DCC の機能やプラグインとして実装'],['スタンドアロンコンバーター','スクリプト・実行ファイル・マイクロサービス。片方向か双方向かを文書化する'],['ファイルフォーマットプラグイン','非ファイルのソースもリファレンス・ペイロード・サブレイヤーで直接合成。ソースが source of truth のまま'],['インポーター','OpenUSD → アプリのランタイム形式（File > Import）']];
const O=document.getElementById('dxO');document.getElementById('dxM').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;document.querySelectorAll('#dxM button').forEach(x=>x.setAttribute('aria-pressed',x===b));const r=R[+b.dataset.v];O.innerHTML='<b>'+r[0]+'</b>：'+r[1]});}"""),
        dict(kind="sorter", title="🧭 2フェーズの順に並べる", desc="obj2usd の処理を実行順に並べ替えてください。",
             items=[["Assimp で OBJ を読む", "extract"], ["メッシュ・マテリアルをできるだけ直接 USD に書く", "extract"], ["/World の下へまとめ defaultPrim を設定", "transform（必須）"], ["--up-axis オプションを適用", "transform（任意）"], ["stage.Save()", "main"]], top="最初", bottom="最後", ok="抽出 → 変換 → 保存"),
    ],
    cards=[
        ["Data exchange", "データ交換", "USD へ入れる／USD から出すこと。"],
        ["Importer / Exporter", "インポーター／エクスポーター", "USD→アプリ／アプリ→USD。DCC の一部。"],
        ["Standalone converter", "スタンドアロンコンバーター", "形式変換専用のスクリプト等。片方向か双方向かを文書化。"],
        ["File format plugin", "ファイルフォーマットプラグイン", "他形式や非ファイルのソースを直接合成。双方向可、usdcat でも使える。"],
        ["Lossy", "損失がある", "すべてのデータモデルを直接写せるわけではない。"],
        ["Extract / Transform", "抽出／変換", "2フェーズのデータ交換。ETL に着想。"],
        ["OpenUSD Exchange SDK", "Exchange SDK", "USD 入出力の開発を助ける高レベル SDK。"],
    ],
    traps=[
        ("インポーターの向き", "原典の定義：Importer は OpenUSD → アプリのランタイム形式、Exporter はアプリ → OpenUSD。"),
        ("コンバーターは方向が決まっていない", "片方向も双方向もあるので文書化する。"),
        ("抽出は直接、変換は任意", "エクスポートオプションは抽出ではなく変換の一部と考える（7-4）。"),
        ("プラグインは source of truth を保つ", "変換して保存しなくても、読むときにその場で訳す。"),
        ("assimp-py のバージョン", "原典は 1.0.8 を指定（新しい版は API 名が違う：補足・実行確認済み）。"),
    ],
    quiz=[
        dict(d="Data Exchange", en="According to Learn OpenUSD, what does an importer do?", ja="原典によるとインポーターは何をする？", o=[["Translates the app's runtime format into OpenUSD", "アプリのランタイム形式を OpenUSD に訳す"], ["Translates OpenUSD data into the app's runtime format", "OpenUSD のデータをアプリのランタイム形式に訳す"], ["Validates USD files against a set of interchange rules", "USD ファイルを交換性のルールに照らして検証する"], ["Converts between two formats that are not USD", "USD 以外の2つの形式の間で変換する"]], a=1, x="Exporter はその逆。"),
        dict(d="Data Exchange", en="Which is a unique feature of OpenUSD that lets a stage compose non-USD file formats or even databases directly?", ja="非 USD 形式や DB をステージに直接合成できる OpenUSD 独自の仕組みは？", o=[["File format plugins", "ファイルフォーマットプラグイン"], ["Standalone converters", "スタンドアロンコンバーター"], ["Exporters", "エクスポーター"], ["Value clips", "バリュークリップ"]], a=0, x=""),
        dict(d="Data Exchange", en="Which statement about file format plugins is correct?", ja="ファイルフォーマットプラグインについて正しいのは？", o=[["They must first write a .usdc copy to disk", "先に .usdc のコピーをディスクに書く必要がある"], ["They work with references but not with sublayers", "リファレンスでは使えるがサブレイヤーでは使えない"], ["They cannot be opened by tools like usdcat", "usdcat などのツールでは開けない"], ["The source stays the source of truth", "ソースが正のデータのまま残る"]], a=3, x=""),
        dict(d="Data Exchange", en="What is the goal of the extract phase?", ja="抽出フェーズの目的は？", o=[["Apply the user's export options to the converted data", "変換したデータにユーザーのエクスポートオプションを適用する"], ["Optimize the content for real-time client applications", "リアルタイムのクライアント向けに内容を最適化する"], ["Translate to USD as directly and faithfully as possible", "ソースに忠実に、できるだけ直接 USD に訳す"], ["Restructure the content into the studio's asset layout", "スタジオのアセット構造に内容を組み替える"]], a=2, x=""),
        dict(d="Data Exchange", en="Which belongs to the transform phase?", ja="変換フェーズに属するのは？", o=[["Parsing the source file into memory structures", "ソースファイルを解析してメモリ構造にする"], ["Applying export options, restructuring and optimizing", "エクスポートオプション適用、再構成、最適化"], ["Mapping each source concept directly onto USD prims", "ソースの各概念をそのまま USD のプリムに写す"], ["Reading vertex data out of the source format", "ソース形式から頂点データを読み出す"]], a=1, x=""),
        dict(d="Data Exchange", en="Which is NOT listed as a data exchange challenge?", ja="データ交換の課題として挙げられていないのは？", o=[["Data exchange is typically lossy", "一般に損失がある"], ["Not every consumer needs all exported data", "全員が全データを必要としない"], ["USD cannot store meshes", "USD はメッシュを保存できない"], ["Not every client can handle the same fidelity", "忠実度の扱いが違う"]], a=2, x=""),
        dict(d="Data Exchange", en="The two-phase approach is loosely inspired by what?", ja="2フェーズのアプローチは何に着想を得ている？", o=[["Extract-Transform-Load (ETL)", "ETL（抽出・変換・ロード）"], ["Model-View-Controller (MVC)", "MVC（モデル・ビュー・コントローラ）"], ["MapReduce batch processing", "MapReduce のバッチ処理"], ["Git feature-branch workflows", "Git のフィーチャーブランチ運用"]], a=0, x=""),
        dict(d="Pipeline Development", en="Why is it important to document a standalone converter's behavior?", ja="スタンドアロンコンバーターの挙動を文書化すべき理由は？", o=[["USD files must always carry documentation metadata", "USD ファイルは必ず文書化メタデータを持つ決まりだから"], ["Documented converters run noticeably faster", "文書化したコンバーターは目に見えて速いから"], ["usdchecker reads the converter's documentation", "usdchecker がコンバーターの文書を読むから"], ["A converter may be one-way or two-way, unlike importers", "インポーターと違い、片方向か双方向かが決まっていないから"]], a=3, x=""),
        dict(d="Data Exchange", en="Modeling a NeRF as a polygonal mesh in USD is used in Learn OpenUSD as an example of what concern?", ja="NeRF を USD のポリゴンメッシュで表す例は、何の問題として挙げられている？", o=[["File size: NeRFs exceed USD's layer size limit", "ファイルサイズ：NeRF は USD のレイヤー上限を超える"], ["Units: NeRFs have no metersPerUnit to map", "単位：NeRF には写すべき metersPerUnit がない"], ["Data mapping: a mesh may not be the best encoding", "データマッピング：メッシュが最善の表現とは限らない"], ["Instancing: NeRF meshes cannot be instanced", "インスタンス化：NeRF のメッシュは複製できない"]], a=2, x=""),
    ],
    summary=[
        "データ交換＝USD に入れる／出す、とデータマッピング",
        "Importer（USD→アプリ）／Exporter（アプリ→USD）／Standalone converter／File format plugin",
        "課題：損失、不要なデータ、構造の違い、忠実度の違い",
        "抽出はできるだけ直接、変換は任意（オプション・構造・最適化）",
        "obj2usd：main → extract → transform → Save",
    ],
    new_terms="データ交換（Data exchange）／ファイルフォーマットプラグイン（File format plugin）／スタンドアロンコンバーター（Standalone converter）／損失がある（Lossy）",
    next="<p>第7部の1章目。次は <b>7-2 データ抽出（Data Extraction）</b>でジオメトリとマテリアルを取り出します。</p>",
)
