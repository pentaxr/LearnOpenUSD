"""8-2 シーングラフ・インスタンシングを書く（Intro・演習・Nested Instancing・演習）"""
import importlib.util
from pathlib import Path
_s = importlib.util.spec_from_file_location("_warehouse", Path(__file__).with_name("_warehouse.py"))
W = importlib.util.module_from_spec(_s); _s.loader.exec_module(W)

BODY = r"""
<h3>何に困っていたのか</h3>
<p>倉庫に同じ箱が1万個あると、リファレンスで並べても、ステージの中では箱1つぶんのプリムが1万回ずつ作られます。メモリも走査の時間も1万倍です。でも、中身が全部同じなら、本当は1つ覚えておけば足ります。</p>
<p>シーングラフ・インスタンシングは、箱のプリムに <code>instanceable = true</code> と書くだけで、同じ中身の箱を<b>1つの共有の原本（プロトタイプ）にまとめる</b>しくみです。流れは、①同じアセットを参照した箱に instanceable を付ける → ②USD が「合成の中身が同じ」箱を見つけ、プロトタイプを1つだけ作る → ③各箱はプロトタイプを指すだけの軽い「インスタンス」になる、です。その代わり、インスタンスの中身は個別に編集できなくなります（8-3）。</p>

<h3>シーングラフ・インスタンシングとは</h3>
<p><b class="k">シーングラフ・インスタンシング</b>（ネイティブ・インスタンシングとも）は OpenUSD の中核機能で、プリム階層（サブグラフ）を<b>プロトタイプ</b>にして、シーン内の複数のコピーで共有します。デジタルツインや建築ビジュアライゼーションなど、同一のものを大量に効率よく表したい場面で特に価値があります。</p>

<h3>4つのキーワード</h3>
<div class="scroll-x"><table>
<tr><th>用語</th><th>意味</th><th>編集</th></tr>
<tr><td><b>Prototype</b>（プロトタイプ）</td><td>一意の、共有されるサブ構造</td><td>不可（ランタイムのデータモデル）</td></tr>
<tr><td><b>Instance</b>（インスタンス）</td><td>シーン内でのプロトタイプの繰り返し</td><td>—</td></tr>
<tr><td><b>Instanceable prim / Instance prim</b></td><td>インスタンスの<b>変更可能なルート</b>（例 Robot_01）</td><td><b>可</b></td></tr>
<tr><td><b>Instance proxy</b>（インスタンスプロキシ）</td><td>プロトタイプのプリムの<b>読み取り専用</b>の代理。パスで問い合わせできる（/Robot_01/Gripper）</td><td>不可</td></tr>
</table></div>

<h3>どう有効にするか</h3>
<p>設定するのは1つだけ：プリムメタデータ <code>instanceable = true</code>。<b>同じ合成アークを共有する</b>限り、OpenUSD は1つのプロトタイプを作って多くのインスタンスで使います。例：RobotArm.usd を参照する2本の腕を instanceable にすると、プロトタイプ1つ・インスタンス2つ。</p>
<ul>
<li><code>instanceable = true</code> は「この子孫には疎な上書きをしない」という明示的な合図</li>
<li>プロキシとインスタンスのサブグラフは不変だが、<b>instanceable なプリム自体は変更可能</b>。でなければ位置を変えられず、全部の腕が重なってしまう</li>
<li>instanceable プリムには任意の上書き（<code>xformOp:translate</code> など）を書ける</li>
<li>Conveyor_01 のように、インスタンスが1つだけのプロトタイプもありうる</li>
</ul>

<div class="box tip"><span class="lbl">合言葉</span><b>Explicit instances, implicit prototypes</b>（インスタンスは明示、プロトタイプは暗黙）。インスタンシングの候補はあなたが示し、プロトタイプは OpenUSD が<b>書かれた合成アークから</b>暗黙に決めます。</div>

<h3>なぜインスタンスプロキシがあるのか</h3>
<ul>
<li>シーングラフ・インスタンシングは<b>最適化の機会</b>であって義務ではない</li>
<li>プロキシのおかげで、インスタンス→プロトタイプの間接参照を辿らずに中身を見られる</li>
<li>性能に敏感でないスクリプトやツールは、<b>プロキシのトラバースを有効に</b>して、インスタンシングがないかのように読める（性能の利点は得られないが、スクリプトが単純になる）</li>
</ul>

<h3>パズル：プロトタイプはいくつ？</h3>
<p>Crate_01〜03 に <code>instanceable = True</code> と translate だけが書かれ、<b>合成アークがない</b>場合、プロトタイプは<b>0</b>。インスタンシングは合成アークから駆動されるので、元にするものがありません。だからこそ、<b>ローカルレイヤースタックでの編集</b>と<b>合成アーク経由の編集</b>の違いを理解することが大切です。</p>

<h3>演習：コンポーネントをインスタンス化する</h3>
<ul>
<li>usdview のツリーで、インスタンスは<b>水色</b>、プロトタイプ（とプロキシ）は<b>紺色</b>（右下の <b>?</b> でプリム凡例）</li>
<li><code>UsdUtils.ComputeUsdStageStats(usdviewApi.stage)</code> で統計。<code>--camera ExCam_01</code> で起動時にカメラを選択、<code>--quitAfterStartup</code> と <code>time</code>（Windows は Measure-Command）で起動〜最初のフレームまでを計測</li>
<li><code>toggle_inst.py 1</code> は kind が component のプリムをすべて instanceable に → プロトタイプは3つ（CubeBox・BlockPallet・BulkStorageRack）</li>
<li>より厳密な計測には OpenUSD 付属の <code>usdmeasureperformance.py</code> を勧めている</li>
</ul>
<div class="scroll-x"><table>
<tr><th>原典の結果</th><th>Prims</th><th>Instances</th><th>Prototypes</th><th>起動時間</th></tr>
<tr><td>No Instancing</td><td>44,408</td><td>0</td><td>0</td><td>27.77 秒</td></tr>
<tr><td>Instancing（component）</td><td>1,711</td><td>1,450</td><td>3</td><td>18.98 秒</td></tr>
<tr><td>Nested Instancing（rack）</td><td>1,482</td><td>25</td><td>1</td><td>5.31 秒</td></tr>
</table></div>
<p class="small">時間は原典の筆者の中程度のノート PC での平均。環境で変わります。</p>

<h3>入れ子のインスタンシング（Nested instancing）</h3>
<p>インスタンスのサブグラフの中にさらにインスタンスがあること。さらなる最適化につながります。</p>
<ul>
<li>よくあるパターン：<b>インスタンス化したアセンブリ</b>の中に<b>インスタンス化したコンポーネント</b>／インスタンス化したコンポーネントの中に<b>インスタンス化したマテリアルネットワーク</b></li>
<li>シーングラフ・インスタンスの中に PointInstancer を入れることも、その逆もできる</li>
<li>マテリアルネットワークは、ジオメトリよりプリム数が多いこともある。ライブラリから<b>参照しているなら、インスタンス化できる</b></li>
<li>複雑にしすぎないよう注意</li>
</ul>
<div class="box warn"><span class="lbl">トレードオフ</span>インスタンス化をプリム階層の<b>上の方へ</b>移すほど性能は上がるが、<b>オーサリングの柔軟性</b>は失われる。演習では、箱ごとに位置や回転をずらしたローカルなオピニオン（デカールの並びの多様さ）が、ラックをインスタンス化した途端に<b>無視</b>され、全パレットが同じ T 字の並びになった。</div>
"""

CH = dict(
    id="8-2", part=8, title="シーングラフ・インスタンシングを書く", title_en="Authoring Scenegraph Instancing",
    domains=["agg", "comp", "vis"],
    sources=[("Authoring Scenegraph Instancing", "asset-modularity-instancing/authoring-scenegraph-instancing/index.html"), ("Introduction to Scenegraph Instancing", "asset-modularity-instancing/authoring-scenegraph-instancing/scenegraph-instancing-intro.html"), ("Exercise: Author Scenegraph Instancing", "asset-modularity-instancing/authoring-scenegraph-instancing/exercise-authoring-scenegraph-instancing.html"), ("Nested Instancing", "asset-modularity-instancing/authoring-scenegraph-instancing/nested-instancing.html"), ("Exercise: Nested Scenegraph Instancing", "asset-modularity-instancing/authoring-scenegraph-instancing/exercise-nested-instancing.html")],
    learn=[
        "4つのキーワード：プロトタイプ／インスタンス／instanceable プリム／インスタンスプロキシ",
        "instanceable = true と「明示的なインスタンス、暗黙のプロトタイプ」",
        "合成アークがなければプロトタイプはできない",
        "演習：コンポーネント → ラック（入れ子）のインスタンス化と統計",
        "性能とオーサリングの柔軟性のトレードオフ",
    ],
    body=BODY,
    examples=[
        dict(title="演習：コンポーネントをインスタンス化して統計を比べる", run=True, setup=W.BUILD, py='''
stats("No instancing")

# toggle_inst.py と同じ：kind が component のプリムを instanceable に
instance_components(True)
stats("Instancing")

for proto in stage.GetPrototypes():
    print(proto.GetPath(), "<-", len(proto.GetInstances()), "instances")

box = stage.GetPrimAtPath(BOX)
print("IsInstance:", box.IsInstance(), "| child IsInstanceProxy:", box.GetChild("SM_CubeBox").IsInstanceProxy())
print("prototype of box:", box.GetPrototype().GetPath())
''', note="原典より中身を簡略化しているのでプリム数は違いますが、インスタンス1450・プロトタイプ3は原典と一致します。",
             usda_title="Scenario.usda に書かれる上書き（抜粋）", usda='''
over "World"
{
    over "Warehouse"
    {
        over "Rack_BoxPallet_01"
        {
            over "BoxPallet_01"
            {
                # コンポーネントをインスタンスに
                over "CubeBox_01" (
                    instanceable = true
                )
                {
                }
            }
        }
    }
}
'''),
        dict(title="演習：ラックを入れ子にインスタンス化し、ローカルな調整が消えるのを見る", run=True, setup=W.BUILD, py='''
instance_components(True)
box = stage.GetPrimAtPath(BOX)
UsdGeom.XformCommonAPI(box).SetRotate((0, 0, 45))      # 箱ごとの調整（instanceable プリムなので有効）
print("rotate before:", box.GetAttribute("xformOp:rotateXYZ").Get())
stats("Instancing")

# toggle_nested_inst.py：Rack_BoxPallet を instanceable に
for rack in stage.GetPrimAtPath("/World/Warehouse").GetChildren():
    rack.SetInstanceable(True)
stats("Nested instancing")
box = stage.GetPrimAtPath(BOX)
print("box is now proxy:", box.IsInstanceProxy(), "| rotate:", box.GetAttribute("xformOp:rotateXYZ").Get())
'''),
        dict(title="パズル：合成アークのない instanceable は？", run=True, py='''
from pxr import Usd, UsdGeom, UsdUtils

stage = Usd.Stage.CreateInMemory()
for i in (1, 2, 3):
    crate = UsdGeom.Xform.Define(stage, f"/Warehouse/Crate_0{i}")
    crate.AddTranslateOp().Set((10, 10 + 10 * i, 0))
    crate.GetPrim().SetInstanceable(True)          # 宣言はしたが…
print("prototypes:", len(stage.GetPrototypes()))
print("IsInstance:", stage.GetPrimAtPath("/Warehouse/Crate_01").IsInstance())
''', usda_title="原典の例", usda='''
def Xform "Warehouse"
{
    # 合成アークがない → プロトタイプの元がない
    def "Crate_01" (instanceable = True) {
       double3 xformOp:translate = (10, 20, 0)
    }
    def "Crate_02" (instanceable = True) {
       double3 xformOp:translate = (10, 30, 0)
    }
}
'''),
        dict(title="補足：プロキシを含めてトラバースする", run=True, setup=W.BUILD, py='''
instance_components(True)
default = sum(1 for _ in stage.Traverse())
with_proxies = sum(1 for _ in stage.Traverse(Usd.TraverseInstanceProxies()))
print("Traverse():", default, "| Traverse(TraverseInstanceProxies()):", with_proxies)
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>prim.SetInstanceable(True)</code> / <code>IsInstanceable()</code></td><td>instanceable メタデータ</td></tr>
<tr><td><code>prim.IsInstance()</code></td><td>インスタンスか（合成アークがあって初めて True）</td></tr>
<tr><td><code>prim.IsInstanceProxy()</code></td><td>インスタンスプロキシか</td></tr>
<tr><td><code>prim.GetPrototype()</code> / <code>stage.GetPrototypes()</code></td><td>プロトタイプ</td></tr>
<tr><td><code>prototype.GetInstances()</code></td><td>そのプロトタイプのインスタンス</td></tr>
<tr><td><code>stage.Traverse(Usd.TraverseInstanceProxies())</code></td><td>プロキシも含めて辿る</td></tr>
<tr><td><code>UsdUtils.ComputeUsdStageStats(stage)</code></td><td>統計</td></tr>
<tr><td><code>usdview --camera ExCam_01 --quitAfterStartup</code></td><td>カメラ指定・起動だけ計測</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="raw", title="📊 どこでインスタンス化する？", desc="インスタンス化する階層を選ぶと、原典の統計とトレードオフを表示します。",
             html="""<div class="chips" id="niM"><button type="button" data-v="0">なし</button><button type="button" data-v="1">component（箱・パレット・ラック）</button><button type="button" data-v="2">Rack_BoxPallet（入れ子）</button></div><div class="log" id="niO"></div>""",
             js="""{const R=[['44,408','0','0','27.77s','すべて編集できるが重い'],['1,711','1,450','3','18.98s','箱ごとの位置・回転・可視性は instanceable プリムで調整できる'],['1,482','25','1','5.31s','最速。ただし箱ごとのローカルな調整は<b>無視</b>され、多様さが失われる']];
const O=document.getElementById('niO');const d=i=>{document.querySelectorAll('#niM button').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.v===i));const r=R[i];O.innerHTML='Prims <b>'+r[0]+'</b> ／ Instances <b>'+r[1]+'</b> ／ Prototypes <b>'+r[2]+'</b> ／ 起動 <b>'+r[3]+'</b><br>'+r[4]};
document.getElementById('niM').addEventListener('click',e=>{const b=e.target.closest('button');if(b)d(+b.dataset.v)});d(1);}"""),
    ],
    cards=[
        ["Scenegraph instancing", "シーングラフ・インスタンシング", "サブグラフをプロトタイプにして共有する、合成ベースのインスタンシング。"],
        ["Prototype", "プロトタイプ", "一意の共有されるサブ構造。編集不可。"],
        ["Instance", "インスタンス", "プロトタイプの繰り返し。"],
        ["Instanceable prim", "instanceable プリム", "インスタンスの変更可能なルート。"],
        ["Instance proxy", "インスタンスプロキシ", "プロトタイプのプリムの読み取り専用の代理。"],
        ["Explicit instances, implicit prototypes", "明示的インスタンス・暗黙のプロトタイプ", "プロトタイプは合成アークから決まる。"],
        ["Nested instancing", "入れ子のインスタンシング", "インスタンスの中にインスタンス。"],
    ],
    traps=[
        ("アークなしは 0", "合成アークのない instanceable プリムからはプロトタイプができない（補足・実行確認済み）。"),
        ("ルートは編集できる", "instanceable プリムの translate などは有効。子孫（プロキシ）は不可。"),
        ("上で止めるほど速いが硬い", "入れ子にするとローカルな調整が無視される。"),
        ("プロトタイプは同じアークの組から", "同じ参照（と同じ合成）を共有するものが1つのプロトタイプを共有。"),
        ("プロキシは任意", "性能を気にしないツールはプロキシのトラバースで普通に読める。"),
    ],
    quiz=[
        dict(d="Content Aggregation", en="Which metadata enables scenegraph instancing on a prim?", ja="プリムのシーングラフ・インスタンシングを有効にするメタデータは？", o=[["kind = \"instance\"", ""], ["active = false (deactivate)", "active = false（非アクティブ化）"], ["instanceable = true", ""], ["prototype = true", ""]], a=2, x=""),
        dict(d="Content Aggregation", en="What does 'explicit instances, implicit prototypes' mean?", ja="「明示的なインスタンス、暗黙のプロトタイプ」とは？", o=[["You mark candidates; USD derives prototypes from arcs", "候補を示せば USD がプロトタイプを導く"], ["You must define every prototype explicitly yourself", "プロトタイプはすべて自分で明示的に定義する"], ["Prototypes are authored by hand in a layer", "プロトタイプはレイヤーに手で書いておく"], ["Instances are created automatically for any copy", "どのコピーにも自動でインスタンスが作られる"]], a=0, x=""),
        dict(d="Content Aggregation", en="Three prims have instanceable = True and only local translate opinions, no composition arcs. How many prototypes are generated?", ja="instanceable = True でローカルの translate だけ、合成アークなしのプリム3つ。プロトタイプはいくつ？", o=[["1", ""], ["3", ""], ["Error", "エラー"], ["0", ""]], a=3, x="補足・実行確認済み。"),
        dict(d="Content Aggregation", en="Which part of an instance is editable?", ja="インスタンスのどこが編集できる？", o=[["The instance proxies below the root", "ルートの下のインスタンスプロキシ"], ["The instanceable prim (the instance root)", "instanceable プリム（インスタンスのルート）"], ["The shared prototype under /__Prototype", "/__Prototype の下の共有プロトタイプ"], ["Nothing; instances are fully read-only", "どこも（完全に読み取り専用）"]], a=1, x=""),
        dict(d="Debugging and Troubleshooting", en="Which API reports totalPrimCount, totalInstanceCount, and prototypeCount for a stage?", ja="ステージの totalPrimCount・totalInstanceCount・prototypeCount を報告する API は？", o=[["UsdUtils.ComputeUsdStageStats", ""], ["Usd.Stage.ComputeStageStats", ""], ["UsdGeom.ComputeInstanceStats", ""], ["Sdf.Layer.GetPrimAndInstanceStats", ""]], a=0, x=""),
        dict(d="Content Aggregation", en="Two RobotArm prims reference RobotArm.usd with instanceable = true, and one Conveyor references Conveyor.usd with instanceable = true. How many prototypes?", ja="RobotArm.usd を参照する2本と Conveyor.usd を参照する1つ、すべて instanceable。プロトタイプは？", o=[["3", ""], ["1", ""], ["0", ""], ["2", ""]], a=3, x="腕で1つ、コンベアで1つ（インスタンス1つ）。"),
        dict(d="Content Aggregation", en="What is the key trade-off of moving instancing higher in the prim hierarchy (nested instancing on racks)?", ja="インスタンス化を階層の上へ移す（ラックで入れ子）ときのトレードオフは？", o=[["Slower, but each box becomes freely editable", "遅くなるが、各箱を自由に編集できる"], ["No change, since prototypes are shared anyway", "プロトタイプは共有なので何も変わらない"], ["Faster, but local edits inside instances are lost", "速くなるが、インスタンス内のローカルな値は効かない"], ["Prototypes become editable through the rack prims", "棚のプリムを通してプロトタイプが編集できる"]], a=2, x=""),
        dict(d="Pipeline Development", en="A non-performance-sensitive script wants to read instanced data as if instancing were disabled. What should it do?", ja="性能を気にしないスクリプトが、インスタンス化されたデータを普通に読みたい。どうする？", o=[["Edit the prototypes under /__Prototype_1", "/__Prototype_1 の下を編集する"], ["Traverse with Usd.TraverseInstanceProxies()", "TraverseInstanceProxies() で走査"], ["Flatten the stage before reading it", "読む前にステージをフラット化する"], ["It cannot; instanced data is hidden", "できない（インスタンスは隠れている）"]], a=1, x=""),
        dict(d="Visualization", en="In usdview's tree view legend, how are instances and prototypes shown?", ja="usdview のツリーの凡例で、インスタンスとプロトタイプの表示は？", o=[["Instances red; prototypes and proxies green", "インスタンスは赤、プロトタイプとプロキシは緑"], ["Both in italics, with a small lock icon beside", "両方とも斜体で、横に小さな鍵アイコン"], ["Both hidden unless Show > Instances is on", "Show > Instances を有効にしないと非表示"], ["Instances light blue; prototypes dark blue", "インスタンスは水色、プロトタイプは紺色"]], a=3, x=""),
        dict(d="Content Aggregation", en="Which is a common nested instancing pattern?", ja="よくある入れ子のインスタンシングのパターンは？", o=[["Instanced components holding instanced materials", "マテリアルもインスタンス化したコンポーネント"], ["Instanced sublayers placed inside a layer stack", "レイヤースタック内に置いたインスタンス化サブレイヤー"], ["Instanced session layers for each artist", "アーティストごとのインスタンス化したセッションレイヤー"], ["Instanced attributes shared between prims", "プリム間で共有するインスタンス化した属性"]], a=0, x=""),
    ],
    summary=[
        "instanceable = true で有効化。同じ合成アークを共有するものがプロトタイプを共有",
        "プロトタイプ（共有・編集不可）／インスタンス／instanceable プリム（編集可）／プロキシ（読み取り専用）",
        "明示的インスタンス・暗黙のプロトタイプ。アークがなければプロトタイプは 0",
        "入れ子でさらに速く。ただしインスタンス内のローカルな調整は無視される",
        "<code>ComputeUsdStageStats</code> と usdview の色分けで確認",
    ],
    new_terms="インスタンスプロキシ（Instance proxy）／入れ子のインスタンシング（Nested instancing）",
    next="<p>第8部の2章目。次は <b>8-3 インスタンスの編集可能性とリファインメント</b>です。</p>",
)
