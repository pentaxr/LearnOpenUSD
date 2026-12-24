"""7-4 データ変換（What Is Data Transformation? + 階層の変換 + エクスポートオプション）"""
import importlib.util
from pathlib import Path
_s = importlib.util.spec_from_file_location("_obj2usd", Path(__file__).with_name("_obj2usd.py"))
O = importlib.util.module_from_spec(_s); _s.loader.exec_module(O)

BODY = r"""
<h3>何をする段階か</h3>
<p>抽出（7-2）でできた USD は元の形式に忠実ですが、そのままでは使う人の都合（スタジオのフォルダ構成、名前の付け方、軽さ）に合わないことがあります。変換は、<b>抽出した USD を入力にして、使う人に合わせて作り変える</b>段階です。抽出と分けておくことで、同じ抽出結果から、別々の利用者がそれぞれの変換を作れます。</p>

<h3>データ変換とは</h3>
<p>データ変換は、利用者がデータを<b>自分のニーズに合わせる</b>ためのものです。DCC の開発者は理想的には抽出を担い、変換はサードパーティが拡張できるよう<b>開いておく</b>ことができます。主な要素：</p>
<ul><li>エクスポートオプション</li><li>コンテンツの再構成</li><li>最適化（例：メッシュの結合）</li></ul>
<p>OpenUSD が新しい業界・分野へ広がるにつれ、エクスポーターも変化する要件に適応する必要があります。この柔軟さが将来のユースケースへの対応を容易にします。</p>

<h3>変換コードの再利用</h3>
<p>エクスポートオプション・最適化・アセット構造のコードは、どれも<b>OpenUSD のデータの上で動く</b>ので、アプリをまたいで共有できます。ソース形式からの抽出コードはほぼ固有ですが、特定のクライアントやワークフロー向けの変換は<b>複数のエクスポーターで再利用</b>できるよう設計できます。</p>

<h3>DCC エクスポーター</h3>
<ul>
<li>主要なユーザーワークフローで良い体験になる変換を用意する。多くのユーザーがゲームエンジンの 3D コンフィギュレーター向けに書き出すなら、開発者なしで<b>そのまま動く</b>ように</li>
<li>同時に、開発者が使う変換を選び、<b>独自の変換を追加できる変換パイプライン</b>を提供する</li>
</ul>

<h3>ラウンドトリップと変換の機会</h3>
<ul>
<li>往復（インポートとエクスポート）するワークフローでは<b>変換を最小限</b>に。大きな変換は元に戻すのを難しくし、情報の欠落や不整合につながる</li>
<li>変換は、ワークフローやクライアントに関係ないデータを<b>刈り取る</b>好機</li>
<li>逆に、サードパーティが追加データを足したり、抽出が未対応のデータを取り出したりする処理を、変換パイプラインの<b>初期のステップ</b>で扱える</li>
<li>生の抽出結果のステージを使って、マルチワークストリーム向けに<b>疎な上書き</b>として書き出すこともできる</li>
<li>変換ステップは抽出と<b>同じプロセスでなくてよい</b>。別プロセスやクラウドサービス、書き出し後のポストプロセスでもよい</li>
</ul>

<h3>出力の形</h3>
<ul>
<li>多くのエンドユーザーは他形式の経験から<b>単一ファイルの書き出し</b>を期待する。たいていはそれを既定にするのが理にかなう</li>
<li>実際には多くの組織に確立したアセット構造があり、書き出しはそれに合わせて変換する必要がある（合成、パラメーター化、ワークストリーム）</li>
<li>書き出しが大きなアセット構造の<b>1つのワークストリーム</b>なら、新しいプリムの定義、既存プリムへの上書き、またはその両方になりうる。エクスポーターは抽出結果を、そのワークストリーム固有の寄与に<b>絞り込む</b>必要がある</li>
<li>エクスポートオプションには、出力形式に合わせるための選択と、ワークフロー要件のためのものがある。<b>エクスポートオプションは抽出ではなく変換</b>と考えるのが良い習慣</li>
</ul>

<h3>演習 1：プリム階層の変換（必須のステップ）</h3>
<p>obj2usd の出力は、OBJ の平らな階層を忠実に表すので、擬似ルートの下に複数のプリムが並びます。これには2つの使いにくさがあります：<b>defaultPrim がない</b>ので対象プリムを指定せずに参照できない／defaultPrim を設定しても<b>共通の祖先がない</b>ので、アセット全体を参照できない。そこで <code>set_default_prim()</code> で <code>/World</code> を作り、<code>Usd.NamespaceEditor</code> で全プリムを付け替えます。エンドユーザーの体験に重要なので<b>常に実行</b>する変換にします（6-2 と同じ手法）。usdchecker のエラーは<b>0</b>になり、完全に準拠したアセットになります。</p>

<h3>演習 2：エクスポートオプションを足す（任意のステップ）</h3>
<p><code>--up-axis Z</code> を選ぶと <code>set_up_axis()</code> が upAxis を Z にし、defaultPrim に<b>補正の回転</b> <code>xformOp:rotateX:unitsResolve = 90</code> を入れて、新しい座標系でも形が上を向くようにします。OBJ は Y-up でも、組織のパイプラインが Z-up なら出力を合わせたいからです。接尾辞 <code>unitsResolve</code> は、変換の目的をユーザーに伝えるための<b>慣習</b>です。</p>
"""

SETUP = O.HEAD + O.extract() + O.MAIN + O.VALIDATE

CH = dict(
    id="7-4", part=7, title="データ変換", title_en="Data Transformation",
    domains=["dx", "pipe", "agg"],
    sources=[("Data Transformation", "data-exchange/data-transformation/index.html"), ("What Is Data Transformation?", "data-exchange/data-transformation/what-is-data-transformation.html"), ("Exercise: Transforming the Prim Hierarchy", "data-exchange/data-transformation/transformation-hierarchy.html"), ("Exercise: Adding an Export Option", "data-exchange/data-transformation/exercise-export-option.html")],
    learn=[
        "変換の3要素：エクスポートオプション、再構成、最適化",
        "変換コードの再利用性と DCC エクスポーターの設計",
        "ラウンドトリップでは変換を最小限に",
        "演習：set_default_prim（必須）と --up-axis（任意のエクスポートオプション）",
    ],
    body=BODY,
    examples=[
        dict(title="演習 1：/World の下へまとめ、defaultPrim を設定", run=True, files=O.FILES, setup=SETUP,
             py=O.SET_DEFAULT_PRIM + O.transform(["set_default_prim(stage)"]) + O.run() + '''
print([str(p.GetPath()) for p in stage.GetPseudoRoot().GetChildren()])
print("defaultPrim:", stage.GetDefaultPrim().GetPath())
print("Cube binding:", UsdShade.MaterialBindingAPI(stage.GetPrimAtPath("/World/Cube")).GetDirectBindingRel().GetTargets())
validate(stage)
''', note="extract() は 7-3 までの完成版（ジオメトリ・マテリアル・メタデータ）を使っています。",
             usda_title="shapes.usda（変換後の骨格）", usda='''
#usda 1.0
(
    # 参照するときの入口
    defaultPrim = "World"
    metersPerUnit = 1
    upAxis = "Y"
)

# すべてが共通の祖先 /World の下に
def Xform "World"
{
    def Mesh "Cube" (
        prepend apiSchemas = ["MaterialBindingAPI"]
    )
    {
        # NamespaceEditor がターゲットも更新
        rel material:binding = </World/Material_001>
    }
    def Material "Material_001" { }
}
'''),
        dict(title="演習 2：--up-axis Z のエクスポートオプション", run=True, files=O.FILES, setup=SETUP + O.SET_DEFAULT_PRIM,
             py=O.SET_UP_AXIS + O.transform(["set_default_prim(stage)", "set_up_axis(stage, args.up_axis)"]) + O.run(up_axis="Z") + '''
world = stage.GetDefaultPrim()
print("upAxis:", UsdGeom.GetStageUpAxis(stage))
print("xformOpOrder:", UsdGeom.Xformable(world).GetXformOpOrderAttr().Get())
print("rotateX:", world.GetAttribute("xformOp:rotateX:unitsResolve").Get())
validate(stage)
''', usda_title="shapes.usda（--up-axis Z）", usda='''
#usda 1.0
(
    defaultPrim = "World"
    # エクスポートオプションで Z に
    upAxis = "Z"
)

def Xform "World"
{
    # 形が上を向くよう補正（目的を接尾辞で示す）
    float xformOp:rotateX:unitsResolve = 90
    uniform token[] xformOpOrder = ["xformOp:rotateX:unitsResolve"]
}
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">完成した obj2usd の transform()</span><div class="scroll-x"><table>
<tr><th>ステップ</th><th>種類</th><th>使う API</th></tr>
<tr><td><code>set_default_prim(stage)</code></td><td>必須（構造の変更）</td><td><code>UsdGeom.Xform.Define</code>, <code>SetDefaultPrim</code>, <code>Usd.NamespaceEditor</code></td></tr>
<tr><td><code>set_up_axis(stage, args.up_axis)</code></td><td>任意（エクスポートオプション）</td><td><code>UsdGeom.SetStageUpAxis</code>, <code>Xformable.AddRotateXOp(opSuffix="unitsResolve")</code></td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="raw", title="🔀 抽出？変換？", desc="処理を選ぶと、どちらのフェーズに属するかを表示します。",
             html="""<div class="chips" id="trM"><button type="button" data-v="0">OBJ の頂点を points に</button><button type="button" data-v="1">--up-axis Z の適用</button><button type="button" data-v="2">スタジオのアセット構造（payload など）に合わせる</button><button type="button" data-v="3">メッシュの結合</button><button type="button" data-v="4">Kd を diffuseColor に</button><button type="button" data-v="5">CAD のアニメーション不要データを刈る</button></div><div class="log" id="trO"></div>""",
             js="""{const R=[['抽出','ソースの概念をできるだけ直接写す'],['変換','エクスポートオプションは抽出ではなく変換と考える'],['変換','コンテンツの再構成。組織のアセット構造に合わせる'],['変換','最適化の例'],['抽出','マテリアルの概念の直接マッピング'],['変換','関係ないデータを刈り取るのは変換の好機']];
const O=document.getElementById('trO');document.getElementById('trM').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;document.querySelectorAll('#trM button').forEach(x=>x.setAttribute('aria-pressed',x===b));const r=R[+b.dataset.v];O.innerHTML='<b>'+r[0]+'</b>：'+r[1]});}"""),
    ],
    cards=[
        ["Data transformation", "データ変換", "利用者のニーズに合わせる任意のステップ群。"],
        ["Export option", "エクスポートオプション", "ユーザーが選ぶ設定。変換の一部と考える。"],
        ["Content restructuring", "コンテンツの再構成", "ソースと異なる構造（/World への集約など）にする。"],
        ["Optimization", "最適化", "メッシュの結合など。"],
        ["Round-trip", "ラウンドトリップ", "往復するなら変換は最小限に。"],
        ["unitsResolve", "unitsResolve", "補正の xformOp に付ける慣習的な接尾辞。"],
    ],
    traps=[
        ("エクスポートオプションは変換", "抽出の一部ではない。"),
        ("往復なら変換を減らす", "大きな変換は逆変換を難しくする。"),
        ("同じプロセスでなくてよい", "変換は別プロセス・クラウド・ポストプロセスでもよい。"),
        ("既定は単一ファイル", "多くのユーザーは単一ファイルを期待する。"),
        ("upAxis だけ変えない", "Z に変えるなら補正の回転（rotateX 90）も入れる。"),
    ],
    quiz=[
        dict(d="Data Exchange", en="Which are key aspects of data transformation?", ja="データ変換の主な要素は？", o=[["Parsing the source files into memory structures", "ソースファイルをメモリ上の構造に解析すること"], ["Export options, restructuring and optimizations", "エクスポートオプション、再構成、最適化"], ["Mapping source vertices onto USD points", "ソースの頂点を USD の points に写すこと"], ["Writing sidecar files next to the output", "出力の隣にサイドカーファイルを書くこと"]], a=1, x=""),
        dict(d="Data Exchange", en="Why can transformation code be reused across multiple exporters?", ja="変換コードを複数のエクスポーターで再利用できるのはなぜ？", o=[["Every DCC shares one runtime data model", "すべての DCC が1つのランタイムを共有するから"], ["USD forbids source-specific extraction code", "USD がソース固有の抽出コードを禁じているから"], ["It cannot be reused across different exporters", "別のエクスポーター間では再利用できない"], ["It works on OpenUSD data, unlike extraction code", "抽出コードと違い OpenUSD のデータ上で動くから"]], a=3, x=""),
        dict(d="Data Exchange", en="For round-trip workflows, what does Learn OpenUSD recommend?", ja="ラウンドトリップのワークフローで原典が勧めるのは？", o=[["Apply as many optimizations as possible", "最適化を最大限"], ["Always flatten", "常にフラット化"], ["Minimize data transformations", "変換を最小限に"], ["Use payloads for everything", "全部ペイロード"]], a=2, x=""),
        dict(d="Data Exchange", en="How should export options be thought of?", ja="エクスポートオプションはどう考えるべき？", o=[["As part of transformation, not extraction", "抽出ではなく変換の一部として"], ["As part of extraction, not transformation", "変換ではなく抽出の一部として"], ["As validation rules run by usdchecker", "usdchecker が実行する検証ルールとして"], ["As composition arcs on the output stage", "出力ステージの合成アークとして"]], a=0, x=""),
        dict(d="Content Aggregation", en="The obj2usd output has several prims under the pseudo-root and no defaultPrim. What transformation fixes this?", ja="obj2usd の出力は擬似ルート直下に複数プリム、defaultPrim なし。直す変換は？", o=[["Add a payload arc to each of the root prims instead of that", "代わりにルートの各プリムへペイロードアークを足す"], ["Rename every root prim to match the file name", "ルートのプリムをすべてファイル名に合わせて改名する"], ["Delete the materials so only one root prim remains", "ルートが1つになるようにマテリアルを消す"], ["Make /World the defaultPrim and reparent root prims under it", "/World を defaultPrim にしてその下へ"]], a=3, x=""),
        dict(d="Data Exchange", en="When the --up-axis Z option is used, what else does set_up_axis author besides upAxis metadata?", ja="--up-axis Z のとき、set_up_axis は upAxis 以外に何を書く？", o=[["A corrective xformOp:rotateX:unitsResolve = 90", "xformOp:rotateX:unitsResolve = 90"], ["A new sublayer holding the rotated geometry", "回転したジオメトリを持つ新しいサブレイヤー"], ["metersPerUnit = 0.01 on the root layer", "ルートレイヤーに metersPerUnit = 0.01"], ["Nothing beyond the upAxis metadata itself", "upAxis メタデータ以外には何も書かない"]], a=0, x=""),
        dict(d="Data Exchange", en="Why is the rotate op suffixed with 'unitsResolve'?", ja="回転 op に 'unitsResolve' を付けるのはなぜ？", o=[["xformOpOrder rejects ops without a suffix", "xformOpOrder は接尾辞なしの op を拒むから"], ["The suffix makes USD convert units for you", "接尾辞で USD が単位を変換してくれるから"], ["By convention, to tell users why the fix exists", "慣習として、補正の理由を利用者に伝えるため"], ["usdchecker always fails on unsuffixed rotations", "usdchecker は接尾辞なしの回転で必ず失敗するから"]], a=2, x=""),
        dict(d="Pipeline Development", en="Must a transformation step run in the same process as extraction?", ja="変換ステップは抽出と同じプロセスで実行する必要がある？", o=[["Yes, it must always run in the same process", "はい、常に同じプロセスで動かす必要がある"], ["No; it can be a separate process or service", "いいえ。別プロセスやサービスでもよい"], ["Only when the output is a USDZ package", "出力が USDZ のときだけ同じ必要がある"], ["Only when usdchecker validation is enabled", "usdchecker の検証を有効にしたときだけ"]], a=1, x=""),
        dict(d="Content Aggregation", en="An export is just one workstream of a larger asset structure. What must the exporter do?", ja="書き出しが大きなアセット構造の1ワークストリームにすぎない。エクスポーターがすべきことは？", o=[["Export the whole scene again on every run", "実行のたびにシーン全体を書き出し直す"], ["Flatten every layer into one single output file", "すべてのレイヤーを1つの出力ファイルにまとめる"], ["Skip validation, since it is only partial", "一部なので検証を省く"], ["Limit its output to its own contributions", "出力を自分の寄与だけに絞る"]], a=3, x=""),
        dict(d="Data Exchange", en="What do most end users typically expect from an export by default?", ja="多くのエンドユーザーが既定で期待する書き出しは？", o=[["A multi-layer asset with payloads", "ペイロード付き多層"], ["A single-file export", "単一ファイル"], ["A USDZ package", "USDZ"], ["A database entry", "DB エントリ"]], a=1, x=""),
    ],
    summary=[
        "変換＝エクスポートオプション・再構成・最適化。サードパーティが拡張できるよう開く",
        "変換コードは USD データ上で動くので再利用できる",
        "往復なら変換は最小限。不要データの刈り取りや疎な上書きにも使える",
        "既定は単一ファイル。組織のアセット構造やワークストリームに合わせて変換",
        "obj2usd：<code>set_default_prim</code>（必須）＋ <code>set_up_axis</code>（オプション、unitsResolve）",
    ],
    new_terms="エクスポートオプション（Export option）／コンテンツの再構成（Content restructuring）",
    next="<p>第7部（データ交換）はここまで。次は第8部 <b>8-1 アセットのモジュール性とインスタンシング</b>です。</p>",
)
