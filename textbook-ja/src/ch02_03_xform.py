"""2-3 Xform"""

BODY = r"""
<h3>何のためにあるのか</h3>
<p>車の車輪を車体と一緒に動かしたいとき、全部の部品に同じ移動を書くのは手間です。Unity では親の Transform を動かせば子もついてきます。USD でその「親」の役をするのが Xform です。Xform に移動・回転・スケールを書くと、その下のプリムはすべて、親の座標の中に置かれます。</p>

<h3>Xform とは</h3>
<p>Xform は、<b class="k">移動（translation）・回転（rotation）・スケール（scaling）などの変換データを持ち、それを子プリムに適用する</b>プリムです。Xform は "transform" の略で、子が存在する空間そのものを変換する役割を表しています。3D シーンのオブジェクトをまとめて配置・操作する強力な道具です。</p>

<h3>階層的な変換</h3>
<p>親の Xform にかけた変換は、<b class="k">すべての子プリムに効きます</b>。複数のオブジェクトを親に対して相対的に動かしたいとき欠かせません。</p>
<ul>
<li>キャラクターやロボットアームのアニメーション（各パーツが Xform の子）</li>
<li>建築ビジュアライゼーションで、部屋の家具をまとめて拡大・回転</li>
</ul>
<figure class="diagram">
<svg viewBox="0 0 340 150" role="img" aria-label="親 Xform の回転が子に伝わる">
 <g font-size="11">
  <g transform="translate(90 80)">
   <circle r="6" fill="#76b900"/>
   <g transform="rotate(-30)"><rect x="0" y="-6" width="90" height="12" rx="4" fill="#1c7ed6" opacity=".7"/>
    <g transform="translate(90 0) rotate(-40)"><circle r="5" fill="#76b900"/><rect x="0" y="-5" width="70" height="10" rx="4" fill="#7048e8" opacity=".7"/></g></g>
  </g>
  <text x="60" y="110" fill="#1d2330">Shoulder（Xform）</text>
  <text x="200" y="40" fill="#1d2330">Elbow（子の Xform）</text>
  <text x="170" y="138" text-anchor="middle" fill="#5b6475">肩を回すと、ひじから先も一緒に回る</text>
 </g>
</svg>
<figcaption>図1　階層的な変換（ロボットアームの例・補足図）</figcaption>
</figure>

<h3>UsdGeom と変換の基礎</h3>
<ul>
<li><code>UsdGeom</code> は、DCC ツール間でジオメトリを交換する土台となる、3D グラフィックス関連のプリムとプロパティのスキーマを定義する</li>
<li>UsdGeom のすべてのクラスは <code>UsdGeomImageable</code>（描画・可視化されうるもの）を継承する</li>
<li><b class="k">すべてのジオメトリプリムは直接変換できる</b>。変換できるプリムのスキーマは <code>UsdGeomXformable</code></li>
<li><code>UsdGeomXform</code> は変換の<b>具象スキーマ</b>で、自身も変換でき、子をグループとして変換できる</li>
</ul>

<h3>xformOpOrder：変換の順番</h3>
<p>Xform の変換は、<b>変換オペレーション（xformOp）</b>を並べたものです。その適用順を表すのが <code>xformOpOrder</code> アトリビュートです。<b class="k">順番が違うと結果も変わる</b>ので、xformOpOrder の理解は重要です。<code>AddXformOp(opType)</code> で op を足し、返ってきた op に値を <code>Set</code> します。</p>
<div class="box note"><span class="lbl">補足：順番の読み方</span>xformOpOrder は<b>左が親側</b>で、点には右の op から順にかかります。<code>["xformOp:translate", "xformOp:rotateZ"]</code> なら「その場で回してから移動」、逆順なら「移動してから原点まわりに回す（公転）」になります。下の「触って確かめる」で試せます。</div>
"""

ORDER_HTML = r"""
<div class="chips" id="xoo"><button type="button" aria-pressed="true" data-o="TR">[translate, rotateZ]</button><button type="button" aria-pressed="false" data-o="RT">[rotateZ, translate]</button></div>
<label class="small">rotateZ：<span id="xang">45</span>°<input type="range" id="xr" min="0" max="180" value="45" style="width:100%;height:32px"></label>
<svg id="xsvg" viewBox="-110 -110 220 220" style="width:100%;max-width:300px;height:auto;display:block;margin:auto;background:var(--bg);border-radius:8px"></svg>
<div class="log" id="xlog"></div>
"""
ORDER_JS = r"""
{let o='TR';const tx=60;const r=document.getElementById('xr'),svg=document.getElementById('xsvg'),log=document.getElementById('xlog');
const draw=()=>{const a=+r.value;document.getElementById('xang').textContent=a;const rad=a*Math.PI/180;
let cx,cy;if(o==='TR'){cx=tx;cy=0}else{cx=tx*Math.cos(rad);cy=tx*Math.sin(rad)}
const g=`<line x1="-105" y1="0" x2="105" y2="0" stroke="#adb5bd"/><line x1="0" y1="-105" x2="0" y2="105" stroke="#adb5bd"/><circle r="3" fill="#5b6475"/>`;
svg.innerHTML=g+`<g transform="translate(${cx} ${-cy}) rotate(${-a})"><rect x="-16" y="-16" width="32" height="32" fill="#1c7ed6" opacity=".75"/><rect x="8" y="-4" width="14" height="8" fill="#e8590c"/></g>`;
log.innerHTML=o==='TR'?`<code>["xformOp:translate","xformOp:rotateZ"]</code>：箱は x=60 に<b>移動したまま、その場で ${a}° 回転</b>。`:`<code>["xformOp:rotateZ","xformOp:translate"]</code>：箱は<b>原点を中心に ${a}° 公転</b>して (${cx.toFixed(1)}, ${cy.toFixed(1)}) へ。`};
document.getElementById('xoo').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;o=b.dataset.o;document.querySelectorAll('#xoo button').forEach(x=>x.setAttribute('aria-pressed',x===b));draw()});r.addEventListener('input',draw);draw();}
"""

CH = dict(
    id="2-3", part=2, title="Xform", title_en="Xform",
    domains=["model", "vis", "pipe"],
    sources=[("Xform", "scene-description-blueprints/xform.html")],
    learn=[
        "Xform＝変換データを持ち、子に適用するプリム",
        "階層的な変換（親の変換が子すべてに効く）",
        "UsdGeomImageable / UsdGeomXformable / UsdGeomXform の関係",
        "xformOp と <code>xformOpOrder</code>：順番で結果が変わる",
        "<code>UsdGeom.Xform.Define</code> / <code>AddXformOp</code> / <code>GetXformOpOrderAttr</code>",
    ],
    body=BODY,
    examples=[
        dict(title="例1：Xform を定義する", run=True, py='''
from pxr import Usd, UsdGeom

stage = Usd.Stage.CreateNew("xform_prim.usda")
# /World に Xform を定義
world = UsdGeom.Xform.Define(stage, "/World")
stage.Save()
print(stage.ExportToString(addSourceFileComment=False))
''', usda_title="xform_prim.usda", usda='''
#usda 1.0

# 変換を持てるグループ
def Xform "World"
{
}
'''),
        dict(title="補足：xformOp を足して、順番の違いを確かめる", run=True, py='''
from pxr import Usd, UsdGeom, Gf

stage = Usd.Stage.CreateInMemory()

def make(path, order):
    x = UsdGeom.Xform.Define(stage, path)
    for kind in order:
        if kind == "T":
            # AddXformOp の戻り値（op）に Set する
            x.AddTranslateOp().Set(Gf.Vec3d(10, 0, 0))
        else:
            x.AddRotateZOp().Set(90)
    return x

a = make("/A", "TR")   # translate → rotateZ
b = make("/B", "RT")   # rotateZ → translate
print("A order:", a.GetXformOpOrderAttr().Get())
print("B order:", b.GetXformOpOrderAttr().Get())

# 子の原点がワールドのどこに来るか
for x in (a, b):
    m = x.ComputeLocalToWorldTransform(Usd.TimeCode.Default())
    print(x.GetPath(), "origin ->", m.Transform(Gf.Vec3d(0, 0, 0)),
          " +x axis ->", m.TransformDir(Gf.Vec3d(1, 0, 0)))
print(stage.GetRootLayer().ExportToString())
''', usda_title="A と B の違い", usda='''
def Xform "A"
{
    double3 xformOp:translate = (10, 0, 0)
    float xformOp:rotateZ = 90
    # 左が親側：translate → その場で rotateZ
    uniform token[] xformOpOrder = ["xformOp:translate", "xformOp:rotateZ"]
}

def Xform "B"
{
    float xformOp:rotateZ = 90
    double3 xformOp:translate = (10, 0, 0)
    # rotateZ が親側：回った座標系で x に 10 → (0, 10, 0)
    uniform token[] xformOpOrder = ["xformOp:rotateZ", "xformOp:translate"]
}
''', note="同じ2つの op でも、順番だけで原点の行き先が (10,0,0) と (0,10,0) に分かれます。"),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>UsdGeom.Xform.Define(stage, path)</code></td><td>Xform を定義</td></tr>
<tr><td><code>xform.AddXformOp(opType)</code></td><td>op を追加して返す（値は op.Set）</td></tr>
<tr><td><code>xform.AddTranslateOp()</code> / <code>AddRotateZOp()</code> / <code>AddScaleOp()</code></td><td>種類別の op 追加（補足）</td></tr>
<tr><td><code>xform.GetXformOpOrderAttr()</code></td><td>適用順のアトリビュート</td></tr>
<tr><td><code>xformable.ComputeLocalToWorldTransform(time)</code></td><td>ワールド行列を計算（補足）</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="raw", title="🔄 xformOpOrder の順番で結果が変わる", desc="同じ translate (60,0) と rotateZ でも、順番で箱の位置が変わります。", html=ORDER_HTML, js=ORDER_JS),
        dict(kind="sorter", title="🌳 UsdGeom の継承（基底 → 派生）", top="一般的", bottom="具体的",
             items=[["UsdGeomImageable", "描画・可視化されうるもの"], ["UsdGeomXformable", "変換を持てる"], ["UsdGeomXform", "変換の具象スキーマ"]]),
    ],
    cards=[
        ["Xform", "Xform（変換）", "変換データを持ち、子に適用するプリム。"],
        ["xformOp", "変換オペレーション", "translate・rotate・scale などの1つの変換。"],
        ["xformOpOrder", "変換の適用順", "xformOp を並べたアトリビュート。順番で結果が変わる。"],
        ["UsdGeomXformable", "Xformable", "変換可能なプリムのスキーマ。全ジオメトリが該当。"],
        ["UsdGeomImageable", "Imageable", "描画・可視化されうるものの基底スキーマ。"],
        ["Hierarchical transform", "階層的な変換", "親の変換が子孫すべてに効くこと。"],
        ["Local-to-world", "ローカル→ワールド変換", "親を含めて累積したワールド行列。"],
    ],
    traps=[
        ("順番が大事", "xformOpOrder の順番を入れ替えると結果が変わる。"),
        ("ジオメトリも変換できる", "Mesh や Sphere などすべてのジオメトリプリムは Xformable。Xform でなくても xformOp を持てる。"),
        ("Scope との違い", "Xform は変換できる。Scope は変換できない。"),
        ("AddXformOp は op を返す", "値は返ってきた op に Set する。"),
    ],
    quiz=[
        dict(d="Data Modeling", en="A parent Xform is rotated 90 degrees. What happens to its child prims?", ja="親の Xform を 90° 回転した。子プリムはどうなる？", o=[["Nothing; children keep world-space transforms", "何も変わらない"], ["Only Xform children rotate; geometry does not", "Xform の子だけ回り、ジオメトリは回らない"], ["They become inactive", "非アクティブになる"], ["They are rotated along with the parent", "親と一緒に回転する"]], a=3, x="階層的な変換：親の変換は子すべてに効きます。"),
        dict(d="Visualization", en="Two Xforms have the same translate and rotateZ values but different xformOpOrder. What is true?", ja="translate と rotateZ の値が同じで xformOpOrder だけ違う2つの Xform。正しいのは？", o=[["They always produce the same world transform", "常に同じワールド変換になる"], ["The op order can change the resulting transform", "op の順番で結果の変換が変わりうる"], ["xformOpOrder only affects time-sampled values", "xformOpOrder は時間サンプルにしか効かない"], ["USD sorts the ops into a canonical order", "USD が正規の順に自動で並べ替える"]], a=1, x="原典：Different orders can yield different results."),
        dict(d="Data Modeling", en="Which schema encapsulates prims that are transformable?", ja="変換可能なプリムを表すスキーマは？", o=[["UsdGeomXformable", ""], ["UsdGeomImageable", ""], ["UsdGeomScope", ""], ["UsdShadeMaterial", ""]], a=0, x="UsdGeomXformable。Imageable はその基底（描画されうるもの）。"),
        dict(d="Pipeline Development", en="How do you set the value of a transform operation added with AddXformOp(opType)?", ja="AddXformOp(opType) で足した op の値を設定するには？", o=[["Pass the value as a second argument to AddXformOp", "AddXformOp の第2引数"], ["Edit xformOpOrder directly", "xformOpOrder を直接編集"], ["Call Set() on the returned op", "返ってきた op の Set() を呼ぶ"], ["Use SetMetadata", "SetMetadata"]], a=2, x="原典の Python 例：op = xform.AddXformOp(opType); op.Set(value)。"),
        dict(d="Data Modeling", en="Which statement about UsdGeom geometry prims is correct?", ja="UsdGeom のジオメトリプリムについて正しいのは？", o=[["Only Xform prims can carry transforms", "変換を持てるのは Xform だけ"], ["Geometry prims must be children of a Scope", "Scope の子でなければならない"], ["Geometry prims inherit from UsdShade", "UsdShade を継承する"], ["All geometry prims are directly transformable", "すべてのジオメトリプリムは直接変換できる"]], a=3, x="原典：All geometry prims are directly transformable."),
    ],
    summary=[
        "Xform＝移動・回転・スケールを持ち、子に適用するプリム",
        "親の変換は子孫すべてに効く（階層的な変換）",
        "UsdGeomImageable → Xformable → Xform。全ジオメトリは Xformable",
        "変換は xformOp の並び。<code>xformOpOrder</code> の順番で結果が変わる",
        "<code>AddXformOp</code> で op を足し、op に <code>Set</code>",
    ],
    new_terms="変換オペレーション（xformOp）／変換の適用順（xformOpOrder）／ローカル→ワールド変換（Local-to-world）",
    next="<p>第2部の3章目。次は <b>2-4 XformCommonAPI</b> で、よくある変換を簡単に扱う API を学びます。</p>",
)
