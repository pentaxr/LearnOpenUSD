"""8-6 ポイントインスタンスのリファインメントと FAQ"""
import importlib.util
from pathlib import Path
def _load(n):
    s = importlib.util.spec_from_file_location(n, Path(__file__).with_name(n + ".py"))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
W, P = _load("_warehouse"), _load("_pointinst")

BODY = r"""
<h3>① primvar によるリファインメント</h3>
<p><b><code>vertex</code> 補間</b>の primvar を PointInstancer に書くと、<b>インスタンスごと</b>に1要素ずつ適用されます。シーングラフ インスタンシングと同じく、primvar を読むプロトタイプを使えば多様さを出せます。例：梱包材のマテリアルが <code>primvars:peanut_color</code> を読むなら、PointInstancer に配列を書いて1粒ずつ色を変えられる。</p>

<h3>② 新しいプロトタイプを足す</h3>
<p>明示的プロトタイプなので、シーングラフ インスタンシングより手間がかかります。</p>
<ol>
<li>新しいプロトタイプのプリム階層を<b>定義</b>する</li>
<li><code>prototypes</code> リレーションシップに<b>追加</b>する</li>
<li><code>protoIndices</code> を<b>更新</b>して、どのインスタンスが使うかを決める</li>
</ol>

<h3>③ 可視性と非アクティブ化</h3>
<p>下流のどこでも、インスタンスを<b>刈り取る</b>（prune）か<b>隠す</b>ことができます。</p>
<div class="scroll-x"><table>
<tr><th></th><th><code>inactiveIds</code></th><th><code>invisibleIds</code></th></tr>
<tr><td>種類</td><td><b>メタデータ</b></td><td><b>アトリビュート</b></td></tr>
<tr><td>効果</td><td>刈り取る（完全に除外）</td><td>隠す</td></tr>
<tr><td>使いどころ</td><td>それ以外の場合（既定の選択）</td><td>時間で<b>オン・オフをアニメーション</b>するとき</td></tr>
<tr><td>強み</td><td><b>リスト編集</b>できるので id を疎に追加・削除できる</td><td>時間サンプルを持てる</td></tr>
</table></div>
<p>原典の動画：物理シミュレーションで箱からこぼれた梱包材を非アクティブ化。</p>

<h3>④ プロモーション（Promotion）</h3>
<p>ポイントインスタンスを、ステージ上の<b>本格的なサブグラフ</b>に格上げして、直感的に上書きできるようにすることです。手順は「<b>刈り取ってから、同じ位置に本物のアセットをリファレンスする</b>」。例：CM 制作で梱包材の1粒をアニメーションするキャラクターにしたいとき、その点を <code>inactiveIds</code> で消し、キャラクターを同じ位置にリファレンスして自由にアニメーション・上書きする。</p>

<h3>演習：刈り取り・プロモーション・primvar</h3>
<p>原典では usdview の Interpreter で、パレットの手前の箱（<b>index 1228</b>）を扱います。</p>
<ul>
<li><b>刈り取り</b>：<code>pi.DeactivateId(1228)</code>。PointInstancer に「この点を完全に除外」というメタデータが書かれる</li>
<li><b>プロモーション</b>：<code>ComputeInstanceTransformsAtTime()</code> で行列を求め（<code>applyMask=UsdGeom.PointInstancer.IgnoreMask</code> で、非アクティブにした点も取得）、平行移動・回転・スケールを取り出して、リファレンスした箱に書く。この方法は <code>positions</code> を直接読むより頑健で、プロトタイプの変換や速度も考慮される。ただし PointInstancer プリム自身の変換は考慮していない簡略版（演習では原点にあるので問題なし）</li>
<li><b>primvar</b>：<code>primvars:cleanness</code> を vertex で 2000 個書いても、<b>見た目は変わらない</b>。プロトタイプとしてリファレンスした箱が自分で値を持っていて、子孫のオピニオンの方が強いから。プロトタイプ側の値を <code>Block()</code> すると汚れ具合がばらける</li>
</ul>
<div class="box note"><span class="lbl">強さの関係</span>World → Scatter（<b>弱い</b>）→ Prototypes → CubeBox（<b>強い</b>）。primvar は「子孫が値を持っていなければ」継承される。</div>

<h3>FAQ：シーングラフ インスタンシングとポイントインスタンシングの違い</h3>
<div class="scroll-x"><table>
<tr><th></th><th>シーングラフ</th><th>ポイント</th></tr>
<tr><td>方式</td><td><b>合成</b>ベース</td><td><b>スキーマ</b>ベース</td></tr>
<tr><td>プロトタイプ</td><td>合成アークから<b>暗黙</b>に</td><td>シーン記述で<b>明示</b></td></tr>
<tr><td>インスタンスの特定</td><td><b>パス</b>（子孫も）</td><td><b>インデックス</b></td></tr>
<tr><td>編集</td><td>instanceable プリムは編集可、サブグラフ（インスタンス プロキシ）は読み取り専用</td><td>配列を編集</td></tr>
<tr><td>非インスタンス化</td><td><b>透過的</b>（transparent）</td><td><b>侵襲的</b>（invasive）</td></tr>
<tr><td>組み合わせ</td><td>—</td><td>シーングラフ インスタンシングと<b>併用可</b></td></tr>
<tr><td>向いているもの</td><td>複雑なコンポーネントの再利用（棚、ロボット）</td><td>大量の単純なもの（木の葉）</td></tr>
</table></div>
"""

CH = dict(
    id="8-6", part=8, title="ポイントインスタンスのリファインメントと FAQ", title_en="Refining Point Instances & Instancing FAQ",
    domains=["agg", "model", "vis"],
    sources=[("Refining Point Instances", "asset-modularity-instancing/refining-point-instances.html"), ("OpenUSD Instancing FAQ", "asset-modularity-instancing/instancing-faq.html")],
    learn=[
        "vertex 補間の primvar でインスタンスごとに変える",
        "新しいプロトタイプを足す3ステップ",
        "inactiveIds（メタデータ）と invisibleIds（アトリビュート）の使い分け",
        "プロモーション：刈り取って同じ位置に本物をリファレンス",
        "シーングラフとポイント インスタンシングの比較",
    ],
    body=BODY,
    examples=[
        dict(title="演習：刈り取りとプロモーション", run=True, setup=W.BUILD + P.AUTHOR, files=P.FILES, py='''
pi.DeactivateId(1228)                                 # 点 1228 を刈り取る
print("inactiveIds:", pi.GetPrim().GetMetadata("inactiveIds"))
t = Usd.TimeCode.Default()
print("visible transforms:", len(pi.ComputeInstanceTransformsAtTime(t, t)))

# プロモーション：非アクティブな点もマスクを無視して取得
xforms = pi.ComputeInstanceTransformsAtTime(t, t, applyMask=UsdGeom.PointInstancer.IgnoreMask)
m = xforms[1228]
box = stage.DefinePrim("/World/CubeBox_01")
box.GetReferences().AddReference("./CubeBox.usda")
bx = UsdGeom.Xformable(box)
bx.AddTranslateOp().Set(m.ExtractTranslation())
bx.AddOrientOp().Set(Gf.Quatf(m.ExtractRotation().GetQuat()))
bx.AddScaleOp().Set(Gf.Vec3f(*(v.GetLength() for v in m.ExtractRotationMatrix())))
print("same place:", Gf.IsClose(bx.ComputeLocalToWorldTransform(t).ExtractTranslation(), m.ExtractTranslation(), 1e-3))

pi.InvisId(5, 10)                                     # 時刻10で点5を隠す（アニメーション向き）
print("invisibleIds @10:", list(pi.GetInvisibleIdsAttr().Get(10)))
''', usda_title="結果の usda（抜粋）", usda='''
def PointInstancer "Scatter" (
    # メタデータ：リスト編集できる
    inactiveIds = [1228]
)
{
    # アトリビュート：時間サンプルを持てる
    int64[] invisibleIds.timeSamples = {
        10: [5],
    }
}

# 刈り取った点の位置に本物の箱をリファレンス
def "CubeBox_01" (
    prepend references = @./CubeBox.usda@
)
{
    double3 xformOp:translate = (416.85, -688.83, -0.06)
    quatf xformOp:orient = (0.70, 0.70, 0.06, 0.06)
    float3 xformOp:scale = (1, 1, 1)
    uniform token[] xformOpOrder = ["xformOp:translate", "xformOp:orient", "xformOp:scale"]
}
'''),
        dict(title="演習：primvar で汚れ具合をばらつかせる", run=True, setup=W.BUILD + P.AUTHOR + "import random\nrandom.seed(1)\n", files=P.FILES, py='''
pv_api = UsdGeom.PrimvarsAPI(pi)
cleanness = pv_api.CreatePrimvar("cleanness", Sdf.ValueTypeNames.FloatArray, UsdGeom.Tokens.vertex)
cleanness.Set([random.uniform(0.3, 1) for x in range(2000)])   # 点ごとに1つ

box_proto = stage.GetPrimAtPath("/World/Scatter/Prototypes/CubeBox")
attr = box_proto.GetAttribute("primvars:cleanness")
print("prototype opinion:", list(attr.Get()))       # 子孫の値の方が強い → 見た目が変わらない
attr.Block()                                         # プロトタイプ側の値をブロック
print("after Block:", attr.Get(), "| has value:", attr.HasValue())
print("instancer primvar:", cleanness.GetInterpolation(), len(cleanness.Get()))
'''),
        dict(title="補足：新しいプロトタイプを足す3ステップ", run=True, setup="from pxr import Usd, UsdGeom, Gf, Sdf\n", py='''
stage = Usd.Stage.CreateInMemory()
pi = UsdGeom.PointInstancer.Define(stage, "/PI")
a = UsdGeom.Cube.Define(stage, "/PI/Prototypes/A")
pi.CreatePrototypesRel().SetTargets([a.GetPath()])
pi.CreateProtoIndicesAttr([0, 0, 0, 0])
pi.CreatePositionsAttr([Gf.Vec3f(i, 0, 0) for i in range(4)])

b = UsdGeom.Sphere.Define(stage, "/PI/Prototypes/B")       # 1. 定義
pi.GetPrototypesRel().AddTarget(b.GetPath())               # 2. rel に追加
pi.GetProtoIndicesAttr().Set([0, 1, 0, 1])                 # 3. protoIndices を更新
print(pi.GetPrototypesRel().GetTargets())
print(list(pi.GetProtoIndicesAttr().Get()))
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>pi.DeactivateId(id)</code> / <code>ActivateId</code></td><td>inactiveIds メタデータを編集（刈り取り）</td></tr>
<tr><td><code>pi.InvisId(id, time)</code> / <code>VisId</code></td><td>invisibleIds アトリビュートを編集（隠す）</td></tr>
<tr><td><code>ComputeInstanceTransformsAtTime(t, base, applyMask=IgnoreMask)</code></td><td>非アクティブな点も含めて行列を取得</td></tr>
<tr><td><code>m.ExtractTranslation() / ExtractRotation() / ExtractRotationMatrix()</code></td><td>行列から成分を取り出す</td></tr>
<tr><td><code>UsdGeom.PrimvarsAPI(pi).CreatePrimvar(name, type, UsdGeom.Tokens.vertex)</code></td><td>インスタンスごとの primvar</td></tr>
<tr><td><code>attr.Block()</code></td><td>プロトタイプ側の値をブロック</td></tr>
<tr><td><code>GetPrototypesRel().AddTarget(path)</code></td><td>プロトタイプを追加</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="raw", title="🫥 刈り取る？ 隠す？", desc="点をタップして状態を切り替え、時刻スライダーを動かしてください。inactiveIds は常に消え、invisibleIds は時刻ごとに変えられます。",
             html="""<div class="chips" id="ivMode"><button type="button" data-m="in" aria-pressed="true">inactiveIds に追加</button><button type="button" data-m="inv">invisibleIds（この時刻だけ）</button></div>
<svg viewBox="0 0 320 70" id="ivSvg" style="width:100%;max-width:340px"></svg>
<label style="display:block;font-size:13px">time = <b id="ivT">1</b> <input type="range" min="1" max="3" value="1" id="ivR" style="width:60%"></label><div class="log" id="ivLog"></div>""",
             js="""{let mode='in',t=1;const N=8,ina=new Set(),inv={1:new Set(),2:new Set(),3:new Set()};const S=document.getElementById('ivSvg'),L=document.getElementById('ivLog');
function draw(){S.innerHTML=[...Array(N)].map((_,i)=>{const a=ina.has(i),h=inv[t].has(i);return `<g data-i="${i}" style="cursor:pointer"><rect x="${6+i*39}" y="10" width="32" height="32" rx="6" fill="${a?'none':h?'#dee2e6':'#e8590c'}" stroke="${a?'#adb5bd':'#e8590c'}" stroke-dasharray="${a?'4 3':''}"/><text x="${22+i*39}" y="60" text-anchor="middle" font-size="11" fill="currentColor">${i}</text></g>`}).join('');
L.innerHTML='inactiveIds = ['+[...ina].sort((a,b)=>a-b).join(', ')+']（メタデータ・時間なし）<br>invisibleIds.timeSamples = {'+[1,2,3].map(k=>k+': ['+[...inv[k]].sort((a,b)=>a-b).join(', ')+']').join(', ')+'}';}
document.getElementById('ivMode').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;mode=b.dataset.m;document.querySelectorAll('#ivMode button').forEach(x=>x.setAttribute('aria-pressed',x===b))});
S.addEventListener('click',e=>{const g=e.target.closest('g');if(!g)return;const i=+g.dataset.i;const s=mode==='in'?ina:inv[t];s.has(i)?s.delete(i):s.add(i);draw()});
document.getElementById('ivR').addEventListener('input',e=>{t=+e.target.value;document.getElementById('ivT').textContent=t;draw()});draw();}"""),
        dict(kind="raw", title="⚖️ どっちのインスタンシング？", desc="表示された特徴が、シーングラフ インスタンシングとポイントインスタンシングのどちらに当てはまるか選んでください。",
             html="""<div class="log" id="sgQ" style="font-weight:700"></div><div class="chips" id="sgB"><button type="button" data-v="0">Scenegraph</button><button type="button" data-v="1">Point</button></div><div class="log" id="sgR"></div>""",
             js="""{const I=[['Composition-based',0],['Schema-based',1],['Implicit prototypes',0],['Explicit prototypes',1],['Instances identifiable via index',1],['Identifiable via path',0],['Transparent deinstancing',0],['Invasive deinstancing',1],['Good for shelves and robots',0],['Good for leaves on trees',1]];let k=0,ok=0;const Q=document.getElementById('sgQ'),R=document.getElementById('sgR');
function show(){Q.textContent=k<I.length?(k+1)+'/'+I.length+'：'+I[k][0]:'完了！ '+ok+'/'+I.length+' 正解（もう一度タップで最初から）'}
document.getElementById('sgB').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(k>=I.length){k=0;ok=0;R.textContent='';show();return}const c=+b.dataset.v===I[k][1];ok+=c;R.textContent=(c?'⭕ ':'❌ ')+I[k][0]+' → '+(I[k][1]?'Point':'Scenegraph');k++;show()});show();}"""),
    ],
    cards=[
        ["inactiveIds", "非アクティブ id", "刈り取るためのメタデータ。リスト編集できる。"],
        ["invisibleIds", "非表示 id", "隠すためのアトリビュート。オン・オフのアニメーション向き。"],
        ["Promotion", "プロモーション（格上げ）", "点を刈り取り、同じ位置に本物のアセットをリファレンス。"],
        ["IgnoreMask", "マスクを無視", "非アクティブ・非表示の点も含めて変換を計算する指定。"],
        ["vertex interpolation (instancer)", "vertex 補間（インスタンサー）", "PointInstancer の primvar をインスタンスごとに適用。"],
        ["Invasive deinstancing", "侵襲的な非インスタンス化", "ポイントは配列を変えないと個別化できない。"],
    ],
    traps=[
        ("inactiveIds はメタデータ、invisibleIds はアトリビュート", "アニメーションしたいなら invisibleIds、それ以外は inactiveIds。"),
        ("primvar を書いても変わらない", "プロトタイプ側の値が子孫として強い。Block() する。"),
        ("プロモーションでは IgnoreMask", "刈り取った点は既定のマスクで行列が返らない（2000 → 1999、補足・実行確認済み）。"),
        ("透過的 vs 侵襲的", "シーングラフは instanceable=false で透過的、ポイントは配列とプロトタイプを作り替える侵襲的な作業。"),
        ("補足：継承されるのは constant だけ", "FindPrimvarWithInheritance は constant 補間の primvar だけを祖先から探す。vertex の primvar はインスタンサーがインスタンスごとに割り当てる（実行確認済み）。"),
    ],
    quiz=[
        dict(d="Visualization", en="You want to animate a point instance on and off over time. Which should you use?", ja="ポイントインスタンスを時間でオン・オフしたい。使うのは？",
             o=[["invisibleIds attribute", "invisibleIds アトリビュート"], ["inactiveIds metadata", "inactiveIds メタデータ"], ["Remove it from protoIndices each frame", "毎フレーム protoIndices から消す"], ["Deactivate the PointInstancer", "PointInstancer を非アクティブ化"]], a=0, x=""),
        dict(d="Data Modeling", en="What is a nice feature of inactiveIds?", ja="inactiveIds の良いところは？",
             o=[["It can be list-edited to sparsely add and remove ids", "リスト編集で id を疎に追加・削除できる"], ["It can be time-sampled", "時間サンプルを持てる"], ["It hides prototypes", "プロトタイプを隠す"], ["It is an attribute", "アトリビュートである"]], a=0, x=""),
        dict(d="Content Aggregation", en="Which steps are needed to introduce a new prototype into a PointInstancer?", ja="PointInstancer に新しいプロトタイプを足すには？",
             o=[["Define the prim hierarchy, add it to prototypes, update protoIndices", "定義 → rel に追加 → protoIndices を更新"], ["Only define it under Prototypes", "Prototypes の下に定義するだけ"], ["Set instanceable on it", "instanceable にする"], ["Add a variant set", "バリアントセットを足す"]], a=0, x=""),
        dict(d="Content Aggregation", en="What is 'promotion' of a point instance?", ja="ポイントインスタンスの「プロモーション」とは？",
             o=[["Deactivating the instance and referencing a full asset at the same transform", "点を非アクティブ化し、同じ変換で本物のアセットをリファレンス"], ["Moving it to a stronger layer", "強いレイヤーへ移す"], ["Increasing its LOD", "LOD を上げる"], ["Making it a prototype", "プロトタイプにする"]], a=0, x=""),
        dict(d="Pipeline Development", en="Why pass applyMask=UsdGeom.PointInstancer.IgnoreMask when promoting a pruned instance?", ja="刈り取った点をプロモーションするとき applyMask=IgnoreMask を渡す理由は？",
             o=[["To still get the transform of the deactivated instance", "非アクティブ化した点の変換も取得するため"], ["To ignore prototype transforms", "プロトタイプの変換を無視"], ["To speed up computation", "高速化"], ["To include the PointInstancer's own transform", "PI 自身の変換を含める"]], a=0, x=""),
        dict(d="Debugging and Troubleshooting", en="You author a vertex primvars:cleanness on a PointInstancer, but the boxes look unchanged. Likely cause?", ja="PointInstancer に vertex の primvars:cleanness を書いたが見た目が変わらない。原因は？",
             o=[["The prototype has its own stronger cleanness opinion; block it", "プロトタイプ側の値が強い。Block する"], ["Primvars don't work on PointInstancers", "PI では primvar は効かない"], ["The array must be constant interpolation", "constant にする必要"], ["inactiveIds hides the change", "inactiveIds のせい"]], a=0, x=""),
        dict(d="Content Aggregation", en="How are instances identified in point instancing vs scenegraph instancing?", ja="インスタンスの特定方法は？（ポイント vs シーングラフ）",
             o=[["By index vs by path", "インデックス vs パス"], ["By path vs by index", "パス vs インデックス"], ["Both by path", "どちらもパス"], ["Both by name", "どちらも名前"]], a=0, x=""),
        dict(d="Content Aggregation", en="Which statement about deinstancing is correct?", ja="非インスタンス化について正しいのは？",
             o=[["Scenegraph deinstancing is transparent; point deinstancing is invasive", "シーングラフは透過的、ポイントは侵襲的"], ["Both are transparent", "どちらも透過的"], ["Point deinstancing is transparent", "ポイントが透過的"], ["Scenegraph instances cannot be deinstanced", "シーングラフは解除できない"]], a=0, x=""),
        dict(d="Composition", en="Which is composition-based instancing with implicit prototypes?", ja="合成ベースで暗黙のプロトタイプを持つのは？",
             o=[["Scenegraph instancing", "シーングラフ インスタンシング"], ["Point instancing", "ポイントインスタンシング"], ["Both", "両方"], ["Neither", "どちらでもない"]], a=0, x=""),
        dict(d="Data Modeling", en="Can point instancing be combined with scenegraph instancing?", ja="ポイントインスタンシングはシーングラフ インスタンシングと併用できる？",
             o=[["Yes", "できる"], ["No, they are mutually exclusive", "排他"], ["Only in .usdc", ".usdc のみ"], ["Only without primvars", "primvar なしなら"]], a=0, x="FAQ に May be combined with scenegraph instancing とある。"),
    ],
    summary=[
        "vertex 補間の primvar は PointInstancer のインスタンスごとに効く（プロトタイプ側の値は Block）",
        "新プロトタイプ：定義 → prototypes に追加 → protoIndices 更新",
        "アニメーションは invisibleIds、それ以外は inactiveIds（リスト編集できるメタデータ）",
        "プロモーション：刈り取って同じ変換で本物をリファレンス（IgnoreMask）",
        "シーングラフ＝合成・暗黙・パス・透過的、ポイント＝スキーマ・明示・インデックス・侵襲的",
    ],
    new_terms="非アクティブ id（inactiveIds）／非表示 id（invisibleIds）／プロモーション（Promotion）／侵襲的な非インスタンス化（Invasive deinstancing）",
    next="<p>第8部の最終章です。これで本編は終わり。次は <b>第9部 模擬試験</b>（英語の 4 択、本番形式）に進みましょう。</p>",
)
