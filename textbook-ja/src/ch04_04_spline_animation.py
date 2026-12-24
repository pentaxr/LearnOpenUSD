"""4-4 スプラインアニメーション（Spline Animation）"""

BODY = r"""
<h3>何に困っていたのか</h3>
<p>時間サンプルは「この時刻にこの値」を並べるだけなので、なめらかな動きを表すには、たくさんのフレームに値を焼き込む必要があります。焼き込むと、アニメーターが Blender の F-Curve や Unity の AnimationCurve で作った<b>曲線の形</b>（接線や補間の種類）は失われ、あとで直すのも難しくなります。</p>
<p>スプラインは、キーと接線そのものをファイルに書き、<b>曲線のまま</b>受け渡すしくみです。値を読むときに USD が曲線を評価するので、少ないデータでなめらかに動き、元の DCC と同じ曲線を再現できます。</p>

<h3>スプラインアニメーションとは</h3>
<p>時間サンプルは、選んだタイムコードに値を書き、その間を（たとえば線形に）補間する素直な方法で、単純な動きやほぼ折れ線の動きに向きます。</p>
<p>これに対して<b>アニメーションスプライン（Animation Spline）</b>は、次の要素で<b class="k">曲線</b>を表します。</p>
<ul>
<li><b>ノット（knot）</b>：時刻と値のキー</li>
<li><b>接線（tangent）</b>のデータ</li>
<li>ノット間の<b>補間モード</b>（linear・curve など）</li>
</ul>
<p>密な時間サンプルよりも滑らかで疎なアニメーションを表せ、<b>インナーループ（inner loop）</b>（プロトタイプ区間を値をずらしながら繰り返す）や、ノットの範囲外への<b>外挿（extrapolation）</b>（曲線全体の繰り返しなど）にも対応します。パイプラインのツールや DCC のエクスポートが、対応する属性に直接スプラインを書けます。</p>

<figure class="diagram">
<svg viewBox="0 0 340 150" role="img" aria-label="時間サンプルとスプライン">
 <g font-size="11">
  <line x1="20" y1="120" x2="320" y2="120" stroke="#adb5bd"/>
  <polyline points="30,110 80,60 130,90 180,40" fill="none" stroke="#adb5bd" stroke-width="2" stroke-dasharray="4 3"/>
  <path d="M30 110 C55 60, 60 55, 80 60 S115 100, 130 90 S165 30, 180 40" fill="none" stroke="#76b900" stroke-width="3"/>
  <g fill="#76b900"><circle cx="30" cy="110" r="5"/><circle cx="80" cy="60" r="5"/><circle cx="130" cy="90" r="5"/><circle cx="180" cy="40" r="5"/></g>
  <path d="M180 40 C200 30, 215 30, 230 40" fill="none" stroke="#1c7ed6" stroke-width="2.5" stroke-dasharray="6 3"/>
  <path d="M230 40 C245 70, 260 100, 280 110 S310 80, 320 60" fill="none" stroke="#1c7ed6" stroke-width="2.5" stroke-dasharray="6 3"/>
  <text x="100" y="20" text-anchor="middle" fill="#4e7a00">● ノット＋接線 → 滑らかな曲線</text>
  <text x="270" y="20" text-anchor="middle" fill="#1c7ed6">外挿（範囲外）</text>
  <text x="100" y="140" text-anchor="middle" fill="#5b6475">点線：同じキーを時間サンプルで線形補間</text>
 </g>
</svg>
<figcaption>図1　スプライン（緑）と、範囲外の外挿（青）</figcaption>
</figure>

<h3>使える型と優先順位</h3>
<ul>
<li>スプラインは<b class="k">浮動小数点のスカラー属性だけ</b>：<code>half</code>・<code>float</code>・<code>double</code>。それ以外の型名では <code>Ts.Spline</code> がエラー</li>
<li>だから <code>AddTranslateOp</code>・<code>AddRotateXYZOp</code>・<code>AddScaleOp</code>（3成分の float3/double3/half3）には直接使えない。<b>単軸の op</b>（<code>AddRotateZOp</code> → float、<code>AddTranslateXOp</code> → double）を使うか、成分ごとに1本ずつ作る</li>
<li><code>attr.Get(t)</code> は合成されたスプラインを時刻 t で評価する（レイヤーの時間写像つき）。ただし<b>同等以上に強い場所に時間サンプルがあると時間サンプルが勝つ</b>。そのとき <code>attr.HasSpline()</code> は False</li>
<li>レイヤーオフセットは、時間サンプルと同じようにスプラインの時間もずらす</li>
<li>再生の秒換算は、引き続きステージの <code>timeCodesPerSecond</code>・<code>startTimeCode</code>・<code>endTimeCode</code> が決める</li>
</ul>
<div class="box note"><span class="lbl">補足（実行確認済み）</span>usd-core 26.11 では <code>SetInnerLoopParams</code> を呼ぶと「inner looping is deprecated（非推奨）」の警告が出ました。動作はしますが、新しいバージョンでは外挿（LoopRepeat など）での表現も検討しましょう。</div>
"""

CH = dict(
    id="4-4", part=4, title="スプラインアニメーション", title_en="Spline Animation",
    domains=["model", "dx", "vis"],
    sources=[("Spline Animation", "beyond-basics/spline-animation.html")],
    learn=[
        "アニメーションスプライン＝ノット・接線・補間モードで表す曲線",
        "インナーループと外挿（extrapolation）",
        "使えるのは half / float / double のスカラー属性だけ",
        "時間サンプルはスプラインに勝つ（HasSpline が False に）",
        "<code>pxr.Ts</code>（Spline / Knot / LoopParams / Extrapolation）と <code>attr.SetSpline</code>",
    ],
    body=BODY,
    examples=[
        dict(title="例1：最小のスプライン（rotateZ を 0→180）", run=True, py='''
from pxr import Usd, UsdGeom, Ts

stage = Usd.Stage.CreateInMemory()
xform = UsdGeom.Xform.Define(stage, "/World/Spinner")
# xformOp:rotateZ は float → スプライン可
attr = xform.AddRotateZOp(opSuffix="yaw").GetAttr()
tn = str(attr.GetTypeName())

spline = Ts.Spline(tn)
spline.SetKnot(Ts.Knot(typeName=tn, time=0, value=0, nextInterp=Ts.InterpLinear))
spline.SetKnot(Ts.Knot(typeName=tn, time=48, value=180, nextInterp=Ts.InterpLinear))
attr.SetSpline(spline)

print("type:", tn, "Get(24):", attr.Get(24), "HasSpline:", attr.HasSpline())
print("Get(100) (past last knot, held):", attr.Get(100))
# 時間サンプルを書くとスプラインは隠れる
attr.Set(5.0, 10)
print("after Set sample -> HasSpline:", attr.HasSpline(), "Get(24):", attr.Get(24))
''', usda_title="usda で見たスプライン（例：インナーループ）", usda='''
def Xform "RotatingCube"
{
    # .spline で曲線を書く
    float xformOp:rotateZ:yaw.spline = {
        # ループ: (protoStart, protoEnd, 前回数, 後回数, 値オフセット)
        loop: (0, 24, 0, 3, 90),
        # ノット 時刻0 値0、後ろは linear
        0: 0; pre (0, 0); post linear,
    }
    uniform token[] xformOpOrder = ["xformOp:rotateZ:yaw"]
}
'''),
        dict(title="例2：インナーループで 90° ずつ回す", run=True, py='''
import warnings
warnings.simplefilter("ignore")
from pxr import Usd, UsdGeom, Ts

stage = Usd.Stage.CreateInMemory()
xform = UsdGeom.Xform.Define(stage, "/World/RotatingCube")
attr = xform.AddRotateZOp(opSuffix="yaw").GetAttr()
tn = str(attr.GetTypeName())

spline = Ts.Spline(tn)
spline.SetKnot(Ts.Knot(typeName=tn, time=0, value=0, nextInterp=Ts.InterpLinear))
lp = Ts.LoopParams()
lp.protoStart, lp.protoEnd = 0, 24   # プロトタイプ区間
lp.numPostLoops = 3                  # 後ろに3回繰り返す
lp.valueOffset = 90                  # 1回ごとに +90°
spline.SetInnerLoopParams(lp)
attr.SetSpline(spline)
for t in (0, 12, 24, 48, 96):
    print(f"t={t}: {attr.Get(t)}")
'''),
        dict(title="例3：外挿（Oscillate）とレイヤーオフセット", run=True, py='''
from pxr import Usd, UsdGeom, Ts, Sdf

# 揺れ：-12° → 12°（0..60）、その後は往復で外挿
stage = Usd.Stage.CreateInMemory()
rock = UsdGeom.Xform.Define(stage, "/World/Rock").AddRotateYOp(opSuffix="rock").GetAttr()
tn = str(rock.GetTypeName())
sp = Ts.Spline(tn)
sp.SetKnot(Ts.Knot(typeName=tn, time=0, value=-12, nextInterp=Ts.InterpCurve))
sp.SetKnot(Ts.Knot(typeName=tn, time=60, value=12, nextInterp=Ts.InterpCurve))
sp.SetPostExtrapolation(Ts.Extrapolation(Ts.ExtrapLoopOscillate))
rock.SetSpline(sp)
print(f"t=45: {rock.Get(45):.2f}  t=75: {rock.Get(75):.2f}  t=120: {rock.Get(120):.2f}")

# スライド（translateX は double）を参照し、片方に +24 のオフセット
rig = Usd.Stage.CreateNew("rig.usda")
r = UsdGeom.Xform.Define(rig, "/SlideRig")
rig.SetDefaultPrim(r.GetPrim())
a = r.AddTranslateXOp(opSuffix="slide").GetAttr()
tn = str(a.GetTypeName())
s2 = Ts.Spline(tn)
s2.SetKnot(Ts.Knot(typeName=tn, time=0, value=0, nextInterp=Ts.InterpLinear))
s2.SetKnot(Ts.Knot(typeName=tn, time=48, value=4, nextInterp=Ts.InterpLinear))
a.SetSpline(s2)
rig.Save()

scene = Usd.Stage.CreateInMemory()
scene.DefinePrim("/World/Left").GetReferences().AddReference("./rig.usda")
scene.DefinePrim("/World/Right").GetReferences().AddReference(
    "./rig.usda", layerOffset=Sdf.LayerOffset(offset=24))
attr = "xformOp:translateX:slide"
print("t=24 Left:", scene.GetPrimAtPath("/World/Left").GetAttribute(attr).Get(24),
      "Right:", scene.GetPrimAtPath("/World/Right").GetAttribute(attr).Get(24))
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>Ts.Spline(typeName)</code></td><td>"half" / "float" / "double" のみ</td></tr>
<tr><td><code>Ts.Knot(typeName=, time=, value=, nextInterp=)</code></td><td>ノット。Ts.InterpLinear / InterpCurve など</td></tr>
<tr><td><code>spline.SetKnot(knot)</code></td><td>ノットを追加</td></tr>
<tr><td><code>Ts.LoopParams()</code> + <code>SetInnerLoopParams</code></td><td>インナーループ</td></tr>
<tr><td><code>SetPostExtrapolation(Ts.Extrapolation(mode))</code></td><td>ExtrapLoopRepeat / ExtrapLoopOscillate など</td></tr>
<tr><td><code>attr.SetSpline(spline)</code> / <code>HasSpline()</code></td><td>属性に設定／有無</td></tr>
<tr><td><code>Sdf.LayerOffset(offset, scale)</code></td><td>参照の時間をずらす</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="raw", title="📈 外挿モードの違い", desc="-12°→12°（0〜60）の曲線を、最後のノットより後でどう続けるかを切り替えます。",
             html="""<div class="chips" id="spM"><button type="button" data-v="held">なし（Held）</button><button type="button" data-v="rep">LoopRepeat</button><button type="button" data-v="osc">LoopOscillate</button></div>
<svg viewBox="0 0 300 120" width="100%" id="spG" role="img" aria-label="グラフ"></svg><div class="log" id="spO"></div>""",
             js="""{let m='osc';const G=document.getElementById('spG'),O=document.getElementById('spO');
const base=t=>-12+24*(3*(t/60)**2-2*(t/60)**3);
const f=t=>{if(t<=60)return base(t);const k=Math.floor(t/60),r=t-60*k;if(m==='held')return 12;if(m==='rep')return base(r)+24*k;return k%2?base(60-r):base(r)};
const d=()=>{document.querySelectorAll('#spM button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===m));let p='';for(let t=0;t<=180;t+=3){const v=f(t);p+=(10+t*1.55)+','+(60-v*(m==='rep'?0.6:2))+' '}
G.innerHTML='<line x1="10" y1="60" x2="290" y2="60" stroke="#dee2e6"/><line x1="103" y1="5" x2="103" y2="115" stroke="#adb5bd" stroke-dasharray="3 3"/><text x="106" y="14" font-size="10" fill="#5b6475">最後のノット t=60</text><polyline points="'+p+'" fill="none" stroke="#76b900" stroke-width="2.5"/>';
O.innerHTML={held:'外挿なし：最後の値（12°）を<b>保持</b>',rep:'<b>LoopRepeat</b>：形を繰り返し、毎回 最初と最後の差（24°）ずつずれる → 一方向に回り続ける',osc:'<b>LoopOscillate</b>：区間を鏡のように往復 → 揺れ続ける'}[m]};
document.getElementById('spM').addEventListener('click',e=>{const b=e.target.closest('button');if(b){m=b.dataset.v;d()}});d();}"""),
    ],
    cards=[
        ["Animation Spline", "アニメーションスプライン", "ノット・接線・補間モードで表す曲線。"],
        ["Knot", "ノット", "時刻と値のキー。"],
        ["Tangent", "接線", "ノットでの曲線の傾き。"],
        ["Inner loop", "インナーループ", "プロトタイプ区間を値オフセットつきで繰り返す。"],
        ["Extrapolation", "外挿", "ノット範囲外の値の決め方（Held / Repeat / Oscillate…）。"],
        ["pxr.Ts", "Ts モジュール", "スプラインの Python API。"],
        ["SetSpline", "SetSpline", "属性にスプラインを設定する。"],
    ],
    traps=[
        ("スカラーだけ", "half / float / double のみ。double3 の translate には使えない→単軸 op か成分ごと。"),
        ("時間サンプルが勝つ", "同等以上に強い場所に時間サンプルがあればスプラインは隠れ、HasSpline は False。"),
        ("外挿なしは保持", "最後のノットより後は最後の値を保持（held）。"),
        ("Repeat と Oscillate", "Repeat は形を繰り返して値がずれていく、Oscillate は往復。"),
        ("オフセットも効く", "レイヤーオフセットは時間サンプルと同じようにスプラインの時間もずらす。"),
    ],
    quiz=[
        dict(d="Data Modeling", en="Which attribute type can hold an animation spline?", ja="アニメーションスプラインを持てる属性の型は？", o=[["double3", ""], ["token", ""], ["float", ""], ["matrix4d", ""]], a=2, x="half / float / double のスカラーのみ。"),
        dict(d="Data Exchange", en="A DCC exports translate as double3. How can it be represented with splines?", ja="DCC が translate を double3 で出力。スプラインで表すには？", o=[["Use single-axis ops or one spline per component", "単軸 op か成分ごとに1本のスプライン"], ["Create a single Ts.Spline of type 'double3' for it", "'double3' 型の Ts.Spline を1本だけ作る"], ["It cannot; convert it to time samples only", "できない。時間サンプルに変換するしかない"], ["Store the three curves in a relationship", "3本の曲線をリレーションシップに入れる"]], a=0, x="Ts.Spline は他の型名でエラー（実行確認済み）。"),
        dict(d="Composition", en="An attribute has a spline and time samples at the same location. What does attr.Get(t) return?", ja="同じ場所にスプラインと時間サンプル。Get(t) は？", o=[["The spline value", "スプラインの値"], ["The time-sampled value", "時間サンプルの値"], ["The average of the two", "両者の平均"], ["The default value", "default 値"]], a=1, x="Time samples win over splines; HasSpline() reports False."),
        dict(d="Data Modeling", en="Which post-extrapolation mode mirrors the authored segment so the motion swings back and forth?", ja="区間を鏡のように往復させる後方外挿モードは？", o=[["Ts.ExtrapLoopRepeat", ""], ["Ts.ExtrapLoopReset", ""], ["Ts.ExtrapSlopedRepeat", "Ts.ExtrapSlopedRepeat"], ["Ts.ExtrapLoopOscillate", ""]], a=3, x="Repeat は形を繰り返して値がずれていく。"),
        dict(d="Pipeline Development", en="A reference to a spline-animated rig has Sdf.LayerOffset(offset=24). At global t=24, which source time is evaluated?", ja="スプラインのリグを offset=24 で参照。グローバル t=24 で評価される元の時刻は？", o=[["48", ""], ["24", ""], ["0", ""], ["-24", ""]], a=2, x="The right instance sees source time t - 24."),
        dict(d="Visualization", en="With no extrapolation set, what is returned for a time after the last knot?", ja="外挿なしで最後のノットより後の時刻は？", o=[["Zero after the last knot", "最後のノット以降は 0"], ["An error for out-of-range time", "範囲外の時刻でエラー"], ["The first knot's value again", "最初のノットの値に戻る"], ["The last knot's value, held", "最後のノットの値を保持"]], a=3, x="querying times past the last knot holds the last value."),
        dict(d="Pipeline Development", en="Which call attaches a spline to an attribute?", ja="属性にスプラインを付ける呼び出しは？", o=[["attr.Set(spline)", ""], ["attr.SetSpline(spline)", ""], ["Ts.Attach(attr, spline)", ""], ["attr.AddSpline(spline)", ""]], a=1, x="UsdAttribute.SetSpline。"),
        dict(d="Data Modeling", en="What does an inner loop with valueOffset = 90 and numPostLoops = 3 over a 0→90 prototype produce at the end of the 4th segment?", ja="0→90 のプロトタイプ、valueOffset=90、numPostLoops=3。4区間目の終わりの値は？", o=[["360", ""], ["90", ""], ["180", ""], ["270", ""]], a=0, x="プロトタイプ＋3回、毎回+90 → 360（実行確認済み）。"),
    ],
    summary=[
        "スプライン＝ノット・接線・補間モードの曲線。疎で滑らか",
        "インナーループ（区間の繰り返し）と外挿（Held / Repeat / Oscillate）",
        "half / float / double のスカラーのみ。3成分は単軸 op か成分ごと",
        "時間サンプルはスプラインに勝つ。レイヤーオフセットはスプラインにも効く",
        "<code>Ts.Spline</code> / <code>Ts.Knot</code> / <code>attr.SetSpline</code>",
    ],
    new_terms="ノット（Knot）／接線（Tangent）／インナーループ（Inner loop）／外挿（Extrapolation）",
    next="<p>第4部の4章目。次は <b>4-5 カスタムプロパティ（Custom Properties）</b>です。</p>",
)
