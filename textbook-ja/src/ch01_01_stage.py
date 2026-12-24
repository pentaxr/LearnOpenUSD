"""1-1 ステージ（Stage）"""
BODY = r"""
<h3>何のためにあるのか</h3>
<p>Unity でシーンを開くと、Hierarchy に今のシーンの中身が並びます。USD では、その中身が<b>1つのファイルとは限らず</b>、車・建物・人など別々のファイルや、担当ごとのレイヤーを組み合わせてできています。そこで「組み合わせた結果、今シーンに何があるか」を1か所で見せる窓が必要になります。それがステージです。</p>
<p>流れは次のとおりです。①ルートのファイルを開く → ②USD がそこから参照されている全部のファイルを合成する → ③合成結果のシーングラフ（プリムの木）がステージとして見える。プログラムからは、この木を <code>Usd.Stage</code> 経由で読み書きします。</p>

<h3>ステージとは何か</h3>
  <p>ステージ（Stage）は、<b class="k">シーンに何があるかを示すシーングラフ（Scenegraph）</b>を見せてくれるものです。シーングラフは、プリム（Prim）と呼ばれるオブジェクトの階層です。プリムはジオメトリ、マテリアル、ライト、整理用のグループなど、シーンのあらゆる要素になります。</p>
  <p>DCC ツールで開く「シーン」や「ショット」をイメージするとよいでしょう。ステージは1つの USD ファイルだけでできていることもあれば（例：ロボット1台）、多数の USD ファイルを取り込んだファイルからできていることもあります（例：ロボットが何台も並ぶ工場）。</p>

  <div class="box analogy"><span class="lbl">たとえ（補足）</span>Unity でいえば、ステージは「Hierarchy ウィンドウに今見えている最終結果」に近いものです。その中身は複数のファイル（レイヤー）から組み立てられています。</div>

  <h3>ステージ ＝ 合成の結果</h3>
  <p>ステージは、シーングラフに寄与する1つ以上のファイルを<b class="k">合成した結果</b>です。この「どう組み合わせるか」を決めるアルゴリズムが合成（Composition）です。USD では、組み合わせる素材のことをファイルではなくレイヤー（Layer）と呼びます。USD のデータは必ずしもファイルに保存されている必要がないためです。</p>

  <figure>
    <svg viewBox="0 0 340 250" role="img" aria-label="4つのUSDファイルがステージに合成される図">
      <defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#76b900"/></marker></defs>
      <g font-family="sans-serif" font-size="11">
        <g fill="#e7f5ff" stroke="#1c7ed6">
          <rect x="6" y="10" width="78" height="30" rx="6"/><rect x="90" y="10" width="78" height="30" rx="6"/>
          <rect x="174" y="10" width="78" height="30" rx="6"/><rect x="258" y="10" width="78" height="30" rx="6"/>
        </g>
        <g fill="#1d2330" text-anchor="middle">
          <text x="45" y="29">Car.usd</text><text x="129" y="29" font-size="9.5">Environment.usd</text>
          <text x="213" y="29">Lighting.usd</text><text x="297" y="29">Cameras.usd</text>
        </g>
        <g stroke="#76b900" stroke-width="2" marker-end="url(#ar)">
          <line x1="45" y1="42" x2="150" y2="96"/><line x1="129" y1="42" x2="162" y2="94"/>
          <line x1="213" y1="42" x2="178" y2="94"/><line x1="297" y1="42" x2="190" y2="96"/>
        </g>
        <text x="236" y="76" fill="#4e7a00" font-weight="700">合成 Composition</text>
        <rect x="70" y="100" width="200" height="140" rx="12" fill="#ebfbee" stroke="#76b900" stroke-width="2"/>
        <text x="170" y="120" text-anchor="middle" font-weight="700" fill="#1d2330" font-size="13">Stage（合成済みシーングラフ）</text>
        <g fill="#1d2330" font-family="monospace" font-size="11">
          <text x="90" y="144">/World</text>
          <text x="106" y="164">├ Car</text><text x="106" y="182">├ Environment</text>
          <text x="106" y="200">├ Lighting</text><text x="106" y="218">└ Cameras</text>
        </g>
      </g>
    </svg>
    <figcaption>図1　複数の USD アセットを1つのステージに集約する（原典の図をもとに再構成）</figcaption>
  </figure>

  <p>このような集約（Aggregation）は、建築、工場計画・製造、映画の VFX など、多くのアセットを組み合わせて一体として扱いたい場面で役立ちます。</p>

  <h3>アセットは単独でもステージになる</h3>
  <p>図1の各アセットは、今のステージとは別に<b class="k">単独で開くこともできます</b>。たとえば <code>Car.usd</code> を開くと、それ自身のステージができ、そのステージは <code>Simulation.usd</code> と <code>Geometry.usd</code> から合成されます。</p>
  <figure>
    <svg viewBox="0 0 340 150" role="img" aria-label="Car.usd を単独で開くと独自のステージになる図">
      <g font-family="sans-serif" font-size="11">
        <rect x="8" y="10" width="150" height="130" rx="10" fill="#ebfbee" stroke="#76b900" stroke-width="2"/>
        <text x="83" y="30" text-anchor="middle" font-weight="700" fill="#1d2330">工場のステージ</text>
        <rect x="24" y="44" width="118" height="26" rx="6" fill="#fff" stroke="#1c7ed6"/><text x="83" y="61" text-anchor="middle" fill="#1d2330">Car.usd</text>
        <rect x="24" y="76" width="118" height="22" rx="6" fill="#fff" stroke="#adb5bd"/><text x="83" y="91" text-anchor="middle" fill="#5b6475">Environment.usd …</text>
        <path d="M144 57 C 170 57, 170 57, 182 57" stroke="#76b900" stroke-width="2" fill="none" stroke-dasharray="4 3"/>
        <text x="163" y="50" text-anchor="middle" fill="#4e7a00" font-size="10">単独で開く</text>
        <rect x="184" y="10" width="150" height="130" rx="10" fill="#ebfbee" stroke="#76b900" stroke-width="2"/>
        <text x="259" y="30" text-anchor="middle" font-weight="700" fill="#1d2330">Car.usd のステージ</text>
        <rect x="200" y="44" width="118" height="26" rx="6" fill="#fff" stroke="#1c7ed6"/><text x="259" y="61" text-anchor="middle" fill="#1d2330">Simulation.usd</text>
        <rect x="200" y="78" width="118" height="26" rx="6" fill="#fff" stroke="#1c7ed6"/><text x="259" y="95" text-anchor="middle" fill="#1d2330">Geometry.usd</text>
      </g>
    </svg>
    <figcaption>図2　どのアセットも、開けばそれ自身のステージになる</figcaption>
  </figure>

  <h3>ステージを正しく使うと得られるもの</h3>
  <table>
    <tr><th>メリット</th><th>中身</th></tr>
    <tr><td><b>モジュール性</b><br><span class="en">Modularity</span></td><td>元のファイルを書き換えずに個々の要素を変更できる＝<b class="k">非破壊編集（non-destructive editing）</b>。モジュール化したシーン要素で柔軟に作業できる。</td></tr>
    <tr><td><b>スケーラビリティ</b><br><span class="en">Scalability</span></td><td>大きなデータセットを効率よく扱える。たとえばペイロード（Payload）を使う（後の合成の章で詳しく学ぶ）。</td></tr>
  </table>

  <h3>ルートレイヤー（Root Layer）</h3>
  <p>すべてのステージには<b class="k">ルートレイヤー</b>があります。ステージが最初に開くレイヤーで、レイヤースタック（LayerStack）の起点になります。ただし、データの大半はほかのレイヤーに置かれていることもあります。<code>CreateNew()</code> で作ると、渡したファイルがルートレイヤーになります。また、ほかのレイヤーを足さない限り、ステージへの編集はルートレイヤーに書き込まれます。</p>
  <figure>
    <svg viewBox="0 0 340 168" role="img" aria-label="ルートレイヤーとサブレイヤーのスタック">
      <g font-family="sans-serif" font-size="11">
        <text x="10" y="16" fill="#5b6475">強い ▲</text><text x="10" y="162" fill="#5b6475">弱い ▼</text>
        <rect x="60" y="8" width="220" height="34" rx="6" fill="#fff" stroke="#adb5bd" stroke-dasharray="4 3"/>
        <text x="170" y="29" text-anchor="middle" fill="#5b6475">セッションレイヤー（補足）</text>
        <rect x="60" y="52" width="220" height="40" rx="6" fill="#ebfbee" stroke="#76b900" stroke-width="2"/>
        <text x="170" y="70" text-anchor="middle" font-weight="700" fill="#1d2330">ルートレイヤー</text>
        <text x="170" y="85" text-anchor="middle" fill="#1d2330" font-family="monospace">root_layer_example.usda</text>
        <rect x="80" y="104" width="200" height="34" rx="6" fill="#e7f5ff" stroke="#1c7ed6"/>
        <text x="180" y="125" text-anchor="middle" fill="#1d2330" font-family="monospace">extra_layer.usdc（サブレイヤー）</text>
        <path d="M70 92 v29 h10" stroke="#1c7ed6" fill="none" stroke-width="1.5"/>
        <text x="300" y="75" fill="#4e7a00" font-size="10" text-anchor="middle">既定の</text>
        <text x="300" y="88" fill="#4e7a00" font-size="10" text-anchor="middle">編集先</text>
      </g>
    </svg>
    <figcaption>図3　ルートレイヤーにサブレイヤーを足した状態（原典 Example 4 を図解）</figcaption>
  </figure>
  <div class="box note"><span class="lbl">補足（原典外・usd-core 26.11 で実行確認済み）</span><code>stage.GetLayerStack()</code> を表示すると、ルートレイヤーの<b>上</b>に <code>…-session.usda</code> という匿名のセッションレイヤー（Session Layer）が入っています。一時的な上書き用の層で、詳しくは「Edit Targets and Layer Muting」の章で扱います。</div>
"""

API = r"""
<div class="box note"><span class="lbl">API 早見表</span>
  <div class="scroll-x"><table>
    <tr><th>API</th><th>何をする</th></tr>
    <tr><td><code>Usd.Stage.CreateNew(path)</code></td><td>新しいファイルをルートレイヤーにしてステージを作る</td></tr>
    <tr><td><code>Usd.Stage.Open(path)</code></td><td>既存ファイルをステージとして開く</td></tr>
    <tr><td><code>Usd.Stage.CreateInMemory()</code></td><td>メモリだけにあるステージを作る</td></tr>
    <tr><td><code>stage.Save()</code></td><td>ステージに寄与する<b>編集済みレイヤーをすべて</b>保存</td></tr>
    <tr><td><code>stage.Export(path)</code></td><td>ステージをファイルに書き出す</td></tr>
    <tr><td><code>stage.GetRootLayer()</code></td><td>ルートレイヤー（<code>Sdf.Layer</code>）を返す</td></tr>
    <tr><td><code>stage.ExportToString()</code></td><td>ステージの内容を文字列で返す（確認用）</td></tr>
  </table></div></div>
"""

SIM_HTML = r"""
<div class="btns">
      <button data-a="new">CreateNew("a.usda")</button>
      <button data-a="mem">CreateInMemory()</button>
      <button data-a="def">DefinePrim("/World")</button>
      <button data-a="save">Save()</button>
      <button data-a="exp">Export("b.usda")</button>
      <button data-a="reset" class="reset">リセット</button>
    </div>
    <div class="sim">
      <div class="pane"><h4>🧠 メモリ上のステージ</h4><pre id="memView">（まだない）</pre></div>
      <div class="pane"><h4>💾 ディスク</h4><pre id="diskView">（空）</pre></div>
    </div>
    <div class="log" id="simLog">まずは CreateNew か CreateInMemory を押してください。</div>
  
"""

SIM_JS = r"""
/* ③-2 API シミュレーター */
let st=null,disk={};
const memV=document.getElementById('memView'),diskV=document.getElementById('diskView'),logV=document.getElementById('simLog');
const usda=prims=>'#usda 1.0\n'+prims.map(p=>`def Xform "${p.slice(1)}" {}`).join('\n');
function draw(){
  memV.textContent=st?`${st.mem?'匿名レイヤー（メモリのみ）':'root = '+st.file}\n\n${usda(st.prims)}`:'（まだない）';
  diskV.textContent=Object.keys(disk).length?Object.entries(disk).map(([f,c])=>`📄 ${f}\n${c}`).join('\n\n'):'（空）';
}
document.querySelector('#w1 .btns').addEventListener('click',e=>{
  const a=e.target.dataset.a;if(!a)return;let m='';
  if(a==='reset'){st=null;disk={};m='リセットしました。'}
  else if(a==='new'){st={file:'a.usda',prims:[],mem:false};disk['a.usda']=usda([]);m='CreateNew：a.usda がルートレイヤーになり、ディスクにも空のファイル（#usda 1.0 だけ）が作られます。'}
  else if(a==='mem'){st={prims:[],mem:true};m='CreateInMemory：ディスクには何も書かれません。'}
  else if(!st){m='先にステージを作ってください。'}
  else if(a==='def'){if(!st.prims.includes('/World'))st.prims.push('/World');m='DefinePrim：メモリ上のステージだけが変わります。ディスクはまだ古いまま。'}
  else if(a==='save'){if(st.mem)m='⚠ Save：匿名レイヤーは保存されません（警告のみ）。ファイルにしたいなら Export。';else{disk[st.file]=usda(st.prims);m='Save：編集済みレイヤー（ここでは a.usda）がディスクに書き込まれました。'}}
  else if(a==='exp'){disk['b.usda']='#usda 1.0\n(doc = "Generated from Composed Stage…")\n'+usda(st.prims).split('\n').slice(1).join('\n');m='Export：合成結果を1枚にまとめた b.usda を書き出しました（元のレイヤー構成は変わらない）。'}
  logV.textContent=m;draw();
});
draw();


"""

CH = dict(
    id="1-1", part=1, title="ステージ", title_en="Stage",
    domains=["model", "comp", "pipe", "agg"],
    sources=[("Setting the Stage › Stage", "stage-setting/stage.html")],
    learn=[
        "ステージ（Stage）が「ファイル」ではなく<b class=\"k\">合成済みのシーングラフ</b>である理由",
        "ステージ・レイヤー（Layer）・合成（Composition）の関係",
        "ステージを使うメリット：モジュール性（Modularity）とスケーラビリティ（Scalability）",
        "<code>Usd.Stage.CreateNew</code> / <code>Open</code> / <code>Save</code> / <code>CreateInMemory</code> / <code>Export</code> / <code>GetRootLayer</code> の使い分け",
        "ルートレイヤー（Root Layer）とサブレイヤー（Sublayer）の基本",
    ],
    body=BODY,
    code_lead="<p>原典の4つの例を、<b>Python（どう作るか）</b>と<b>usda（何ができるか）</b>で並べて見ます。実行結果は usd-core で実際に動かしたものです。</p>",
    examples=[
        dict(title="例1・2：作る → 開く → プリムを足す → 保存", run=True, py='''
from pxr import Usd                     # Usd モジュールを読み込む

# 例1：新しいファイルを作り、ステージとして開く
stage = Usd.Stage.CreateNew("first_stage.usda")
print(stage.ExportToString(addSourceFileComment=False))  # 中身は空（ヘッダーだけ）

# 例2：既存ファイルを開いて、編集して、保存
stage = Usd.Stage.Open("first_stage.usda")
stage.DefinePrim("/World", "Xform")     # 変化が見えるようプリムを追加
stage.Save()                            # 編集をルートレイヤーへ書き出す
print(stage.ExportToString(addSourceFileComment=False))
''', usda_title="first_stage.usda（保存後）", usda='''
#usda 1.0               # 1行目：usda 形式とバージョンの宣言

def Xform "World"       # 型 Xform のプリム「World」を定義
{                       # ここにプロパティや子プリムが入る
}
'''),
        dict(title="例3：メモリ上にステージを作る", run=True, py='''
from pxr import Usd

stage = Usd.Stage.CreateInMemory()        # ディスクには何も書かない
stage.DefinePrim("/World", "Xform")       # メモリ上のステージに追加
stage.Export("in_memory_stage.usda")      # 必要になったら初めてファイル化
print(open("in_memory_stage.usda").read())
''', usda_title="in_memory_stage.usda（Export の結果）", usda='''
#usda 1.0                       # 形式の宣言
(                               # レイヤーのメタデータ開始
    doc = """Generated from Composed Stage of root layer
"""                             # 「合成済みステージから生成」と自動記入
)                               # メタデータ終わり

def Xform "World"               # 追加したプリム
{
}
''', note="テストの一時データ、プロシージャル生成、検証してから保存したい場合など、<b class=\"k\">不要なファイル書き込みを避けたいとき</b>に <code>CreateInMemory()</code> を使います。"),
        dict(title="例4：ルートレイヤーを扱う", run=True, py='''
from pxr import Usd, Sdf

stage = Usd.Stage.CreateNew("root_layer_example.usda")
root: Sdf.Layer = stage.GetRootLayer()        # ルートレイヤー（Sdf.Layer）を取得
stage.DefinePrim("/World", "Xform")

extra = Sdf.Layer.CreateNew("extra_layer.usdc")  # 別形式（バイナリ）のレイヤー
root.subLayerPaths.append("./extra_layer.usdc")  # 相対パスでサブレイヤーに追加

stage.Save()                                  # 編集されたレイヤーを保存
extra.Save()                                  # レイヤー単体でも保存できる
print(root.ExportToString())
''', usda_title="root_layer_example.usda", usda='''
#usda 1.0                   # 形式の宣言
(                           # レイヤーのメタデータ
    subLayers = [           # サブレイヤーの一覧（上ほど強い）
        @./extra_layer.usdc@    # @…@ はアセットパスの書き方
    ]
)

def Xform "World"           # ルートレイヤーに書かれたプリム
{
}
''', note="ポイントは、<b class=\"k\">ステージは Usd.Stage、レイヤーは Sdf.Layer</b> という別のクラスで扱われることです。サブレイヤーは <code>.usda</code> と <code>.usdc</code> のように別の形式でもかまいません。"),
    ],
    api_table=API,
    widgets=[
        dict(kind="layers", title="🧩 レイヤーを切り替えて、ステージ（合成結果）の変化を見る",
             desc="スイッチでレイヤーを外すと、そのレイヤーが寄与していたプリムが合成結果から消えます。階層はタップで開閉できます。",
             root="stage.usda（ルート）", rootFile="stage.usda", base={"/World": "Xform"},
             order=["/World/Car", "/World/Car/Body", "/World/Car/Wheels", "/World/Environment", "/World/Lighting", "/World/Cameras"],
             layers=[
                 dict(file="shot_override.usda", vals={"/World/Car/Body": {"color": "red"}}),
                 dict(file="Car.usda", prims={"/World/Car": "Xform", "/World/Car/Body": "Mesh", "/World/Car/Wheels": "Xform"}, vals={"/World/Car/Body": {"color": "blue"}}),
                 dict(file="Environment.usda", prims={"/World/Environment": "Xform", "/World/Environment/Ground": "Mesh"}),
                 dict(file="Lighting.usda", prims={"/World/Lighting": "Scope", "/World/Lighting/Sun": "DistantLight"}),
                 dict(file="Cameras.usda", prims={"/World/Cameras": "Scope", "/World/Cameras/Main": "Camera"}),
             ],
             note="※ shot_override.usda は「上にあるほど強い」をのぞき見るための補足です。強さの順序（Strength Ordering）は合成の章で詳しく学びます。"),
        dict(kind="raw", title="🧪 Stage API シミュレーター：メモリとディスクの違い",
             desc="ボタンを順に押して、どの操作でディスクのファイルが変わるかを確かめましょう。", html=SIM_HTML, js=SIM_JS),
    ],
    cards=[
        ["Stage", "ステージ", "合成済みのシーングラフ。Usd.Stage で扱う。"],
        ["Layer", "レイヤー", "シーン記述の入れ物。多くはファイルだがメモリのみも可。Sdf.Layer。"],
        ["Composition", "合成", "複数レイヤーを組み合わせてステージを作るアルゴリズム。"],
        ["Scenegraph", "シーングラフ", "プリムをノードとしてつないだ階層構造。"],
        ["Root Layer", "ルートレイヤー", "ステージが最初に開くレイヤー。レイヤースタックの起点。"],
        ["Sublayer", "サブレイヤー", "レイヤーのメタデータ subLayers で積み重ねるレイヤー。"],
        ["Non-destructive editing", "非破壊編集", "元ファイルを書き換えずに変更を重ねること。Modularity の核。"],
        ["Payload", "ペイロード", "読み込みを後回しにできる合成アーク。Scalability に効く。"],
    ],
    traps=[
        ("ステージ ≠ ファイル", "「ステージはトップレベルの USD ファイルである」は誤り寄り。ステージは<b>1つ以上のレイヤーを合成した結果</b>のシーングラフです。ファイルなのはレイヤーのほう（しかもメモリだけのレイヤーもある）。"),
        ("Save はルートだけではない", "<code>stage.Save()</code> は、ステージに寄与する<b>編集済みのレイヤーすべて</b>を保存します。"),
        ("メモリ上のステージは Save では残らない（補足・実行確認済み）", "<code>CreateInMemory()</code> のルートレイヤーは匿名レイヤー（anonymous layer）なので、<code>Save()</code> しても警告が出るだけです。ファイルにするには <code>Export()</code>。"),
        ("Export は「合成結果」を書く（補足・実行確認済み）", "<code>stage.Export()</code> の出力には <code>Generated from Composed Stage</code> と入ります。合成済みの内容を1枚にまとめて（フラット化して）書き出す動作です。レイヤー構成をそのまま保存したいなら <code>Save()</code>。"),
        ("非破壊編集＝Modularity", "「元ファイルを変えずに個別要素を変更できる」は <b>Modularity</b>、「大きなデータを効率よく扱う（payload など）」は <b>Scalability</b>。"),
    ],
    quiz=[
        dict(d="Data Modeling", en="Which statement best describes a USD stage?", ja="USD のステージを最もよく説明しているのはどれ？", o=[["A single .usd file stored on disk that holds every prim", "全プリムを含む、ディスク上の1つの .usd ファイル"], ["A binary cache of the scene that only renderers read", "レンダラーだけが読む、シーンのバイナリキャッシュ"], ["The composed scenegraph of a root layer and its layers", "ルートレイヤーとその寄与レイヤーを合成したシーングラフ"], ["The list of sublayer file paths stored in the root layer", "ルートレイヤーに保存されたサブレイヤーのパス一覧"]], a=2, x="ステージはファイルではなく「合成結果」。A は TRAP 1 のひっかけ。D はルートレイヤーのメタデータ subLayers の説明です。"),
        dict(d="Pipeline Development", en="You need a temporary stage for a unit test and do not want anything written to disk unless validation passes. Which call should you start with?", ja="単体テスト用に一時的なステージが必要。検証に通るまでディスクに何も書きたくない。最初に呼ぶのは？", o=[["Usd.Stage.CreateNew(\"test.usda\")", ""], ["Usd.Stage.Open(\"test.usda\")", ""], ["Sdf.Layer.CreateNew(\"test.usda\")", ""], ["Usd.Stage.CreateInMemory()", ""]], a=3, x="CreateInMemory はルートレイヤーがメモリのみ。必要になったら Export でファイル化します。CreateNew と Sdf.Layer.CreateNew はその場でファイルを作ります（補足：実行確認済み）。"),
        dict(d="Pipeline Development", en="A stage is opened with Usd.Stage.Open(\"shot.usda\"), a prim is defined, and stage.Save() is called. No other layers or edit targets were set. Where is the new prim written?", ja="Open で開いてプリムを定義し Save。ほかのレイヤーや編集先は設定していない。新しいプリムはどこに書かれる？", o=[["To the root layer, shot.usda", "ルートレイヤー shot.usda"], ["To a new file next to shot.usda", "shot.usda の隣の新しいファイル"], ["Nowhere; Save() only flattens the stage in memory", "どこにも書かれない（Save はメモリ上でフラット化するだけ）"], ["To the session layer, which is saved automatically", "自動保存されるセッションレイヤー"]], a=0, x="ほかのレイヤーを足さない限り、編集はルートレイヤーに書かれます。セッションレイヤーは既定の編集先ではなく、Save でも保存されません（匿名レイヤー）。"),
        dict(d="Content Aggregation", en="A stage has a root layer with two sublayers. Two of the three layers were edited. What does stage.Save() do?", ja="ルートレイヤー＋サブレイヤー2枚のステージで、3枚中2枚を編集した。stage.Save() は何をする？", o=[["Saves only the root layer", "ルートレイヤーだけ保存"], ["Saves all edited layers that contribute to the stage", "ステージに寄与する編集済みレイヤーをすべて保存"], ["Writes one flattened file that replaces the root layer", "フラット化した1ファイルでルートを置き換える"], ["Raises an error because multiple layers are dirty", "複数レイヤーが未保存なのでエラー"]], a=1, x="原典どおり「複数レイヤーがあれば、編集された寄与レイヤーをすべて保存」。C は Export の動作と混同させるひっかけ。"),
        dict(d="Composition", en="Which benefit of stages lets teams modify individual scene elements without altering the original files?", ja="元のファイルを変えずに個々の要素を変更できる、ステージのメリットはどれ？", o=[["Modularity (non-destructive editing)", "モジュール性（非破壊編集）"], ["Scalability through lazy loading", "遅延ロードによるスケーラビリティ"], ["Scenegraph instancing of assets", "アセットのシーングラフ・インスタンシング"], ["Flattening every layer into one file", "すべてのレイヤーを1ファイルにフラット化"]], a=0, x="非破壊編集は Modularity。Scalability は payload などで大きなデータを扱うこと。"),
    ],
    summary=[
        "ステージ（Stage）＝<b>合成済みのシーングラフ</b>。プリムの階層を見せる",
        "中身は1つ以上のレイヤー（Layer）。組み合わせ方が合成（Composition）",
        "どのアセットも単独で開けば、それ自身のステージになる",
        "メリット：Modularity（非破壊編集）と Scalability（payload など）",
        "API：<code>CreateNew</code> / <code>Open</code> / <code>Save</code> / <code>CreateInMemory</code> / <code>Export</code> / <code>GetRootLayer</code>",
        "ルートレイヤーはレイヤースタックの起点で、既定の書き込み先",
    ],
    new_terms="ルートレイヤー（Root Layer）／セッションレイヤー（Session Layer）／匿名レイヤー（Anonymous Layer）／フラット化（Flatten）／非破壊編集（Non-destructive editing）",
    next="<p>第1部 Setting the Stage の1章目。次は <b>1-2 プリム（Prims）</b>で、ステージの中身であるプリムそのものを学びます。</p>",
)
