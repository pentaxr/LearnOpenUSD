"""6-5 リファレンス／ペイロードパターンとロフティング"""

BODY = r"""
<h3>何に困っていたのか</h3>
<p>ペイロードを使えば重いアセットを後から読めます（5-4）。でも、使う人が毎回「このアセットはリファレンスで入れるか、ペイロードで入れるか」を判断するのは負担ですし、判断を間違えると重いシーンになります。また、ペイロードを読まない間は名前やバウンディングボックスも分からず、探しにくくなります。</p>
<p>そこで、<b>アセットの側で「軽い入口はリファレンス、重い中身はペイロード」と決めておく</b>のがこのパターンです。使う人は常にリファレンスで入れるだけでよく、中身の読み込みは自動でペイロードの扱いになります。</p>

<h3>リファレンス／ペイロードパターン（Reference/Payload pattern）</h3>
<p>複雑なアセットに「ペイロードが必要かどうか」を利用者に判断させる代わりに、多くのアセットは<b class="k">リファレンス／ペイロードパターン</b>を採ります。インターフェースファイルは<b>参照される</b>ように設計し、<b>ペイロードの構造はアセットの内部</b>に置く、というものです。</p>

<figure class="diagram">
<svg viewBox="0 0 340 170" role="img" aria-label="リファレンス／ペイロードパターン">
 <g font-size="10.5">
  <rect x="6" y="6" width="120" height="34" rx="8" fill="#f8f9fa" stroke="#adb5bd"/><text x="66" y="27" text-anchor="middle" fill="#1d2330">scene.usd</text>
  <path d="M126 23 L168 23" stroke="#1c7ed6" stroke-width="2" marker-end="url(#a65)"/><text x="147" y="16" text-anchor="middle" fill="#1c7ed6" font-size="9.5">reference</text>
  <rect x="170" y="6" width="164" height="86" rx="8" fill="#e7f5ff" stroke="#1c7ed6" stroke-width="2"/>
  <text x="252" y="22" text-anchor="middle" font-weight="700" fill="#1d2330">lrg_bldgF.usd（インターフェース）</text>
  <text x="180" y="40" fill="#1d2330">・defaultPrim World</text>
  <text x="180" y="56" fill="#e8590c">・primvars:accentColor（ロフト）</text>
  <text x="180" y="72" fill="#e8590c">・variantSet exteriorType（ロフト）</text>
  <text x="180" y="86" fill="#5b6475" font-size="9.5">軽い：ロードしなくても見える</text>
  <path d="M252 92 L252 120" stroke="#e8590c" stroke-width="2" marker-end="url(#a65)"/><text x="262" y="110" fill="#e8590c" font-size="9.5">payload</text>
  <rect x="170" y="122" width="164" height="42" rx="8" fill="#fff4e6" stroke="#e8590c"/>
  <text x="252" y="140" text-anchor="middle" fill="#1d2330">contents.usd（重い中身）</text>
  <text x="252" y="156" text-anchor="middle" fill="#5b6475" font-size="9.5">geometry / shading サブレイヤー</text>
  <defs><marker id="a65" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#495057"/></marker></defs>
 </g>
</svg>
<figcaption>図1　利用者は参照するだけ。ペイロードは内部にあり、重要な軽いフィールドはその上へ「ロフト」する</figcaption>
</figure>

<h3>ロフティング（Lofting）</h3>
<ul>
<li>バリアントセットや継承されるプロパティのような<b>重要で安価なフィールド</b>を、contents レイヤーからインターフェースレイヤーへ移して<b>ペイロードの上に持ち上げる</b>ことをロフティングと呼ぶ</li>
<li>文脈によっては<b>ペイロードをロードせずに済む</b>ので、全体の性能が上がる</li>
<li>汎用のロフティング用ユーティリティはない。サイト／プロジェクト固有の、アセット生成・公開時の<b>ポストスクリプト</b>で行うのが一般的</li>
<li><code>UsdModelAPI</code> や <code>UsdGeomModelAPI</code> のフィールド（<code>extentsHint</code> など）は良い候補。<code>UsdGeomModelAPI</code> はペイロードの中身をロード前にプレビューするためのフィールド群を持つ</li>
<li>新しいリリースでは、アセットのサムネイルを記述する <code>UsdMediaAssetPreviewsAPI</code> スキーマもある</li>
<li>ロフトとは、ペイロードの上に<b>新しい要素を書く</b>こと：下位のバリアントセットを制御する上位のバリアントセットや、ペイロードがコネクトする属性を定義するなど。常に「新しいフィールドを足して、ペイロードの上から機能にアクセスできるようにする」</li>
</ul>

<h3>原典のパターン例（読み解き）</h3>
<ul>
<li><code>class "prop_MyAsset" {}</code>：ロフトされたクラスは<b>オピニオンを持たない</b>。アークのターゲットを用意するだけ</li>
<li>ロフトされたバリアントも<b>オピニオンを持たず</b>、中身のペイロードが指定するセットと選択を<b>広告する</b>だけ</li>
<li>参照→ペイロードのパターンは、ペイロードのオピニオンの<b>強さの順序を組み直す</b>のにも使える</li>
<li>例では簡潔さのためインラインのペイロードだが、<b>ミラーリング型リゾルバー</b>を使うなら、ペイロードの中身は<b>別レイヤー</b>に分けておくことが重要</li>
</ul>

<h3>演習の流れ（exercise_06〜08）</h3>
<ol>
<li><b>パターンを作る</b>：lrg_bldgF.usd を <code>Export</code> で contents.usd として「名前を付けて保存」。インターフェースを作り直し（ワークストリームのサブレイヤーは中身へ）、defaultPrim にペイロードを足す。メモリ上のステージでは相対パスが解決できず警告が出るが、保存して開き直せば正しく合成される。usdview で building を Unload/Load して確認</li>
<li><b>primvar をロフト</b>：accentColor がペイロードの陰に隠れて、Unload 中は見つけにくい。<code>Sdf.CopySpec</code> でデフォルトプリムのプロパティを contents からインターフェースへコピーし、元を <code>RemoveProperty</code></li>
<li><b>バリアントセットをロフト</b>：Looks の <code>exteriorType</code>（stucco / brick）と同じセットをエントリーポイントに作り、各バリアントは<b>入れ子のセットの同名バリアントを選ぶだけ</b>のオピニオンを持つ</li>
</ol>
<div class="box note"><span class="lbl">Sdf API について</span>Sdf は Usd より低レベルで、<b>合成を考えずに個々のレイヤーを操作</b>します。ロフトのように「どのレイヤーに何を書くか」を正確に制御したいときに向いています。</div>
"""

CONTENTS = '''
from pxr import Usd, UsdGeom, Sdf

# contents.usda（ペイロードの中身）を用意
c = Usd.Stage.CreateNew("contents.usda")
w = UsdGeom.Xform.Define(c, "/World").GetPrim()
c.SetDefaultPrim(w)
UsdGeom.Mesh.Define(c, "/World/Geometry/large_buildingF")
UsdGeom.PrimvarsAPI(w).CreatePrimvar("accentColor", Sdf.ValueTypeNames.Float3,
                                     UsdGeom.Tokens.constant).Set((1, 0, 0))
looks = UsdGeom.Scope.Define(c, "/World/Looks").GetPrim()
vs = looks.GetVariantSets().AddVariantSet("exteriorType")
for v, col in (("stucco", (0.9, 0.9, 0.8)), ("brick", (0.6, 0.2, 0.1))):
    vs.AddVariant(v)
    vs.SetVariantSelection(v)
    with vs.GetVariantEditContext():
        looks.CreateAttribute("exteriorColor", Sdf.ValueTypeNames.Color3f).Set(col)
vs.SetVariantSelection("stucco")
c.Save()

# 新しいインターフェースレイヤー：defaultPrim にペイロードだけ
stage = Usd.Stage.CreateNew("lrg_bldgF.usda")
world_prim = UsdGeom.Xform.Define(stage, "/World").GetPrim()
stage.SetDefaultPrim(world_prim)
UsdGeom.SetStageMetersPerUnit(stage, UsdGeom.LinearUnits.centimeters)
UsdGeom.SetStageUpAxis(stage, UsdGeom.Tokens.y)
world_prim.GetPayloads().AddPayload("./contents.usda")
stage.Save()
'''

CH = dict(
    id="6-5", part=6, title="リファレンス／ペイロードパターンとロフティング", title_en="Reference/Payload Pattern and Lofting",
    domains=["pipe", "agg", "comp"],
    sources=[("Reference/Payload Pattern", "asset-structure/reference-payload-pattern/index.html"), ("What Is Reference/Payload Pattern?", "asset-structure/reference-payload-pattern/what-is-ref-payload-pattern.html"), ("Exercise: Reference/Payload Pattern", "asset-structure/reference-payload-pattern/exercise-ref-payload-pattern.html"), ("Exercise: Lofting Primvars", "asset-structure/reference-payload-pattern/lofting-primvars.html"), ("Exercise: Lofting Variant Sets", "asset-structure/reference-payload-pattern/lofting-variant-sets.html")],
    learn=[
        "リファレンス／ペイロードパターン：インターフェースは参照、ペイロードは内部",
        "ロフティング：重要で安価なフィールドをペイロードの上へ",
        "ロフトの候補（UsdGeomModelAPI の extentsHint など）とポストスクリプト",
        "演習：ペイロード化、primvar のロフト（Sdf.CopySpec）、バリアントセットのロフト",
    ],
    body=BODY,
    examples=[
        dict(title="演習 1：インターフェースとペイロードに分ける", run=True, py=CONTENTS + '''
print(stage.GetRootLayer().ExportToString())

# 下流は参照するだけ。ロード／アンロードはアセット内部のペイロードで
scene = Usd.Stage.CreateInMemory()
b = scene.DefinePrim("/World/building")
b.GetReferences().AddReference("./lrg_bldgF.usda")
print("loaded:  ", [p.GetName() for p in b.GetChildren()])
b.Unload()
print("unloaded:", [p.GetName() for p in b.GetChildren()])
''', usda_title="lrg_bldgF.usda（インターフェース）", usda='''
#usda 1.0
(
    # 参照されるためのエントリーポイント
    defaultPrim = "World"
    metersPerUnit = 0.01
    upAxis = "Y"
)

def Xform "World" (
    # 重い中身はアセット内部のペイロード
    prepend payload = @./contents.usda@
)
{
}
'''),
        dict(title="演習 2・3：primvar とバリアントセットをロフトする", run=True, py=CONTENTS + '''
# --- primvar のロフト（Sdf API：合成を考えずにレイヤーを直接操作）
contents_layer = Sdf.Layer.FindOrOpen("contents.usda")
asset_layer = stage.GetRootLayer()
prim_spec = contents_layer.GetPrimAtPath("/World")
for prop_spec in list(prim_spec.properties):
    Sdf.CopySpec(contents_layer, prop_spec.path, asset_layer, prop_spec.path)
    prim_spec.RemoveProperty(prop_spec)
contents_layer.Save()

# --- バリアントセットのロフト
default_prim = stage.GetDefaultPrim()
vset = stage.GetPrimAtPath("/World/Looks").GetVariantSet("exteriorType")
vset_name, variants, default = "exteriorType", vset.GetVariantNames(), vset.GetVariantSelection()
lofted_vset = default_prim.GetVariantSets().AddVariantSet(vset_name)
for variant in variants:
    lofted_vset.AddVariant(variant)
    lofted_vset.SetVariantSelection(variant)
    # The lofted variant set just selects the same variant from the nested variant set.
    with lofted_vset.GetVariantEditContext():
        vset.SetVariantSelection(variant)
lofted_vset.SetVariantSelection(default)
stage.Save()

# 上から選ぶと、入れ子のセットも切り替わる
lofted_vset.SetVariantSelection("brick")
looks = stage.GetPrimAtPath("/World/Looks")
print("Looks:", looks.GetVariantSet("exteriorType").GetVariantSelection(), looks.GetAttribute("exteriorColor").Get())

# ペイロードを読まなくても、パラメーターは見つかる
cold = Usd.Stage.Open("lrg_bldgF.usda", Usd.Stage.LoadNone)
w = cold.GetPrimAtPath("/World")
print("unloaded children:", [p.GetName() for p in w.GetChildren()])
print("lofted primvar:", w.GetAttribute("primvars:accentColor").Get())
print("lofted variantSets:", w.GetVariantSets().GetNames())
''', usda_title="ロフト後の lrg_bldgF.usda（抜粋）", usda='''
def Xform "World" (
    prepend payload = @./contents.usda@
    # ロフトされたバリアントセット
    variants = {
        string exteriorType = "stucco"
    }
    prepend variantSets = "exteriorType"
)
{
    # ロフトされた primvar（アンロード中も見える）
    float3 primvars:accentColor = (1, 0, 0)
    variantSet "exteriorType" = {
        "brick" {
            # 入れ子のセットの同名バリアントを選ぶだけ
            over "Looks" (
                variants = {
                    string exteriorType = "brick"
                }
            )
            {
            }
        }
    }
}
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>layer.Export(path, args={"format": "usda"})</code></td><td>「名前を付けて保存」</td></tr>
<tr><td><code>prim.GetPayloads().AddPayload(path)</code></td><td>ペイロードを追加</td></tr>
<tr><td><code>Sdf.CopySpec(srcLayer, srcPath, dstLayer, dstPath)</code></td><td>スペックをレイヤー間でコピー</td></tr>
<tr><td><code>primSpec.RemoveProperty(propSpec)</code></td><td>元のプロパティを削除</td></tr>
<tr><td><code>vset.GetVariantEditContext()</code></td><td>バリアント内に書く（ロフト先で入れ子のセットを選ぶ）</td></tr>
<tr><td><code>Usd.Stage.Open(path, Usd.Stage.LoadNone)</code></td><td>ペイロードを読まずに開く</td></tr>
<tr><td><code>UsdGeom.ModelAPI</code> / <code>extentsHint</code></td><td>ロフトの良い候補（プレビュー用）</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="raw", title="📦 アンロード中に見えるもの", desc="ロフトの有無とロード状態を切り替えて、下流から何が見えるかを確認します。",
             html="""<div class="small">ロード状態</div><div class="chips" id="lfL"><button type="button" data-v="1">Load</button><button type="button" data-v="0">Unload</button></div><div class="small">ロフト</div><div class="chips" id="lfF"><button type="button" data-v="0">なし</button><button type="button" data-v="1">primvar と variantSet をロフト</button></div><pre class="code" id="lfT" style="margin-top:8px"></pre><div class="log" id="lfO"></div>""",
             js="""{let L=0,F=1;const T=document.getElementById('lfT'),O=document.getElementById('lfO');
const d=()=>{document.querySelectorAll('#lfL button').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.v===L));document.querySelectorAll('#lfF button').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.v===F));
let t='World  (payload)\\n';if(F)t+='  primvars:accentColor = (1,0,0)\\n  variantSet exteriorType = stucco\\n';if(L)t+='  ├ Geometry\\n  └ Looks  {exteriorType}\\n'+(F?'':'  primvars:accentColor（中身から）\\n');T.textContent=t;
O.innerHTML=L?(F?'ロード中：中身もロフトしたパラメーターも見える。':'ロード中は中身の primvar / variantSet も見える。'):(F?'<b>アンロード中でも</b>パラメーターを見つけて設定できる。ペイロードを読まずに済む文脈が増える。':'アンロード中は子もパラメーターも<b>見えない</b>。利用者はペイロードを読まないと発見できない。')};
document.getElementById('lfL').addEventListener('click',e=>{const b=e.target.closest('button');if(b){L=+b.dataset.v;d()}});document.getElementById('lfF').addEventListener('click',e=>{const b=e.target.closest('button');if(b){F=+b.dataset.v;d()}});d();}"""),
    ],
    cards=[
        ["Reference/Payload pattern", "リファレンス／ペイロードパターン", "インターフェースは参照され、ペイロードはアセット内部。"],
        ["Lofting", "ロフティング", "重要で安価なフィールドをペイロードの上（インターフェース）へ持ち上げる。"],
        ["Interface layer", "インターフェースレイヤー", "参照される軽いルートレイヤー。"],
        ["Contents layer", "コンテンツレイヤー", "ペイロードされる重い中身。"],
        ["UsdGeomModelAPI", "GeomModelAPI", "extentsHint などロード前のプレビュー用フィールド。"],
        ["UsdMediaAssetPreviewsAPI", "AssetPreviewsAPI", "アセットのサムネイルを記述する新しいスキーマ。"],
        ["Sdf.CopySpec", "CopySpec", "レイヤー間でスペックをコピーする低レベル API。"],
    ],
    traps=[
        ("利用者は参照するだけ", "ペイロードが必要かを利用者に判断させないのがこのパターンの目的。"),
        ("ロフトは汎用ツールなし", "サイト／プロジェクト固有のポストスクリプトで行う。"),
        ("ロフトしたものはオピニオンを持たない場合も", "ロフトされたクラスやバリアントは、ターゲットや選択を広告するだけのことがある。"),
        ("メモリ上のステージの警告", "相対パスのペイロードはメモリ上では解決できず警告。保存して開き直せば OK。"),
        ("ミラーリング型リゾルバー", "ペイロードの中身は別レイヤーに分けておく。"),
    ],
    quiz=[
        dict(d="Pipeline Development", en="What is the reference/payload pattern?", ja="リファレンス／ペイロードパターンとは？", o=[["The interface is referenced; it payloads inside", "インターフェースを参照し、その内側でペイロード"], ["Each prim references and payloads the same file", "各プリムが同じファイルを参照とペイロードの両方で持つ"], ["Payloads are chained so that each loads the next", "ペイロードを連鎖させ、順に次を読み込む"], ["References become payloads when the stage loads", "ステージ読み込み時に参照がペイロードに変わる"]], a=0, x=""),
        dict(d="Pipeline Development", en="What does lofting mean in asset structure?", ja="アセット構造でのロフティングとは？", o=[["Loading payloads asynchronously in the background", "ペイロードを裏で非同期に読み込む"], ["Raising cheap, important fields above the payload", "安価で重要な値をペイロードの上へ"], ["Flattening the asset's layers into one file", "アセットのレイヤーを1ファイルにまとめる"], ["Moving every asset prim up to the root", "アセットのプリムをすべてルートへ移す"]], a=1, x=""),
        dict(d="Pipeline Development", en="How is lofting typically achieved?", ja="ロフティングは通常どう行う？", o=[["A built-in UsdUtils.LoftPayload() function call", "組み込みの UsdUtils.LoftPayload() 関数を呼ぶ"], ["Automatically, by the composition engine", "合成エンジンが自動で行う"], ["Manually, by editing values in usdview", "usdview で値を手作業で編集する"], ["Site-specific scripts run at publish time", "公開時に実行するサイト固有のスクリプト"]], a=3, x="no general utility."),
        dict(d="Visualization", en="Which fields are good candidates for lofting to preview payloaded content before loading?", ja="ロード前のプレビューのためにロフトする良い候補は？", o=[["Mesh points and face vertex indices", "メッシュの points と面頂点インデックス"], ["Shader source code and texture files", "シェーダーのソースとテクスチャファイル"], ["UsdGeomModelAPI fields such as extentsHint", "extentsHint など ModelAPI の値"], ["All time samples of animated attributes", "アニメーション属性の全タイムサンプル"]], a=2, x=""),
        dict(d="Pipeline Development", en="Which low-level API copies the primvar property spec from contents.usd to the interface layer?", ja="contents.usd から primvar のスペックをインターフェースへコピーする低レベル API は？", o=[["Usd.Prim.CopyProperty", ""], ["Sdf.CopySpec", ""], ["UsdUtils.StitchLayers", ""], ["Usd.EditTarget", ""]], a=1, x="その後 RemoveProperty。"),
        dict(d="Composition", en="When lofting a variant set, what opinion does each lofted variant author?", ja="バリアントセットをロフトするとき、ロフトされた各バリアントが持つオピニオンは？", o=[["Only a selection in the nested variant set", "入れ子のバリアントセットでの選択だけ"], ["A full copy of that variant's geometry", "そのバリアントのジオメトリ全体のコピー"], ["A new payload that points at the variant file", "バリアントファイルを指す新しいペイロード"], ["Nothing; lofted variants are left empty", "何も書かない（空のまま）"]], a=0, x=""),
        dict(d="Debugging and Troubleshooting", en="Creating the interface on an in-memory stage with a relative payload path logs 'Could not open asset @contents.usd@'. What is true?", ja="メモリ上のステージで相対パスのペイロードを足すと「開けない」警告。正しいのは？", o=[["The payload file on disk is corrupt", "ディスク上のペイロードファイルが壊れている"], ["Payloads can never use relative paths", "ペイロードは相対パスを使えない"], ["The payload must be given an absolute path", "ペイロードは絶対パスで指定する必要がある"], ["Expected; it resolves once saved and reopened", "想定どおり。保存して開き直せば解決する"]], a=3, x=""),
        dict(d="Pipeline Development", en="Why loft parameters such as primvars:accentColor above the payload?", ja="primvars:accentColor をペイロードの上へロフトする理由は？", o=[["So they become stronger than local opinions", "ローカルなオピニオンより強くするため"], ["So that the asset can be instanced", "アセットをインスタンス化できるようにするため"], ["So users can find and set them while unloaded", "アンロード中でも見つけて設定できるように"], ["So they stay hidden from downstream users", "下流の利用者から隠すため"]], a=2, x=""),
        dict(d="Content Aggregation", en="What can the reference-to-payload pattern also be used for, according to Learn OpenUSD?", ja="原典によると参照→ペイロードのパターンは何にも使える？", o=[["Recasting a payload's opinion strength ordering", "ペイロードのオピニオンの強さの順序を組み直す"], ["Converting the payload to another file format", "ペイロードを別のファイル形式に変換する"], ["Validating the asset against its schemas", "アセットをスキーマに照らして検証する"], ["Muting the payload layer during review", "レビュー中にペイロードのレイヤーをミュートする"]], a=0, x=""),
    ],
    summary=[
        "インターフェースは参照、ペイロードはアセット内部（利用者は判断不要）",
        "ロフティング：重要で安価なフィールドをペイロードの上へ。アンロード中も発見できる",
        "汎用ツールはなく、生成・公開時のポストスクリプトで",
        "候補：UsdGeomModelAPI（extentsHint）、AssetPreviewsAPI、primvar、バリアントセット",
        "演習：Export で contents 化、<code>Sdf.CopySpec</code>、入れ子のバリアントを選ぶだけのロフト",
    ],
    new_terms="ロフティング（Lofting）／インターフェースレイヤー（Interface layer）／コンテンツレイヤー（Contents layer）",
    next="<p>第6部の5章目。次は第6部の最後 <b>6-6 モデル階層（Model Hierarchy）</b>です。</p>",
)
