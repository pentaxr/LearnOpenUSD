"""3-6 バリアントセットの基本（Variant Sets Basics）"""

BODY = r"""
<h3>何に困っていたのか</h3>
<p>赤・青・緑の3色がある椅子を考えます。色ごとに椅子のファイルを3つ作ると、形を直すたびに3つとも直すことになります。1つのファイルに3色ぶんの椅子を並べて、使わないものを隠す方法もありますが、データは3倍になり、どれを見せるかの管理も手作業です（補足：一般的な問題）。</p>
<p>バリアントセットは、<b>1つのプリムの中に「選択肢」を用意し、選ばれた1つだけを合成する</b>ことでこれを解決します。共通の部分（形）は1つのまま、違う部分（色）だけを選択肢ごとに書きます。</p>

<h3>全体の流れ：色を選べる椅子</h3>
<ol>
<li>椅子のプリムに、<code>color</code> という名前のバリアントセットを作る</li>
<li>その中に <code>red</code>・<code>blue</code>・<code>green</code> の3つのバリアント（選択肢）を作り、それぞれの中に色の値だけを書く</li>
<li>椅子に「今は <code>color = "blue"</code>」という<b>選択</b>を書く</li>
<li>合成のとき、USD は選ばれた blue の中身だけを椅子に重ねる。red と green はファイルに残るが、ステージには出てこない</li>
<li>椅子を参照した側で <code>color = "red"</code> と選び直せば、その参照だけ赤になる。参照ごとに違う色を選べる</li>
</ol>

<h3>なぜバリアントはリファレンスより強いのか</h3>
<p>バリアントの中身は「このプリムで選んだ結果」です。選んだ結果が、選ぶ前のアセット本体の値に負けると、選択の意味がなくなります。一方で、ショットの人が直接書いた値（L）や、作品全体の一括変更（I）は、選択より優先したいことが多いので、V はそれらより弱くなっています（理由づけは本書の補足。3-2 も参照）。</p>

<h3>バリアントセットの定義</h3>
<p>バリアントセット（Variant Set）は、1つのプリムに<b class="k">別の表現（alternative representations）</b>を持たせ、データを複製せずに切り替えられるしくみです。LIVERPS の <b>V</b> にあたります。よくある用途は次のとおりです。</p>
<ul><li>モデルの形状の違い</li><li>マテリアルやルック（Look）の違い</li><li>LOD（詳細度）</li></ul>
<p>バリアントを選ぶと、そのバリアントに書かれたオピニオンが、バリアントセットを定義したプリムで合成されます。</p>

<h3>しくみ</h3>
<figure class="diagram">
<svg viewBox="0 0 340 170" role="img" aria-label="バリアントセットとバリアントと選択">
 <g font-size="11">
  <rect x="10" y="8" width="320" height="154" rx="10" fill="#f8f9fa" stroke="#adb5bd"/>
  <text x="22" y="28" font-weight="700" fill="#1d2330">プリム /Chair</text>
  <rect x="22" y="38" width="145" height="112" rx="8" fill="#f3f0ff" stroke="#7048e8"/>
  <text x="94" y="56" text-anchor="middle" font-weight="700" fill="#7048e8">variantSet "color"</text>
  <rect x="34" y="66" width="121" height="24" rx="5" fill="#fff" stroke="#e03131" stroke-width="2.5"/><text x="94" y="82" text-anchor="middle" fill="#1d2330">"red" ✓ 選択中</text>
  <rect x="34" y="96" width="121" height="22" rx="5" fill="#fff" stroke="#adb5bd"/><text x="94" y="111" text-anchor="middle" fill="#5b6475">"blue"</text>
  <rect x="34" y="122" width="121" height="22" rx="5" fill="#fff" stroke="#adb5bd"/><text x="94" y="137" text-anchor="middle" fill="#5b6475">"green"</text>
  <rect x="177" y="38" width="143" height="76" rx="8" fill="#e7f5ff" stroke="#1c7ed6"/>
  <text x="248" y="56" text-anchor="middle" font-weight="700" fill="#1c7ed6">variantSet "lod"</text>
  <text x="248" y="76" text-anchor="middle" fill="#1d2330">"high" ✓ / "low"</text>
  <text x="248" y="96" text-anchor="middle" fill="#5b6475" font-size="10">1プリムに複数セット可</text>
  <text x="248" y="134" text-anchor="middle" fill="#1d2330" font-size="10.5">選択（variants = {...}）は</text>
  <text x="248" y="150" text-anchor="middle" fill="#1d2330" font-size="10.5">別のレイヤーでも書ける</text>
 </g>
</svg>
<figcaption>図1　バリアントセット ⊃ バリアント（選択肢）。選択されたものだけが合成される</figcaption>
</figure>
<ul>
<li>1つのプリムは<b>1つ以上</b>の名前つきバリアントセットを持てる</li>
<li>各バリアントセットは<b>バリアント（variant）</b>＝選択肢を含む</li>
<li><b>バリアント選択（variant selection）</b>は、セットを定義したレイヤーにも、そのプリムを<b class="k">参照する別のレイヤー</b>にも書ける。だから参照ごとに違う選択肢を選べる</li>
<li>バリアントの中にデータを書くには、そのバリアントを選んでから<b>バリアント編集コンテキスト（variant edit context）</b>を開く。そこで書いたオピニオンは、そのバリアントが有効なときだけ効く</li>
<li>強さの順序（LIVERPS）の通常のルールはそのまま適用される（詳しくは第5部）</li>
</ul>
"""

CH = dict(
    id="3-6", part=3, title="バリアントセットの基本", title_en="Variant Sets Basics",
    domains=["comp", "agg", "model"],
    sources=[("Variant Sets Basics", "composition-basics/variant-sets.html")],
    learn=[
        "バリアントセット（Variant Set）＝プリムの別表現を切り替えるしくみ（LIVERPS の V）",
        "バリアントセット・バリアント・バリアント選択の関係",
        "バリアント選択は参照する側の別レイヤーにも書ける",
        "バリアント編集コンテキストで、バリアントの中にオピニオンを書く",
        "<code>GetVariantSets</code> / <code>AddVariantSet</code> / <code>AddVariant</code> / <code>SetVariantSelection</code> / <code>GetVariantEditContext</code>",
    ],
    body=BODY,
    examples=[
        dict(title="例1：color バリアントセットを作る", run=True, py='''
from pxr import Usd, UsdGeom, Gf

stage = Usd.Stage.CreateNew("chair.usda")
root = UsdGeom.Xform.Define(stage, "/Chair").GetPrim()
stage.SetDefaultPrim(root)
geom = UsdGeom.Mesh.Define(stage, "/Chair/Geom")

vset = root.GetVariantSets().AddVariantSet("color")  # 作成（または取得）
for name, c in [("red", (1, 0, 0)), ("blue", (0, 0, 1))]:
    vset.AddVariant(name)              # バリアントを追加
    vset.SetVariantSelection(name)     # 選んでから…
    with vset.GetVariantEditContext(): # …中に書く
        geom.CreateDisplayColorAttr().Set([Gf.Vec3f(*c)])

vset.SetVariantSelection("red")        # 既定の選択
stage.Save()
print(vset.GetVariantNames(), vset.GetVariantSelection())
print(stage.GetRootLayer().ExportToString())
''', usda_title="chair.usda", usda='''
#usda 1.0
(
    defaultPrim = "Chair"
)

def Xform "Chair" (
    # バリアント選択（既定は red）
    variants = {
        string color = "red"
    }
    # このプリムが持つバリアントセット
    prepend variantSets = "color"
)
{
    def Mesh "Geom"
    {
    }
    # バリアントの中身
    variantSet "color" = {
        "blue" {
            # 選ばれたときだけ効く上書き
            over "Geom"
            {
                color3f[] primvars:displayColor = [(0, 0, 1)]
            }
        }
        "red" {
            over "Geom"
            {
                color3f[] primvars:displayColor = [(1, 0, 0)]
            }
        }
    }
}
'''),
        dict(title="例2：参照ごとに違うバリアントを選ぶ", run=True, files={"chair.usda": '#usda 1.0\n(\n    defaultPrim = "Chair"\n)\ndef Xform "Chair" (\n    variants = {\n        string color = "red"\n    }\n    prepend variantSets = "color"\n)\n{\n    def Mesh "Geom"\n    {\n    }\n    variantSet "color" = {\n        "blue" {\n            over "Geom"\n            {\n                color3f[] primvars:displayColor = [(0, 0, 1)]\n            }\n        }\n        "red" {\n            over "Geom"\n            {\n                color3f[] primvars:displayColor = [(1, 0, 0)]\n            }\n        }\n    }\n}\n'}, py='''
from pxr import Usd, UsdGeom

stage = Usd.Stage.CreateInMemory()
for i, sel in enumerate(["red", "blue"]):
    p = stage.DefinePrim(f"/Room/Chair_{i}")
    p.GetReferences().AddReference("./chair.usda")
    # 参照する側のレイヤーで選択を書く
    p.GetVariantSets().GetVariantSet("color").SetVariantSelection(sel)

for i in range(2):
    mesh = UsdGeom.Mesh(stage.GetPrimAtPath(f"/Room/Chair_{i}/Geom"))
    print(f"Chair_{i}:", mesh.GetDisplayColorAttr().Get())

# 選択を消すと、参照先（chair.usda）の既定 red に戻る（補足）
vset = stage.GetPrimAtPath("/Room/Chair_1").GetVariantSets().GetVariantSet("color")
vset.ClearVariantSelection()
print("Chair_1 after clear:", vset.GetVariantSelection())
''', usda_title="room.usda（参照側）", usda='''
def "Room"
{
    def "Chair_0" (
        prepend references = @./chair.usda@
        # この参照では red
        variants = {
            string color = "red"
        }
    )
    {
    }

    def "Chair_1" (
        prepend references = @./chair.usda@
        # 同じアセットでも blue を選べる
        variants = {
            string color = "blue"
        }
    )
    {
    }
}
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>prim.GetVariantSets()</code></td><td>UsdVariantSets</td></tr>
<tr><td><code>vsets.AddVariantSet(name)</code></td><td>UsdVariantSet を作成（または取得）</td></tr>
<tr><td><code>vsets.GetVariantSet(name)</code> / <code>GetNames()</code></td><td>取得／セット名一覧（補足）</td></tr>
<tr><td><code>vset.AddVariant(name)</code></td><td>バリアントを追加</td></tr>
<tr><td><code>vset.SetVariantSelection(name)</code></td><td>バリアントを選択</td></tr>
<tr><td><code>with vset.GetVariantEditContext():</code></td><td>選択中のバリアントの中に書く</td></tr>
<tr><td><code>vset.GetVariantNames()</code> / <code>GetVariantSelection()</code></td><td>選択肢一覧／現在の選択（なければ ""）</td></tr>
<tr><td><code>vset.ClearVariantSelection()</code></td><td>編集ターゲットの選択を消す</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="raw", title="🪑 バリアント切り替え", desc="2つのバリアントセット（color と lod）を切り替えて、合成される中身を見ます。",
             html="""<div class="small">variantSet "color"</div><div class="chips" id="vsC"><button type="button" data-v="red">red</button><button type="button" data-v="blue">blue</button><button type="button" data-v="green">green</button></div>
<div class="small">variantSet "lod"</div><div class="chips" id="vsL"><button type="button" data-v="high">high</button><button type="button" data-v="low">low</button></div>
<svg id="vsS" viewBox="0 0 200 110" width="100%" style="max-width:260px;display:block;margin:8px auto" role="img" aria-label="椅子"></svg>
<pre class="code"><code id="vsU"></code></pre>""",
             js="""{let c='red',l='high';const col={red:'#e03131',blue:'#1c7ed6',green:'#2f9e44'};
const d=()=>{document.querySelectorAll('#vsC button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===c));document.querySelectorAll('#vsL button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===l));
const k=col[c];document.getElementById('vsS').innerHTML=l==='high'?`<rect x="60" y="10" width="14" height="50" rx="3" fill="${k}"/><rect x="60" y="56" width="80" height="12" rx="3" fill="${k}"/><rect x="64" y="68" width="6" height="36" fill="${k}"/><rect x="130" y="68" width="6" height="36" fill="${k}"/><rect x="96" y="68" width="5" height="30" fill="${k}" opacity=".6"/>`:`<rect x="60" y="10" width="20" height="94" fill="${k}" opacity=".8"/><rect x="60" y="56" width="80" height="48" fill="${k}" opacity=".8"/>`;
document.getElementById('vsU').textContent='def Xform "Chair" (\\n    variants = {\\n        string color = "'+c+'"\\n        string lod = "'+l+'"\\n    }\\n    prepend variantSets = ["color", "lod"]\\n)';};
document.getElementById('vsC').addEventListener('click',e=>{const b=e.target.closest('button');if(b){c=b.dataset.v;d()}});document.getElementById('vsL').addEventListener('click',e=>{const b=e.target.closest('button');if(b){l=b.dataset.v;d()}});d();}"""),
    ],
    cards=[
        ["Variant Set", "バリアントセット", "プリムの別表現を名前つきで持つしくみ。LIVERPS の V。"],
        ["Variant", "バリアント", "バリアントセットの中の1つの選択肢。"],
        ["Variant selection", "バリアント選択", "どのバリアントを有効にするか。別レイヤーにも書ける。"],
        ["Variant edit context", "バリアント編集コンテキスト", "選んだバリアントの中にオピニオンを書くための with ブロック。"],
        ["LOD", "詳細度（Level of Detail）", "バリアントの代表的な用途の1つ。"],
        ["Look", "ルック", "マテリアルや見た目の違い。バリアントでよく切り替える。"],
    ],
    traps=[
        ("選んでから編集コンテキスト", "GetVariantEditContext は「選択中」のバリアントに書く。SetVariantSelection を先に。"),
        ("選択は別レイヤーでも", "参照する側で選択を書けるので、同じアセットを参照ごとに違う見た目にできる。"),
        ("1プリムに複数セット", "color と lod のように、独立した複数のバリアントセットを持てる。"),
        ("複製しない", "バリアントはデータを複製せずに切り替える（別ファイルをコピーするのではない）。"),
        ("AddVariantSet は作成または取得", "同名がすでにあればそれを返す。"),
    ],
    quiz=[
        dict(d="Composition", en="What must you do before authoring opinions inside a specific variant with GetVariantEditContext()?", ja="GetVariantEditContext() でバリアントの中に書く前にすべきことは？", o=[["Select that variant with SetVariantSelection()", "SetVariantSelection() で選ぶ"], ["Mute the layer that holds the variant set", "バリアントセットを持つレイヤーをミュートする"], ["Flatten the stage so variants become editable", "バリアントを編集できるようフラット化する"], ["Change the prim's specifier to class", "プリムの指定子を class に変える"]], a=0, x="編集コンテキストは選択中のバリアントに書き込む。"),
        dict(d="Composition", en="Two prims reference the same chair asset. How can each show a different color variant?", ja="同じ椅子アセットを参照する2つのプリムで、別々の色バリアントを見せるには？", o=[["Duplicate the asset file once per color", "色ごとにアセットファイルを複製する"], ["Open the asset on two separate stages", "アセットを2つの別ステージで開く"], ["Author a different selection on each prim", "各プリムに別の選択を書く"], ["It is impossible, as selections are global", "不可能（選択はシーン全体で共通）"]], a=2, x="Variant selections can be authored in different layers, letting each reference pick a different option."),
        dict(d="Data Modeling", en="Which is NOT a typical use of variant sets according to Learn OpenUSD?", ja="原典で典型的な用途として挙げられていないものは？", o=[["Swapping between alternative model shapes", "モデル形状の切り替え"], ["Switching materials or looks of an asset", "マテリアルやルックの切り替え"], ["Switching between levels of detail (LODs)", "詳細度（LOD）の切り替え"], ["Storing time samples for animation curves", "アニメ曲線のタイムサンプルの保存"]], a=3, x="形状・ルック・LOD が代表例。"),
        dict(d="Composition", en="How many variant sets can a single prim have?", ja="1つのプリムが持てるバリアントセットの数は？", o=[["Exactly one", "1つだけ"], ["One or more", "1つ以上"], ["At most two", "最大2つ"], ["None; only layers have variant sets", "なし（レイヤーだけ）"]], a=1, x="A prim can have one or more named variant sets."),
        dict(d="Pipeline Development", en="What does vset.GetVariantSelection() return when no selection is authored?", ja="選択がないとき GetVariantSelection() は何を返す？", o=[["An empty string", "空文字列"], ["None", ""], ["The first variant name", "最初のバリアント名"], ["It raises an error", "エラー"]], a=0, x="currently selected name or \"\"."),
        dict(d="Composition", en="Which letter of LIVERPS corresponds to variant sets?", ja="LIVERPS のどの文字がバリアントセット？", o=[["L", ""], ["V", ""], ["R", ""], ["S", ""]], a=1, x="Local, Inherits, VariantSets, rElocates, References, Payloads, Specializes。"),
        dict(d="Content Aggregation", en="In usda, how is the active variant selection written on a prim?", ja="usda でバリアント選択はどう書かれる？", o=[["variantSets = \"red\"", ""], ["select color = \"red\" in variants", ""], ["variants = { string color = \"red\" }", ""], ["string color.variant = \"red\"", ""]], a=2, x="variants メタデータに文字列で書く。prepend variantSets はセット名の一覧。"),
        dict(d="Debugging and Troubleshooting", en="A referencing layer's selection 'blue' is cleared with ClearVariantSelection(). The asset file selects 'red'. What is now active?", ja="参照側の blue を ClearVariantSelection() で消した。アセット側は red を選択。今の選択は？", o=[["None; the variant set has no selection", "なし（選択がない）"], ["blue, because clearing is ignored", "blue（クリアは無視される）"], ["The first variant in alphabetical order", "アルファベット順で最初のバリアント"], ["red, from the weaker asset layer", "red（弱いアセット側の選択）"]], a=3, x="ClearVariantSelection は編集ターゲットの選択だけを消すので、弱い側のオピニオンが見える（補足・実行確認済み）。"),
        dict(d="Pipeline Development", en="What does AddVariantSet('color') do if a 'color' variant set already exists?", ja="color がすでにあるとき AddVariantSet('color') は？", o=[["Returns the existing variant set", "既存のバリアントセットを返す"], ["Raises an error about a duplicate name", "名前の重複でエラーになる"], ["Creates a new set named 'color_1'", "color_1 という新しいセットを作る"], ["Deletes the old set and makes a new one", "古いセットを消して作り直す"]], a=0, x="原典コメント：create or get。"),
    ],
    summary=[
        "バリアントセット＝プリムの別表現を複製なしで切り替える（LIVERPS の V）",
        "1プリムに複数セット可。セット ⊃ バリアント（選択肢）",
        "選択は参照する側の別レイヤーにも書け、参照ごとに選べる",
        "SetVariantSelection → GetVariantEditContext の順で中身を書く",
        "通常の強さの順序が適用される（詳しくは第5部）",
    ],
    new_terms="バリアント編集コンテキスト（Variant edit context）／ルック（Look）",
    next="<p>第3部の最終章。次は第4部 <b>4-1 プリムバー（Primvars）</b>から、基本を超えた機能に進みます。</p>",
)
