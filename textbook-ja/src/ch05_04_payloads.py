"""5-4 ペイロード（Payloads）＋演習"""

BODY = r"""
<h3>何に困っていたのか</h3>
<p>建物が1万棟ある街のシーンを、全部リファレンスで組み立てたとします。リファレンスはステージを開くと必ず読み込まれるので、1棟だけ直したいときでも、毎回1万棟ぶんのメッシュとマテリアルを読むことになり、開くだけで何分もかかります（補足：大規模シーンの一般的な問題）。</p>
<p>ペイロードは「つなぎ込みはするが、<b>中身を読むかどうかは後で決める</b>」リファレンスです。まず中身なしで開き、作業する建物だけを読み込めます。</p>
<h3>全体の流れ</h3>
<ol>
<li>街のファイルで、各建物のプリムに <code>payload = @building.usd@</code> と書く（書き方はリファレンスと同じで、キーワードだけが違う）</li>
<li><code>Usd.Stage.Open(..., Usd.Stage.LoadNone)</code> で開くと、建物のプリム自体はあるが、その下の中身はまだ合成されない</li>
<li><code>stage.Load("/City/Building_0042")</code> と呼ぶと、その建物のファイルが読まれ、中身が現れる。<code>Unload</code> で戻せる</li>
</ol>
<p>リファレンスより弱い（LIVERPS で R の次）のは、どちらも「別ファイルを持ち込む」道で、ペイロードは読み込まないこともあるデータだからです（3-2 の補足）。</p>

<h3>ペイロードとは</h3>
<p>ペイロード（Payload）は<b>リファレンスに似ていますが、必要に応じてロード／アンロード（Load and Unload）できる</b>アークです。LIVERPS の <b>P</b> にあたります。</p>
<p>たとえば都市のシーンで1つの街区だけを調べたいとき：</p>
<ol>
<li>まず、<b>すべてのペイロードをアンロード</b>した状態でステージを開く → ほとんどのアセットの読み込みを後回しにするので速く開ける</li>
<li>階層をたどって興味のある街区やアセットを見つけ、<b>そのペイロードだけをロード</b>する</li>
<li>ロードすると、そのレイヤー（とペイロードの先で合成されているレイヤー）のデータがシーンに合成される</li>
</ol>
<p>こうすると、ステージの一部だけを読み込み・描画するので、<b>読み込み時間とメモリ</b>を節約できます。</p>
<ul>
<li>ペイロードも、リファレンスと同じく同じプリムに<b>リスト編集</b>で複数付けられる</li>
<li><b class="k">ペイロードは LIVERPS でリファレンスより弱い</b>。まれに、望む合成順序を得るためにリファレンスの代わりにペイロードを選ぶこともある</li>
</ul>

<figure class="diagram">
<svg viewBox="0 0 340 140" role="img" aria-label="ペイロードのロードとアンロード">
 <g font-size="11">
  <text x="85" y="16" text-anchor="middle" font-weight="700" fill="#1d2330">全部アンロードで開く</text>
  <g fill="#f1f3f5" stroke="#adb5bd" stroke-dasharray="4 3"><rect x="15" y="26" width="40" height="40" rx="5"/><rect x="65" y="26" width="40" height="40" rx="5"/><rect x="115" y="26" width="40" height="40" rx="5"/></g>
  <text x="85" y="84" text-anchor="middle" fill="#5b6475">中身は合成されない</text>
  <path d="M165 46 H185" stroke="#5b6475" stroke-width="2"/>
  <text x="255" y="16" text-anchor="middle" font-weight="700" fill="#1d2330">必要な所だけロード</text>
  <rect x="195" y="26" width="40" height="40" rx="5" fill="#ebfbee" stroke="#76b900" stroke-width="2"/>
  <rect x="245" y="26" width="40" height="40" rx="5" fill="#f1f3f5" stroke="#adb5bd" stroke-dasharray="4 3"/>
  <rect x="295" y="26" width="40" height="40" rx="5" fill="#f1f3f5" stroke="#adb5bd" stroke-dasharray="4 3"/>
  <text x="215" y="50" text-anchor="middle" fill="#4e7a00">▲</text>
  <text x="255" y="84" text-anchor="middle" fill="#4e7a00">prim.Load()</text>
  <text x="170" y="112" text-anchor="middle" fill="#1d2330">リファレンスは常に合成され、アンロードできない</text>
  <text x="170" y="130" text-anchor="middle" fill="#e8590c">ペイロードは LIVERPS でリファレンスより弱い（P &lt; R）</text>
 </g>
</svg>
<figcaption>図1　遅延読み込みで、開く時間とメモリを節約</figcaption>
</figure>

<h3>演習のポイント</h3>
<ul>
<li>payloads_simple.usd は references_simple.usd とほぼ同じで、<b>キーワードが <code>payload</code></b> になっているだけ</li>
<li>usdview でプリムを右クリック → <b>Unload</b>：赤いキューブが消え、ペイロードの<b>子孫もツリーから消える</b>（ペイロードの先のシーン記述をまとめて合成／解除するため）</li>
<li>Root を右クリック → Unload で、ステージの<b>すべて</b>のペイロードをアンロード。Load で戻す</li>
<li>usdview の <b>Window &gt; Interpreter</b> で Python を使い、<code>usdviewApi.stage</code> から <code>GetPseudoRoot().Unload()</code> や <code>GetPrimAtPath(...).Load()</code> もできる</li>
<li>大きなシーンは、ペイロードをすべてアンロードした状態で開けば読み込み時間を大きく減らせる</li>
<li>補足（実行確認済み）：アンロード中のペイロードを持つプリム自身は存在する（GetPrimAtPath で取れる）が、<b>ロードされていない</b>ので既定の <code>Traverse()</code>（loaded が条件）には出てこない</li>
</ul>
"""

BLDG = {"sm_bldgF.usd": '#usda 1.0\n(\n    defaultPrim = "sm_bldgF"\n)\ndef Xform "sm_bldgF"\n{\n    def Cube "Body"\n    {\n        double size = 100\n    }\n    def Cube "Roof"\n    {\n        double size = 20\n    }\n}\n'}

CH = dict(
    id="5-4", part=5, title="ペイロード", title_en="Payloads",
    domains=["comp", "agg", "pipe"],
    sources=[("What Are Payloads?", "creating-composition-arcs/references-payloads/what-are-payloads.html"), ("Exercise: Working With Payloads", "creating-composition-arcs/references-payloads/working-with-payloads.html")],
    learn=[
        "ペイロード（Payload）＝ロード／アンロードできるリファレンス",
        "全部アンロードで開き、必要な所だけロードする使い方",
        "ペイロードはリファレンスより弱い（P &lt; R）",
        "<code>GetPayloads().AddPayload</code> / <code>prim.Load()</code> / <code>Unload()</code> / <code>Usd.Stage.LoadNone</code>",
    ],
    body=BODY,
    examples=[
        dict(title="演習：ビルをペイロードで並べる", run=True, files=BLDG, py='''
from pxr import Usd, UsdGeom, Gf

stage = Usd.Stage.CreateNew("city.usda")
UsdGeom.Xform.Define(stage, "/World")
for i, x in enumerate([0, 180, 340], start=1):
    xform = UsdGeom.Xform.Define(stage, f"/World/sm_bldgF_0{i}")
    xform.GetPrim().GetPayloads().AddPayload("./sm_bldgF.usd")
    if x:
        UsdGeom.XformCommonAPI(xform).SetTranslate(Gf.Vec3d(x, 0, 0))
stage.Save()
print(len([p for p in stage.Traverse()]), "prims when loaded")
''', usda_title="city.usda（抜粋）", usda='''
def Xform "World"
{
    def Xform "sm_bldgF_01" (
        # references の代わりに payload
        prepend payload = @./sm_bldgF.usd@
    )
    {
    }
    def Xform "sm_bldgF_02" (
        prepend payload = @./sm_bldgF.usd@
    )
    {
        # 参照元の上書きはロード状態に関係なく残る
        double3 xformOp:translate = (180, 0, 0)
        uniform token[] xformOpOrder = ["xformOp:translate"]
    }
}
'''),
        dict(title="アンロードで開き、1つだけロードする", run=True, files=BLDG, py='''
from pxr import Usd, UsdGeom, Gf

st = Usd.Stage.CreateNew("city.usda")
for i in (1, 2, 3):
    UsdGeom.Xform.Define(st, f"/World/sm_bldgF_0{i}").GetPrim().GetPayloads().AddPayload("./sm_bldgF.usd")
st.Save()

# ペイロードをすべてアンロードした状態で開く
stage = Usd.Stage.Open("city.usda", Usd.Stage.LoadNone)
print("LoadNone:", [str(p.GetPath()) for p in stage.Traverse()])

bldg = stage.GetPrimAtPath("/World/sm_bldgF_01")
bldg.Load()                                     # 1つだけロード
print("after Load:", [str(p.GetPath()) for p in stage.Traverse()])
print("IsLoaded:", bldg.IsLoaded(), stage.GetPrimAtPath("/World/sm_bldgF_02").IsLoaded())

stage.GetPseudoRoot().Unload()                  # usdview の Root > Unload と同じ
print("after root Unload:", len(list(stage.Traverse())), "prims")
print("load set:", stage.GetLoadSet())
'''),
        dict(title="補足：ペイロードはリファレンスより弱い", run=True, py='''
from pxr import Usd, Sdf

for name, size in [("ref.usda", 1.0), ("pay.usda", 2.0)]:
    l = Sdf.Layer.CreateNew(name)
    p = Sdf.CreatePrimInLayer(l, "/Asset")
    p.specifier = Sdf.SpecifierDef
    p.typeName = "Cube"
    Sdf.AttributeSpec(p, "size", Sdf.ValueTypeNames.Double).default = size
    l.defaultPrim = "Asset"
    l.Save()

stage = Usd.Stage.CreateInMemory()
prim = stage.DefinePrim("/Thing")
prim.GetPayloads().AddPayload("./pay.usda")
prim.GetReferences().AddReference("./ref.usda")
print("size (reference wins):", prim.GetAttribute("size").Get())
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>prim.GetPayloads().AddPayload(assetPath[, primPath])</code></td><td>ペイロードを追加</td></tr>
<tr><td><code>Usd.Stage.Open(path, Usd.Stage.LoadNone)</code></td><td>全ペイロードをアンロードで開く（既定は LoadAll）</td></tr>
<tr><td><code>prim.Load()</code> / <code>prim.Unload()</code></td><td>そのプリム以下をロード／アンロード</td></tr>
<tr><td><code>prim.IsLoaded()</code></td><td>ロード済みか</td></tr>
<tr><td><code>stage.Load(path)</code> / <code>stage.Unload(path)</code> / <code>GetLoadSet()</code></td><td>ステージ側から操作（補足）</td></tr>
<tr><td><code>usdviewApi.stage</code></td><td>usdview の Interpreter でステージを得る</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="raw", title="🏙️ ペイロードをロード／アンロード", desc="ビルをタップしてロード状態を切り替えます。ロード済みの分だけ中身（Body・Roof）が合成されます。",
             html="""<div class="chips"><button type="button" id="plN">LoadNone で開く</button><button type="button" id="plA">LoadAll</button></div><div id="plB" style="display:flex;gap:8px;margin:10px 0"></div><div class="log" id="plO"></div>""",
             js="""{const n=['sm_bldgF_01','sm_bldgF_02','sm_bldgF_03'];let on=[true,true,true];const B=document.getElementById('plB'),O=document.getElementById('plO');
const d=()=>{B.innerHTML=n.map((x,i)=>'<button type="button" data-i="'+i+'" style="flex:1;min-width:0;padding:8px 4px;border-radius:8px;border:2px '+(on[i]?'solid #76b900':'dashed #adb5bd')+';background:'+(on[i]?'#ebfbee':'transparent')+'"><div style="font-size:22px">'+(on[i]?'🏢':'⬜')+'</div><div class="small" style="overflow-wrap:anywhere">'+x+'</div></button>').join('');
const tr=['/World'];n.forEach((x,i)=>{if(on[i]){tr.push('/World/'+x);tr.push('/World/'+x+'/Body');tr.push('/World/'+x+'/Roof')}});O.innerHTML='Traverse()：'+tr.length+' プリム<br><span class="small">'+tr.join(', ')+'</span><br><span class="small muted">アンロード中のプリム自身も既定の Traverse には出ません（loaded が条件）。</span>'};
B.addEventListener('click',e=>{const b=e.target.closest('button');if(b){on[+b.dataset.i]=!on[+b.dataset.i];d()}});document.getElementById('plN').onclick=()=>{on=[false,false,false];d()};document.getElementById('plA').onclick=()=>{on=[true,true,true];d()};d();}"""),
    ],
    cards=[
        ["Payload", "ペイロード", "ロード／アンロードできるリファレンス。LIVERPS の P。"],
        ["Load and Unload", "ロードとアンロード", "ペイロードの先を合成する／しない。"],
        ["Deferred loading", "遅延読み込み", "必要になるまで読み込まないこと。"],
        ["LoadNone", "Usd.Stage.LoadNone", "全ペイロードをアンロードで開くオプション。"],
        ["Load set", "ロードセット", "ロードされているペイロードの集合。"],
        ["usdview Interpreter", "usdview の Interpreter", "Window > Interpreter。usdviewApi.stage。"],
    ],
    traps=[
        ("P は R より弱い", "LIVERPS で payload は reference の後。"),
        ("リファレンスはアンロード不可", "リファレンスは常に合成される。"),
        ("アンロードで子孫も消える", "ペイロードの先のシーン記述ごと合成から外れる。"),
        ("参照元のオピニオンは残る", "アンロードしても、ペイロードを持つプリム自身とそこに書いた値は残る。"),
        ("リスト編集可能", "ペイロードも prepend などで複数付けられる。"),
    ],
    quiz=[
        dict(d="Composition", en="What capability do payloads have that references do not?", ja="リファレンスになくてペイロードにある機能は？", o=[["Loading and unloading on demand", "必要に応じたロードとアンロード"], ["Translating paths into the destination", "参照元へのパスの変換"], ["List editing with prepend and append", "prepend や append のリスト編集"], ["Applying a layer offset to time", "時間へのレイヤーオフセット"]], a=0, x="Payloads are like references, but with the added ability of being able to load and unload."),
        dict(d="Composition", en="A prim has both a reference and a payload authoring size. Which wins?", ja="同じプリムのリファレンスとペイロードが size を書く。勝つのは？", o=[["The payload", "ペイロード"], ["The last authored", "後に書いた方"], ["The reference", "リファレンス"], ["Neither", "どちらでもない"]], a=2, x="Payloads are weaker than references (実行確認済み)."),
        dict(d="Pipeline Development", en="How do you open a stage with all payloads unloaded?", ja="全ペイロードをアンロードした状態でステージを開くには？", o=[["Usd.Stage.Open(path, load=False, payloads=0)", ""], ["Usd.Stage.OpenUnloaded(path, Usd.Stage.LoadAll)", ""], ["Usd.Stage.Open(path).GetRootLayer().MuteAll()", ""], ["Usd.Stage.Open(path, Usd.Stage.LoadNone)", ""]], a=3, x="既定は LoadAll。"),
        dict(d="Content Aggregation", en="What is the main benefit of opening a large city scene with payloads unloaded?", ja="大きな都市シーンをペイロードをアンロードで開く主な利点は？", o=[["Higher render quality for the city", "街の描画品質が上がる"], ["Faster opening and less memory use", "速く開けてメモリも少なくて済む"], ["Automatic LODs for distant buildings", "遠くのビルに自動で LOD がつく"], ["Smaller files on disk for each asset", "各アセットのディスク上のファイルが小さくなる"]], a=1, x="save load time, memory."),
        dict(d="Debugging and Troubleshooting", en="After unloading /World/red_cube_01 in usdview, its child prims disappear from the tree. Why?", ja="usdview で red_cube_01 をアンロードすると子プリムも消える。なぜ？", o=[["They were deleted from the asset file", "アセットファイルから削除された"], ["usdview hides the children of selected prims", "usdview は選択したプリムの子を隠す"], ["The children were made inactive", "子が非アクティブになった"], ["Unloading drops the payload's content", "アンロードでペイロードの中身が外れる"]], a=3, x="unload all their scene description."),
        dict(d="Pipeline Development", en="Which call loads a single payloaded prim in usdview's Python interpreter?", ja="usdview の Interpreter で1つのペイロードをロードする呼び出しは？", o=[["usdviewApi.LoadPrimAtPath('/World/sm_bldgF_01')", ""], ["stage.LoadAll('/World/sm_bldgF_01', recursive=0)", ""], ["stage.GetPrimAtPath('/World/sm_bldgF_01').Load()", ""], ["stage.GetPrimAtPath('/World/sm_bldgF_01').SetActive(True)", ""]], a=2, x="原典の手順 16。"),
        dict(d="Composition", en="How does the usda for a payload differ from a reference?", ja="ペイロードの usda はリファレンスとどう違う？", o=[["Only the keyword: payload instead of references", "キーワードだけ（payload を使う）"], ["The payload must live in a separate file", "ペイロードは別ファイルに置く必要がある"], ["A payload cannot name a target prim path", "ペイロードはプリムパスを指定できない"], ["A payload must always point at a binary .usdc file", "ペイロードは必ずバイナリ .usdc を指す必要がある"]], a=0, x="the only difference is the keyword."),
        dict(d="Composition", en="Can multiple payloads be applied to the same prim?", ja="同じプリムに複数のペイロードを付けられる？", o=[["No, a prim may have only one payload", "いいえ、ペイロードは1つまで"], ["Yes, list-edited just like references", "はい、リスト編集で複数書ける"], ["Only when authored in the root layer", "ルートレイヤーに書いたときだけ"], ["Only inside a variant of the prim", "プリムのバリアントの中だけ"]], a=1, x="Payload composition arcs can be applied to the same prim in a list-editable way."),
    ],
    summary=[
        "ペイロード＝ロード／アンロードできるリファレンス（LIVERPS の P）",
        "全部アンロードで開き、必要な所だけロード → 時間とメモリを節約",
        "アンロードすると子孫ごと合成から外れる。リファレンスはアンロード不可",
        "ペイロードはリファレンスより弱い",
        "<code>AddPayload</code> / <code>Stage.Open(path, LoadNone)</code> / <code>prim.Load()</code>",
    ],
    new_terms="遅延読み込み（Deferred loading）／ロードセット（Load set）",
    next="<p>第5部の4章目。次は <b>5-5 カプセル化（Encapsulation）</b>です。</p>",
)
