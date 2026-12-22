"""6-1 アセット構造はなぜ必要か（モジュール概要・Why Is an Asset Structure Necessary?）"""

BODY = r"""
<h3>第6部で学ぶこと</h3>
<p>第6部「アセット構造の原則とコンテンツ集約（Asset Structure Principles and Content Aggregation）」では、アセットを整理・構造化して、共同作業・再利用・パイプラインの効率を上げる方法を学びます。アセットインターフェース、並行ワークストリームのためのレイヤースタック、モデル階層の作り方を扱います。</p>
<ul>
<li>スケーラブルなアセット構造の<b>4原則</b>を実践する</li>
<li>アセットの<b>エントリーポイント</b>と<b>インターフェース</b>を作って管理する</li>
<li>プリム階層を整理する</li>
<li>レイヤースタックと<b>モデルの kind</b> でワークストリームを設計する</li>
</ul>
<p class="small">前提：第1〜5部をすべて修了していること。演習ファイル（asset_structure フォルダ）は原典の Setup ページからダウンロードします。この教材では usd-core で再現します。</p>

<h3>アセット（Asset）とは</h3>
<p><b class="k">アセット</b>は、名前とバージョンを持ち、構造化された<b>リソースの入れ物</b>です。中身は合成可能な USD レイヤー、テクスチャ、ボリュームデータなど。制作データ・製品・デジタルツインの整理では「asset, model, assembly, element, component, set, shot, file, package」などの言葉が使われます。<b>アセット構造</b>は、この永続データの<b>再利用</b>を助けます。</p>

<h3>なぜアセット構造が必要か</h3>
<ul>
<li><b>コンテンツの流れ</b>：制作全体でのコンテンツの道筋を描き、スムーズに流す</li>
<li><b>円滑な共同作業</b>：一貫した規約とパターンで摩擦を減らす</li>
<li><b>万能な正解はない</b>：用途や分野で最適解は違う。良い構造は、並行・モジュール型のワークフローを促し、複雑さを抑え、<b>開かれていることと変化への強さ</b>のバランスを取る</li>
</ul>
<div class="box note"><span class="lbl">誰のための構造か</span>常に<b>クライアントと協力者のニーズ</b>に合わせる。USD が最終成果物（画像・映像）を作る途中段階なら自由度は高い。アセット自体が成果物やインタラクティブ体験の一部なら、明示された要望と<b>予想される要望</b>が構造を大きく左右する。共同作業が OpenUSD の中心なので、<b>複数の軸での並行ワークストリーム</b>を可能にすべき。</div>

<h3>スケーラブルなアセット構造の4原則</h3>
<figure class="diagram">
<svg viewBox="0 0 340 140" role="img" aria-label="4原則">
 <g font-size="11" text-anchor="middle">
  <rect x="6" y="6" width="160" height="60" rx="10" fill="#e7f5ff" stroke="#1c7ed6"/><text x="86" y="30" font-weight="700" fill="#1c7ed6">Legibility</text><text x="86" y="50" fill="#1d2330">読みやすさ</text>
  <rect x="174" y="6" width="160" height="60" rx="10" fill="#f3f0ff" stroke="#7048e8"/><text x="254" y="30" font-weight="700" fill="#7048e8">Modularity</text><text x="254" y="50" fill="#1d2330">モジュール性</text>
  <rect x="6" y="74" width="160" height="60" rx="10" fill="#fff4e6" stroke="#e8590c"/><text x="86" y="98" font-weight="700" fill="#e8590c">Performance</text><text x="86" y="118" fill="#1d2330">性能</text>
  <rect x="174" y="74" width="160" height="60" rx="10" fill="#ebfbee" stroke="#2f9e44"/><text x="254" y="98" font-weight="700" fill="#2f9e44">Navigability</text><text x="254" y="118" fill="#1d2330">見つけやすさ</text>
 </g>
</svg>
<figcaption>図1　4原則（頭文字で L-M-P-N）</figcaption>
</figure>

<h4>① 読みやすさ（Legibility）</h4>
<p>問い：<b>名前がアセットの意図と種類を伝えているか？</b> 名前はクエリ・ログ・引数・警告に現れるので、ステージを開く前からトラブル対応や意思疎通を助けます。分野によって、見た目の説明（<code>LargeCardboardBox</code>）が良いことも、製品コード（<code>ID_2024_5678</code>）が良いこともあります。</p>
<ul>
<li>DB クエリ・ファイルパス・リソース識別子・コマンドライン引数で問題なく使える命名</li>
<li>ASCII や UTF-8 の識別子のような素直な標準</li>
<li>概念的に負担が大きい合成アークや機能を避ける</li>
<li>重要度と意図を伝える規約：<b>大文字始まり＝「公開」</b>、<b>アンダースコア始まり＝「内部」</b>など</li>
</ul>

<h4>② モジュール性（Modularity）</h4>
<p>問い：<b>再利用可能なコンテンツの反復改善を助けるか？</b> 再利用は時間を節約し、分散環境でストレージやリソースを共有できます。レイヤースタックで並行ワークストリームと共同作業を可能にします。</p>
<ul>
<li>明確な<b>エントリーポイント</b>と安定した<b>インターフェース</b>を定める</li>
<li>ローカルな依存関係は<b>アンカー付きパス（anchored paths）</b>でカプセル化する</li>
<li>インスタンスは特定のバージョン内にとどめ、ストレージやアセットリゾルバーのリンク・重複排除の機能でアセットを<b>アトミック</b>にする</li>
</ul>

<h4>③ 性能（Performance）</h4>
<p>問い：<b>ユーザーやプロセスの読み書きを速くするか？</b> 性能には3つの意味があります。</p>
<ul>
<li><b>インタラクティブ性能</b>：1人のユーザーがどれだけ速く扱えるか</li>
<li><b>セットアップ速度</b>：新しいアセット（映画のシーケンス、ロボット訓練シナリオなど）をどれだけ速く用意できるか</li>
<li><b>デプロイ速度</b>：変更をさまざまな文脈へどれだけ速く確実に展開できるか</li>
</ul>
<p>読み込み速度は、ステージのレイヤー群を<b>解決・オープン・合成</b>するコストで決まります。<b>リファレンス／ペイロードの組</b>で、軽いエントリーポイントと重い階層の間に境界を作れます（6-5）。</p>
<ul>
<li>Crate（.usdc）は一般にネットワークやファイルシステム上で I/O 効率が良い。ただし読む前にレイヤーをローカルへ複製するミラーリング型リゾルバーは、この最適化を損なうことがある</li>
<li>バリアント・リファレンス・ペイロードで同期の問題を避ける</li>
<li>重複排除を難しくする<b>タイムスタンプ・UUID・バージョンをレイヤーに入れない</b></li>
<li><b>インスタンシング</b>で合成後のプリム数を抑える（何百万プリムを避ける）</li>
<li>性能を判断するには、クライアントのニーズに基づいて<b>測定可能な指標</b>を決める</li>
</ul>

<h4>④ 見つけやすさ（Navigability）</h4>
<p>問い：<b>柔軟さを保ちながら要素を見つけやすいか？</b> アセットにはリソース識別子・ファイルパス・プリムパス・モデル階層など複数の階層があります。</p>
<ul>
<li>プリム階層・リソース識別子・モデル階層・ファイルパスを、見つけやすく構成する</li>
<li>厳格な命名規則に頼らず、<b>リレーションシップとコレクション</b>で発見しやすくする</li>
<li>モデル階層のコンポーネントの境界は<b>浅く一貫して</b>保つ</li>
</ul>
"""

CH = dict(
    id="6-1", part=6, title="アセット構造はなぜ必要か", title_en="Why Is an Asset Structure Necessary?",
    domains=["agg", "pipe", "model"],
    sources=[("Asset Structure Principles and Content Aggregation", "asset-structure/index.html"), ("Module Setup", "asset-structure/setup.html"), ("Principles of Asset Structure", "asset-structure/asset-structure-principles/index.html"), ("Why Is an Asset Structure Necessary?", "asset-structure/asset-structure-principles/why-necessary.html")],
    learn=[
        "アセットの定義と、アセット構造が必要な理由",
        "万能な正解はなく、クライアントと協力者のニーズに合わせること",
        "4原則：Legibility / Modularity / Performance / Navigability",
        "各原則の具体的な指針（命名、エントリーポイント、Crate、インスタンシングなど）",
    ],
    body=BODY,
    examples=[
        dict(title="読みやすさの規約を確かめる：公開／内部プリムを分ける", run=True, py='''
from pxr import Usd, UsdGeom

stage = Usd.Stage.CreateInMemory()
asset = UsdGeom.Xform.Define(stage, "/LargeCardboardBox").GetPrim()
stage.SetDefaultPrim(asset)
stage.DefinePrim("/LargeCardboardBox/Geometry", "Scope")
stage.DefinePrim("/LargeCardboardBox/Looks", "Scope")
stage.DefinePrim("/LargeCardboardBox/_rig_helper", "Scope")   # 内部用

# 規約：大文字始まり＝公開、_ 始まり＝内部
for child in asset.GetChildren():
    kind = "internal" if child.GetName().startswith("_") else "public"
    print(f"{child.GetName():12s} {kind}")
''', usda_title="規約の例", usda='''
#usda 1.0
(
    # エントリーポイント（Modularity）
    defaultPrim = "LargeCardboardBox"
)

# 名前で意図と種類が分かる（Legibility）
def Xform "LargeCardboardBox"
{
    # 大文字始まり：公開、上書きしてよい
    def Scope "Geometry" { }
    def Scope "Looks" { }
    # _ 始まり：内部用、上書きしない
    def Scope "_rig_helper" { }
}
'''),
        dict(title="性能の指針：.usdc（Crate）で保存して比べる", run=True, py='''
import os
from pxr import Usd, UsdGeom

stage = Usd.Stage.CreateNew("boxes.usda")
for i in range(300):
    UsdGeom.Cube.Define(stage, f"/World/box_{i:03d}").CreateSizeAttr(1.0)
stage.Save()
stage.Export("boxes.usdc")        # 拡張子で Crate 形式になる
for f in ("boxes.usda", "boxes.usdc"):
    print(f, os.path.getsize(f), "bytes")
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">4原則の問い（暗記用）</span><div class="scroll-x"><table>
<tr><th>原則</th><th>問い</th><th>キーワード</th></tr>
<tr><td>Legibility</td><td>名前が意図と種類を伝えるか</td><td>命名規則、ASCII/UTF-8、公開／内部</td></tr>
<tr><td>Modularity</td><td>再利用コンテンツの反復改善を助けるか</td><td>エントリーポイント、インターフェース、アンカー付きパス</td></tr>
<tr><td>Performance</td><td>読み書きを速くするか</td><td>ref/payload、.usdc、インスタンシング、指標</td></tr>
<tr><td>Navigability</td><td>柔軟さを保ち見つけやすいか</td><td>リレーションシップ、コレクション、浅いモデル階層</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="raw", title="🧭 この指針はどの原則？", desc="指針を読んで、4原則のどれに当たるか選んでください。",
             html="""<div id="apQ" class="log" style="min-height:3em"></div><div class="chips" id="apA"><button type="button" data-v="L">Legibility</button><button type="button" data-v="M">Modularity</button><button type="button" data-v="P">Performance</button><button type="button" data-v="N">Navigability</button></div><div class="log" id="apR"></div><button type="button" class="btn" id="apN">次の問題</button>""",
             js="""{const Q=[['名前に製品コード ID_2024_5678 を使う','L'],['エントリーポイントと安定したインターフェースを定める','M'],['レイヤーにタイムスタンプや UUID を入れない','P'],['リレーションシップとコレクションで発見しやすくする','N'],['アンダースコアで内部用プリムを示す','L'],['アンカー付きパスでローカル依存をカプセル化','M'],['インスタンシングで合成後のプリム数を抑える','P'],['モデル階層の境界を浅く一貫して保つ','N'],['.usdc（Crate）で I/O を効率化','P'],['ASCII や UTF-8 の識別子を使う','L']];
let i=0;const q=document.getElementById('apQ'),r=document.getElementById('apR');const s=()=>{q.textContent='「'+Q[i][0]+'」';r.textContent=''};
document.getElementById('apA').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;r.innerHTML=b.dataset.v===Q[i][1]?'⭕ 正解':'❌ 正解は '+{L:'Legibility',M:'Modularity',P:'Performance',N:'Navigability'}[Q[i][1]]});
document.getElementById('apN').addEventListener('click',()=>{i=(i+1)%Q.length;s()});s();}"""),
    ],
    cards=[
        ["Asset", "アセット", "名前・バージョンを持つ構造化されたリソースの入れ物。"],
        ["Asset structure", "アセット構造", "永続データの再利用を助ける組み立て方。"],
        ["Legibility", "読みやすさ", "名前が意図と種類を伝える。"],
        ["Modularity", "モジュール性", "エントリーポイント・インターフェース・カプセル化で再利用。"],
        ["Performance", "性能", "インタラクティブ／セットアップ／デプロイの速さ。"],
        ["Navigability", "見つけやすさ", "要素を発見しやすい階層・関係。"],
        ["Anchored path", "アンカー付きパス", "レイヤーからの相対で依存を解決するパス。"],
    ],
    traps=[
        ("正解は1つではない", "「最良の構造」は存在しない。クライアントと協力者のニーズ次第。"),
        ("タイムスタンプ・UUID", "性能（重複排除）の観点で避ける。"),
        ("ミラーリング型リゾルバー", "読む前にローカルへ複製すると .usdc の最適化を損なうことがある。"),
        ("命名だけに頼らない", "見つけやすさにはリレーションシップとコレクションも使う。"),
    ],
    quiz=[
        dict(d="Content Aggregation", en="Which are the four principles of scalable asset structure?", ja="スケーラブルなアセット構造の4原則は？", o=[["Legibility, Mobility, Portability, Navigability", ""], ["Layering, Modularity, Payloads, Naming", ""], ["Locality, Merging, Performance, Nesting", ""], ["Legibility, Modularity, Performance, Navigability", ""]], a=3, x="L-M-P-N。"),
        dict(d="Content Aggregation", en="Which question corresponds to Legibility?", ja="Legibility に対応する問いは？", o=[["Do names effectively convey the intent and type of your asset?", "名前が意図と種類を伝えるか"], ["Does the structure accelerate read and write speeds?", "読み書きを速くしてくれるか"], ["Does it facilitate iterative improvement of reusable content?", "反復的な改善を助けるか"], ["Does it make elements easy to discover?", "利用者が見つけやすいか"]], a=0, x=""),
        dict(d="Pipeline Development", en="Which practice supports Performance according to Learn OpenUSD?", ja="原典で Performance を支える慣行は？", o=[["Add timestamps and UUIDs to every layer", "すべてのレイヤーにタイムスタンプと UUID を入れる"], ["Flatten everything into one huge layer", "すべてを1つの巨大なレイヤーにフラット化する"], ["Use instancing to keep prim counts manageable", "インスタンシングでプリム数を抑える"], ["Avoid payloads so that nothing ever loads late", "遅れて読み込まれないようペイロードを避ける"]], a=2, x="タイムスタンプ等は重複排除を難しくする。"),
        dict(d="Content Aggregation", en="What naming convention does Learn OpenUSD suggest to convey public vs internal prims?", ja="公開／内部を伝える命名規則の例は？", o=[["Lowercase names public, UPPERCASE names internal", "小文字＝公開、大文字＝内部"], ["Capitalized names public, _underscored names internal", "大文字始まり＝公開、_ 始まり＝内部"], ["Plain names are public, numbered names are internal", "普通の名前は公開、番号つきの名前は内部"], ["Hyphenated names public, plain names internal", "ハイフンつき＝公開、普通の名前＝内部"]], a=1, x=""),
        dict(d="Content Aggregation", en="Which helps Navigability without relying on rigid naming conventions?", ja="厳格な命名に頼らず Navigability を高めるのは？", o=[["Longer, more descriptive prim names", "長く説明的なプリム名"], ["Deeper, more nested hierarchies", "より深く入れ子にした階層"], ["Relationships and collections", "リレーションシップとコレクション"], ["More sublayers per asset", "アセットあたりのサブレイヤーを増やす"]], a=2, x=""),
        dict(d="Pipeline Development", en="What creates a boundary between an asset's lightweight entry point and its heavier hierarchy?", ja="軽いエントリーポイントと重い階層の境界を作るのは？", o=[["Reference/payload pairs", "リファレンス／ペイロードの組"], ["Variant selections on the root", "ルートのバリアント選択"], ["Session layers per artist", "アーティストごとのセッションレイヤー"], ["Custom attributes on the root", "ルートのカスタム属性"]], a=0, x="6-5 で詳しく。"),
        dict(d="Pipeline Development", en="When is there generally more flexibility in asset structure?", ja="アセット構造の自由度が一般に高いのは？", o=[["When the asset itself is the final deliverable", "アセット自体が最終成果物のとき"], ["When it is used in interactive real-time apps", "リアルタイムのインタラクティブ用途のとき"], ["Never; the structure is always fixed", "ない。構造は常に固定"], ["When USD is an intermediate step to a final image", "USD が最終画像への途中段階のとき"]], a=3, x=""),
        dict(d="Data Exchange", en="Which file format is generally I/O efficient across network and file systems?", ja="ネットワークやファイルシステム上で一般に I/O 効率が良い形式は？", o=[[".usda (text)", ".usda（テキスト）"], [".usdc (Crate)", ".usdc（Crate）"], [".txt (plain)", ".txt（プレーン）"], [".obj (mesh)", ".obj（メッシュ）"]], a=1, x="ただしミラーリング型リゾルバーは最適化を損なうことがある。"),
    ],
    summary=[
        "アセット＝名前とバージョンを持つ、構造化されたリソースの入れ物",
        "万能な正解はない。クライアントと協力者のニーズに合わせる",
        "4原則：Legibility / Modularity / Performance / Navigability",
        "性能：ref/payload の境界、.usdc、タイムスタンプ等を避ける、インスタンシング、測定可能な指標",
        "見つけやすさ：リレーションシップ・コレクション、浅く一貫したモデル階層",
    ],
    new_terms="アセット構造（Asset structure）／アンカー付きパス（Anchored path）",
    next="<p>第6部の1章目。次は <b>6-2 アセットインターフェースとカプセル化</b>です。</p>",
)
