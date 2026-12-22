"""8-1 アセットのモジュール性とインスタンシングとは（Overview・Asset Modularity・What Is Instancing?）"""
import importlib.util
from pathlib import Path
_s = importlib.util.spec_from_file_location("_warehouse", Path(__file__).with_name("_warehouse.py"))
W = importlib.util.module_from_spec(_s); _s.loader.exec_module(W)

BODY = r"""
<h3>第8部で学ぶこと</h3>
<p>第8部「アセットのモジュール性とインスタンシング（Asset Modularity and Instancing）」では、モジュール性・コンテンツの再利用・インスタンシングの原則と実践を学びます。モデルの kind と合成アークでモジュール型のアセット階層を作り、<b>シーングラフ・インスタンス</b>と<b>ポイントインスタンサー</b>で効率的でスケーラブルなシーンを組み立てます。</p>
<ul>
<li>インスタンシングと合成の関係、暗黙のプロトタイプ</li>
<li>ポイントインスタンスの作成と管理、シーングラフ・インスタンシングとの違い</li>
<li>入れ子のインスタンシング、バリアントセットによるバリエーション</li>
<li>インスタンシングでの性能の分析と最適化、大規模環境への適用</li>
</ul>
<p class="small">原典の演習は usdview の設定（<b>Show</b> メニューで Inactive Prims・Prototype Prims・Undefined Prims (Overs)・Abstract Prims (Classes)・Use Display Names をすべて ON）を前提にしています。この教材では倉庫シーンを usd-core で小さく再現して確かめます。</p>

<h3>おさらい：レイヤースタックと合成アーク</h3>
<ul>
<li>シーンは<b>ルートレイヤースタック</b>（ルートレイヤー＋サブレイヤー、そのサブレイヤーも）を通して合成される。例：scenario.usd を facility.usd と elements.usd のサブレイヤーに分ける</li>
<li>合成アークは、他のレイヤースタックのデータをルートのスタックへ持ち込む（facility は倉庫を、elements はラックを参照）</li>
<li>普段は両者を「合成の演算子」とひとまとめにしがちだが、<b>インスタンシングの挙動はこの区別に依存</b>する</li>
<li>強さの順序 LIVERPS の Local は<b>ローカルレイヤースタック</b>のこと</li>
</ul>

<h3>モジュール性とコンテンツの再利用</h3>
<p><b>モジュール性</b>は、小さく自己完結した部品（モジュール／アセット）から複雑なシステムを作る原則です。合成はモジュール型のシーン構築の土台で、プロジェクトを<b>扱いやすい部分に分解</b>し、<b>独立に反復</b>し、<b>大きなシーンに統合</b>し、<b>プロジェクトをまたいで再利用</b>できます。</p>
<div class="scroll-x"><table>
<tr><th>利点</th><th>内容</th></tr>
<tr><td>検証と標準化</td><td>重複が少ないほど誤りの機会も少ない。シナリオ1で検証済みのラックはシナリオ3・4でもうまく動く可能性が高い。再利用されるアセットは構造に慣れることで読みやすく・見つけやすくなる</td></tr>
<tr><td>一元編集による効率</td><td>元のアセットを1回変えれば、すべての使用箇所が即座に更新（新しいバリアント、より高度なマテリアルなど）</td></tr>
<tr><td>システム性能</td><td>同じロボットや工場を使う多数のシナリオが、ストレージやメモリを共有できる。効果はシステム・リゾルバー・形式で変わるが、<b>レイヤー操作のコスト</b>の範囲で得られる</td></tr>
</table></div>
<ul>
<li><b>アセットカタログ・ライブラリ</b>：プロジェクトをまたいで部品を共有。パレットを単体でも、box_pallet.usd や box_pallet_rack.usd のような集約アセットの一部としても使う（同じレイヤー）</li>
<li><b>DRY 原則</b>（Don't Repeat Yourself）：同じものやデータを複製しない。できる限り中央のアセットを参照する</li>
<li>1つのステージに、<b>異なるアセット構造・パイプライン・ツール</b>のライブラリ（社内 CAD の建築とサードパーティのデジタルヒューマンなど）が共存できる</li>
</ul>
<div class="cols2">
<div class="box tip"><span class="lbl">ワークフローの利点</span>ワークストリームの並行化／チームごとに違うツールやカタログ／欠陥のある部品の更新や交換が容易／文脈の中で設計の反復を試しやすい</div>
<div class="box note"><span class="lbl">技術的な利点</span>アクセス・オープンするレイヤー数が減る／ファイルサイズ・RAM・VRAM の削減（シミュレーションにも描画にも重要）</div>
</div>

<h3>演習のアセット（Assets Overview）</h3>
<div class="scroll-x"><table>
<tr><th>アセット</th><th>kind</th><th>中身</th></tr>
<tr><td>CubeBox_A04_26cm</td><td>component</td><td>箱</td></tr>
<tr><td>BlockPallet_A07</td><td>component</td><td>パレット</td></tr>
<tr><td>BulkStorageRack_A01</td><td>component</td><td>ラック</td></tr>
<tr><td>BoxPallet_A01</td><td>assembly</td><td>箱 18 ＋ パレット 1</td></tr>
<tr><td>Rack_BoxPallet_A01</td><td>assembly</td><td>BoxPallet 3 ＋ ラック 1（アセンブリの中のアセンブリ）</td></tr>
</table></div>
<p>倉庫シナリオは Rack_BoxPallet_A01 を<b>25回参照して並べただけ</b>で、ラック25・パレット75・箱1350・<b>44,408 プリム</b>になります。モジュール性によって大きな複雑さを隠せます。</p>

<h3>インスタンシングとは</h3>
<p>ローカルレイヤースタックは、合成したコンテンツの<b>リファインメント（refinement）の場</b>です。ロボットを動かし、マテリアルを変え、バリアントを選ぶ — <b>疎な上書き</b>は OpenUSD の「スーパーパワー」です。アセットをモジュール化したレイヤーに入れると再利用でき、レイヤーのコストをシーン内でもシーン間でも<b>償却</b>できます。合成後、ランタイムが「値や部品が同じか」を検出してデータを重複排除できる場合もあります。</p>
<p>しかし重複排除はタダではありません。シーンを調べて、各ロボットアームが元と同じか、上書きがないかを確かめる必要があり、<b>時間とアルゴリズムの複雑さ</b>をメモリ上のシーンサイズと引き換えにしています。</p>
<div class="box tip"><span class="lbl">定義</span><b>インスタンシング</b>は、モジュール型の繰り返しの<b>宣言的な重複排除（declarative deduplication）</b>です。「この要素は下流でのリファインメントに開かない」と<b>前もって宣言</b>し、インスタンスごとのカスタマイズを制限する代わりに、合成結果をコピー間で共有して、速くメモリ効率の良いシーンの見方を作ります。</div>
<p>OpenUSD には2つの実装があります：<b>シーングラフ・インスタンシング</b>（8-2〜8-4）と<b>ポイントインスタンシング</b>（8-5・8-6）。</p>
"""

CH = dict(
    id="8-1", part=8, title="アセットのモジュール性とインスタンシング", title_en="Asset Modularity and What Is Instancing",
    domains=["agg", "pipe", "vis"],
    sources=[("Asset Modularity and Instancing", "asset-modularity-instancing/index.html"), ("Module Setup", "asset-modularity-instancing/setup.html"), ("What Is Asset Modularity?", "asset-modularity-instancing/asset-modularity/what-is-asset-modularity.html"), ("Exercise: Assets Overview", "asset-modularity-instancing/asset-modularity/exercise-assets-overview.html"), ("What Is Instancing?", "asset-modularity-instancing/what-is-instancing.html")],
    learn=[
        "レイヤースタックと合成アークの区別が、インスタンシングで重要になる理由",
        "モジュール性と再利用の利点（検証・標準化、一元編集、システム性能）",
        "アセットライブラリと DRY 原則",
        "インスタンシング＝宣言的な重複排除",
    ],
    body=BODY,
    examples=[
        dict(title="演習の倉庫を組み立てて数える（usd-core で再現）", run=True, setup=W.BUILD, py='''
# 補足：コンポーネントの中身は簡略化（メッシュ数が少ない）ので、プリム数は原典より少ない
counts = {}
for prim in stage.Traverse():
    kind = Usd.ModelAPI(prim).GetKind()
    if kind == Kind.Tokens.component:
        name = prim.GetName().rsplit("_", 1)[0]
        counts[name] = counts.get(name, 0) + 1
print(counts)
stats("No instancing")
print("layers used:", UsdUtils.ComputeUsdStageStats(stage)["usedLayerCount"])
''', note="倉庫の組み立てコード（コンポーネント3種、BoxPallet と Rack_BoxPallet のアセンブリ、25ラックの Scenario）は第8部共通の準備として省略しています。",
             usda_title="Scenario.usda（抜粋）", usda='''
def Xform "World" (
    kind = "assembly"
)
{
    def Xform "Warehouse" (
        kind = "group"
    )
    {
        # 同じアセンブリを25回参照するだけ
        def Xform "Rack_BoxPallet_01" (
            prepend references = @./Rack_BoxPallet.usda@
        )
        {
            # インスタンスごとの位置
            double3 xformOp:translate = (3, 0, 0)
        }
    }
}
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">この部で使う主な API</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>UsdUtils.ComputeUsdStageStats(stage)</code></td><td>totalPrimCount・totalInstanceCount・prototypeCount などの統計</td></tr>
<tr><td><code>prim.SetInstanceable(True)</code></td><td>シーングラフ・インスタンスにする（8-2）</td></tr>
<tr><td><code>stage.GetPrototypes()</code></td><td>プロトタイプの一覧</td></tr>
<tr><td><code>UsdGeom.PointInstancer</code></td><td>ポイントインスタンシング（8-5）</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="tree", title="📦 倉庫アセットの組み立て", hint="タップで開閉。コンポーネントがアセンブリに、アセンブリがさらに大きなアセンブリに再利用される様子を見ます。",
             tree=[dict(n="Scenario", t="assembly", b="44,408 prims", i="Rack_BoxPallet_A01 を25回参照", c=[
                 dict(n="Rack_BoxPallet_A01 ×25", t="assembly", i="BoxPallet 3 ＋ ラック 1", c=[
                     dict(n="BoxPallet_A01 ×3", t="assembly", i="箱 18 ＋ パレット 1", c=[
                         dict(n="CubeBox_A04_26cm ×18", t="component", b="計1350", i="消費者向け製品に相当する葉"),
                         dict(n="BlockPallet_A07 ×1", t="component", b="計75", i="パレット")]),
                     dict(n="BulkStorageRack_A01 ×1", t="component", b="計25", i="ラック")])])]),
        dict(kind="raw", title="🔁 重複排除：あとで調べる vs 先に宣言", desc="方法を選ぶと、ランタイムがやることの違いを表示します。",
             html="""<div class="chips" id="ddM"><button type="button" data-v="0">合成だけ（後から重複排除）</button><button type="button" data-v="1">インスタンシング（宣言）</button></div><div class="log" id="ddO"></div>""",
             js="""{const R=['ランタイムは各ロボットアームが元と同じか、上書きがないかを<b>1つずつ調べる</b>。時間とアルゴリズムの複雑さを、メモリ上のシーンサイズと引き換え。そのかわり各コピーに自由な上書きができる。','「この要素はリファインメントに開かない」と<b>先に宣言</b>。合成結果をコピー間で共有し、調べる手間を省く。そのかわりインスタンスごとのカスタマイズは制限される。'];
const O=document.getElementById('ddO');const d=i=>{document.querySelectorAll('#ddM button').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.v===i));O.innerHTML=R[i]};document.getElementById('ddM').addEventListener('click',e=>{const b=e.target.closest('button');if(b)d(+b.dataset.v)});d(1);}"""),
    ],
    cards=[
        ["Modularity", "モジュール性", "小さく自己完結した部品から複雑なシステムを作る原則。"],
        ["Content reuse", "コンテンツの再利用", "同じアセットを複数の場所・プロジェクトで使う。"],
        ["Asset library", "アセットライブラリ", "関連モジュールをまとめ、プロジェクト間で共有する。"],
        ["DRY principle", "DRY 原則", "Don't Repeat Yourself。複製せず中央のアセットを参照。"],
        ["Root layer stack", "ルートレイヤースタック", "ルートレイヤーとそのサブレイヤー全体。"],
        ["Instancing", "インスタンシング", "モジュール型の繰り返しの宣言的な重複排除。"],
        ["Refinement", "リファインメント", "下流でのオピニオンによる調整。"],
    ],
    traps=[
        ("レイヤースタックとアークを区別", "インスタンシングの挙動はこの区別に依存する。"),
        ("性能の利点の範囲", "再利用による共有の利点は、レイヤー操作のコストの範囲で得られる。"),
        ("重複排除はタダではない", "合成後の自動検出は時間と複雑さを要する。インスタンシングは先に宣言する近道。"),
        ("インスタンシングの代償", "インスタンスごとのカスタマイズが制限される。"),
    ],
    quiz=[
        dict(d="Content Aggregation", en="What is instancing, as described in Learn OpenUSD?", ja="原典の説明でインスタンシングとは？", o=[["A file compression format", "データの圧縮形式の一種"], ["A declarative deduplication of modular repetition", "繰り返しの宣言的な重複排除"], ["A type of sublayer", "サブレイヤーの一種"], ["Automatic runtime deduplication without any authoring", "記述なしの自動の重複排除"]], a=1, x=""),
        dict(d="Content Aggregation", en="Which is a benefit of content reuse?", ja="コンテンツ再利用の利点は？", o=[["Each copy can diverge freely without limits", "各コピーが制限なく自由に分岐できる"], ["More layers must be opened, adding detail", "開くレイヤーが増え、詳細が増える"], ["It removes the need to validate assets", "アセットの検証がまったく不要になる"], ["Change the asset once and every use updates", "1回変えれば全使用箇所が更新される"]], a=3, x=""),
        dict(d="Pipeline Development", en="What does the DRY principle mean in USD?", ja="USD での DRY 原則とは？", o=[["Avoid duplicates; reference one central asset", "複製を避け、中央のアセットを参照する"], ["Don't reference other files from a layer", "レイヤーからほかのファイルを参照しない"], ["Delete any layer that seems redundant to you", "冗長に見えるレイヤーは削除する"], ["Always flatten stages before delivery", "納品前に必ずステージをフラット化する"]], a=0, x=""),
        dict(d="Content Aggregation", en="Why does distinguishing layer stacks from composition arcs matter for instancing?", ja="インスタンシングでレイヤースタックと合成アークの区別が重要なのはなぜ？", o=[["Layer stacks themselves cannot be instanced", "レイヤースタック自体はインスタンス化できないから"], ["Hydra ignores composition arcs entirely", "Hydra は合成アークをまったく無視するから"], ["Instancing behavior depends on that distinction", "インスタンシングの挙動がその区別に依存するから"], ["It does not matter for instancing at all", "インスタンシングにはまったく関係ない"]], a=2, x=""),
        dict(d="Visualization", en="Which technical gains do modularity and reuse provide?", ja="モジュール性と再利用の技術的な利点は？", o=[["Higher polygon counts at the same frame rate", "同じフレームレートでポリゴン数を増やせる"], ["Fewer layers to open and less disk, RAM and VRAM", "開くレイヤーとメモリ使用が減る"], ["Automatic LoD generation for reused assets", "再利用アセットの LoD を自動生成できる"], ["Faster network transfer speeds in general", "全般にネットワークの転送が速くなる"]], a=1, x=""),
        dict(d="Content Aggregation", en="Can assets from libraries with different asset structures coexist in one composed stage?", ja="異なるアセット構造のライブラリのアセットは1つのステージに共存できる？", o=[["Yes", "はい"], ["No, they must be converted first", "いいえ、先に変換が必要"], ["Only with payloads", "ペイロードのみ"], ["Only if flattened", "フラット化のみ"]], a=0, x=""),
        dict(d="Content Aggregation", en="What is the trade-off of runtime data deduplication without instancing?", ja="インスタンシングなしの実行時重複排除のトレードオフは？", o=[["It is free and has no downside at all", "コストがなく欠点もまったくない"], ["It disables composition for the deduplicated prims", "重複を除いたプリムの合成が止まる"], ["It only works when point instancers are used", "ポイントインスタンサーを使うときだけ働く"], ["It trades time and complexity for in-memory size", "時間と複雑さをメモリ上のサイズと引き換える"]], a=3, x=""),
        dict(d="Content Aggregation", en="Rack_BoxPallet_A01 contains BoxPallet_A01 assemblies. This demonstrates what?", ja="Rack_BoxPallet_A01 が BoxPallet_A01 アセンブリを含む。これは何を示す？", o=[["An invalid model hierarchy that breaks kinds", "kind を壊す無効なモデル階層"], ["Point instancing of pallets on the rack", "棚のパレットのポイントインスタンシング"], ["Reusing assemblies within another assembly", "アセンブリの中でアセンブリを再利用する"], ["A relocate of the pallets onto the rack", "パレットを棚へ移す relocate"]], a=2, x=""),
    ],
    summary=[
        "合成はモジュール型シーンの土台：分解・独立に反復・統合・再利用",
        "利点：検証と標準化、一元編集、システム性能（共有）",
        "アセットライブラリと DRY。異なる構造のライブラリも共存できる",
        "インスタンシング＝宣言的な重複排除。カスタマイズを制限して合成結果を共有",
        "2つの実装：シーングラフ・インスタンシングとポイントインスタンシング",
    ],
    new_terms="モジュール性（Modularity）／宣言的な重複排除（Declarative deduplication）／DRY 原則",
    next="<p>第8部の1章目。次は <b>8-2 シーングラフ・インスタンシングを書く</b>です。</p>",
)
