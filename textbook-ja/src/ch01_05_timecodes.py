"""1-5 タイムコードとタイムサンプル"""

BODY = r"""
<h3>何のためにあるのか</h3>
<p>アニメーションでは「この時刻にこの値」を記録する必要があります。Blender や Unity では、それをフレーム番号やタイムラインのキーで扱います。USD も同じで、時刻の目盛りを<b>タイムコード</b>、その時刻の値を<b>タイムサンプル</b>と呼びます。目盛りに単位を持たせず、ファイルごとに「1秒あたりいくつか」を決めておくことで、24fps の素材と 30fps の素材を混ぜても時間がずれないようにしています。</p>

<h3>2つの用語</h3>
<table>
<tr><th>用語</th><th>意味</th></tr>
<tr><td><b>タイムコード</b><br><span class="en">Time Code</span></td><td>時間上の1点。<b class="k">単位を持たない</b>。「フレーム」のようなもので、単位はステージから決まる</td></tr>
<tr><td><b>タイムサンプル</b><br><span class="en">Time Sample</span></td><td>アトリビュートに結びついた<b>時間で変わる個々の値</b>。タイムコード → 値 の対応表で、アニメーションを表す</td></tr>
</table>

<h3>タイムコードを秒に直す：timeCodesPerSecond</h3>
<p>すべてのタイムサンプルのタイムコードは、<b class="k">ルートレイヤー</b>のメタデータ <code>timeCodesPerSecond</code> の値をもとに秒へ換算されます。これにより、アプリに合った範囲と刻みでサンプルを書きつつ、再生時には現実の時間へ確実に対応づけられます。</p>
<figure class="diagram">
<svg viewBox="0 0 340 110" role="img" aria-label="timeCodesPerSecond 24 のとき 48 は 2 秒">
 <g font-size="11">
  <line x1="20" y1="50" x2="320" y2="50" stroke="#1d2330" stroke-width="2"/>
  <g fill="#1d2330" text-anchor="middle">
   <line x1="20" y1="44" x2="20" y2="56" stroke="#1d2330"/><text x="20" y="38">0</text><text x="20" y="74" fill="#5b6475">0 秒</text>
   <line x1="140" y1="44" x2="140" y2="56" stroke="#1d2330"/><text x="140" y="38">24</text><text x="140" y="74" fill="#5b6475">1 秒</text>
   <line x1="260" y1="44" x2="260" y2="56" stroke="#76b900" stroke-width="3"/><text x="260" y="38" font-weight="700" fill="#4e7a00">48</text><text x="260" y="74" fill="#4e7a00" font-weight="700">2 秒</text>
  </g>
  <text x="170" y="100" text-anchor="middle" fill="#1d2330">timeCodesPerSecond = 24 → 48 / 24 = 2 秒</text>
 </g>
</svg>
<figcaption>図1　上段がタイムコード、下段が現実の時間</figcaption>
</figure>

<h3>開始と終了：startTimeCode / endTimeCode</h3>
<p>ステージには、タイムラインの範囲を示す <code>startTimeCode</code> と <code>endTimeCode</code> のメタデータを設定できます。Python では <code>stage.SetStartTimeCode()</code> / <code>stage.SetEndTimeCode()</code> を使います。<code>Usd.TimeCode</code> は単位のない汎用の時間の目盛りで、秒やフレームへの対応は <code>UsdStage</code> が決めます。</p>

<h3>タイムサンプルは「線形補間」される</h3>
<p>アトリビュートをあるタイムコードで評価すると、値は<b class="k">前後のタイムサンプルから線形補間（linear interpolation）</b>されます。これでなめらかに再生できます。</p>
<p><code>attr.Set(value, time)</code> の形で、時刻と値を渡して書きます。たとえば Cube の size を、時刻1で 1、時刻60で 10 にすると、その間の値は USD が補間します。</p>

<div class="box note"><span class="lbl">原典の注意</span>タイムサンプルは、フレームごとに焼き込んだ（baked）アニメーションに向いており、<b>再現性のあるデータ交換</b>に適しています。ただし<b>アニメーションカーブの代わりではありません</b>。複雑なアニメーションはスクリプトではなく DCC で作ることが推奨されています（カーブ自体は 4-4 スプラインアニメーションで扱う）。</div>

<h3>補足（原典外・usd-core で実行確認済み）</h3>
<ul>
<li>最初のサンプルより前、最後のサンプルより後は、端の値が<b>保持（held）</b>される（例：時刻1→1、60→10 なら、時刻0は1、時刻100は10）</li>
<li>時刻を指定しない <code>attr.Get()</code> は<b>デフォルト時刻（Default）</b>の問い合わせ。タイムサンプルは使われず、デフォルト値（なければスキーマのフォールバック）を返す</li>
<li>デフォルト値とタイムサンプルの両方があると、時刻を指定した問い合わせではタイムサンプルが優先される</li>
<li>usda では <code>double size.timeSamples = { 1: 1, 60: 10, }</code> のように書かれる</li>
<li>timeCodesPerSecond を書かないときの既定値は 24</li>
</ul>
"""

SLIDER_HTML = r"""
<div class="small">Sphere の <code>translate</code> の y（原典 Example 2 のキー）。スライダーで時刻を動かします。</div>
<svg id="tsplot" viewBox="0 0 320 170" style="width:100%;height:auto;background:var(--bg);border-radius:8px;margin-top:6px"></svg>
<input id="tsrange" type="range" min="-5" max="70" step="0.5" value="20" style="width:100%;height:32px" aria-label="時刻">
<div class="chips"><button type="button" id="tslin" aria-pressed="true">linear（既定）</button><button type="button" id="tsheld" aria-pressed="false">held（補足）</button></div>
<div class="log" id="tsout"></div>
"""

SLIDER_JS = r"""
{const K=[[1,5.5],[30,-4.5],[45,-5],[50,-3.25],[60,5.5]];let held=false;
const svg=document.getElementById('tsplot'),rng=document.getElementById('tsrange'),out=document.getElementById('tsout');
const X=t=>20+(t+5)/75*290,Y=v=>85-v*12;
const val=t=>{if(t<=K[0][0])return K[0][1];if(t>=K[K.length-1][0])return K[K.length-1][1];for(let i=0;i<K.length-1;i++){const[a,va]=K[i],[b,vb]=K[i+1];if(t>=a&&t<=b)return held?va:va+(vb-va)*(t-a)/(b-a)}};
const draw=()=>{const t=+rng.value,v=val(t);let pts='';for(let x=-5;x<=70;x+=.5)pts+=`${X(x)},${Y(val(x))} `;
svg.innerHTML=`<line x1="20" y1="${Y(0)}" x2="310" y2="${Y(0)}" stroke="#adb5bd"/><polyline points="${pts}" fill="none" stroke="#1c7ed6" stroke-width="2"/>`+K.map(k=>`<circle cx="${X(k[0])}" cy="${Y(k[1])}" r="4" fill="#76b900"/><text x="${X(k[0])}" y="${Y(k[1])-8}" font-size="9" text-anchor="middle" fill="#5b6475">${k[0]}</text>`).join('')+`<line x1="${X(t)}" y1="10" x2="${X(t)}" y2="160" stroke="#e8590c" stroke-dasharray="3 3"/><circle cx="${X(t)}" cy="${Y(v)}" r="5" fill="#e8590c"/>`;
const sec=(t/24).toFixed(2);const at=K.find(k=>k[0]===t);
out.innerHTML=`時刻 <b>${t}</b>（24 tps なら ${sec} 秒）→ y = <b>${v.toFixed(3)}</b>　${at?'（ちょうどサンプルがある）':t<1||t>60?'（範囲外：端の値を保持）':held?'（held：直前のサンプルの値）':'（前後のサンプルから線形補間）'}`};
rng.addEventListener('input',draw);
document.getElementById('tslin').addEventListener('click',e=>{held=false;e.target.setAttribute('aria-pressed',true);document.getElementById('tsheld').setAttribute('aria-pressed',false);draw()});
document.getElementById('tsheld').addEventListener('click',e=>{held=true;e.target.setAttribute('aria-pressed',true);document.getElementById('tslin').setAttribute('aria-pressed',false);draw()});
draw();}
"""

CALC_HTML = r"""
<div class="small">timeCodesPerSecond と タイムコードから、実時間を計算します。</div>
<div style="display:flex;gap:8px;flex-wrap:wrap;margin:6px 0">
<label class="small">timeCodesPerSecond<br><input id="tcps" type="number" value="24" min="1" style="font-size:16px;width:110px;padding:6px"></label>
<label class="small">タイムコード<br><input id="tcv" type="number" value="48" style="font-size:16px;width:110px;padding:6px"></label></div>
<div class="log" id="tcout"></div>
"""
CALC_JS = r"""
{const a=document.getElementById('tcps'),b=document.getElementById('tcv'),o=document.getElementById('tcout');
const f=()=>{const p=+a.value||24,v=+b.value||0;o.innerHTML=`${v} ÷ ${p} = <b>${(v/p).toFixed(3)} 秒</b>（タイムコード 0 からの経過時間）`};a.addEventListener('input',f);b.addEventListener('input',f);f();}
"""

CH = dict(
    id="1-5", part=1, title="タイムコードとタイムサンプル", title_en="Time Codes and Time Samples",
    domains=["model", "dx", "vis"],
    sources=[("Time Codes and Time Samples", "stage-setting/timecodes-timesamples.html")],
    learn=[
        "タイムコード（Time Code）＝単位のない時間の点",
        "タイムサンプル（Time Sample）＝タイムコード→値の対応",
        "<code>timeCodesPerSecond</code> による秒への換算",
        "<code>SetStartTimeCode</code> / <code>SetEndTimeCode</code> と <code>attr.Set(value, time)</code>",
        "サンプル間の線形補間と、範囲外・デフォルト時刻の振る舞い（補足）",
    ],
    body=BODY,
    examples=[
        dict(title="例1：開始・終了タイムコードを設定する", run=True, py='''
from pxr import Usd, UsdGeom

stage = Usd.Stage.CreateInMemory()
UsdGeom.Sphere.Define(stage, "/World/Sphere")

# タイムラインの範囲を 1〜60 に
stage.SetStartTimeCode(1)
stage.SetEndTimeCode(60)

# ルートレイヤーの先頭（メタデータ）だけ表示
print(stage.GetRootLayer().ExportToString().split("def")[0])
print("tps:", stage.GetTimeCodesPerSecond())
''', usda_title="レイヤーのメタデータ", usda='''
#usda 1.0
(
    # タイムラインの終了
    endTimeCode = 60
    # タイムラインの開始
    startTimeCode = 1
)
'''),
        dict(title="例2：アトリビュートにタイムサンプルを書く", run=True, py='''
from pxr import Usd, UsdGeom, Gf

stage = Usd.Stage.CreateInMemory()
sphere = UsdGeom.Sphere.Define(stage, "/World/Sphere")
api = UsdGeom.XformCommonAPI(sphere)

# 時刻ごとに位置を設定（上下に跳ねる）
keys = {1: 5.5, 30: -4.5, 45: -5.0, 50: -3.25, 60: 5.5}
for t, y in keys.items():
    api.SetTranslate(Gf.Vec3d(0, y, 0), time=t)

attr = sphere.GetPrim().GetAttribute("xformOp:translate")
# 書かれたサンプルの時刻一覧
print(attr.GetTimeSamples())
# 15 はサンプルの間 → 線形補間される
print("t=15:", attr.Get(15))
print(stage.GetRootLayer().ExportToString())
''', usda_title="タイムサンプルの書き方", usda='''
def Sphere "Sphere"
{
    # .timeSamples に「時刻: 値」を並べる
    double3 xformOp:translate.timeSamples = {
        1: (0, 5.5, 0),
        30: (0, -4.5, 0),
        45: (0, -5, 0),
        50: (0, -3.25, 0),
        60: (0, 5.5, 0),
    }
    uniform token[] xformOpOrder = ["xformOp:translate"]
}
'''),
        dict(title="補足：デフォルト値・範囲外・補間の確認", run=True, py='''
from pxr import Usd, UsdGeom

stage = Usd.Stage.CreateInMemory()
size = UsdGeom.Cube.Define(stage, "/C").GetSizeAttr()
size.Set(time=1, value=1)
size.Set(time=60, value=10)

# 時刻を指定しない＝デフォルト時刻 → サンプルは使われず fallback
print("Get():", size.Get())
# 範囲外は端の値を保持
print("t=0:", size.Get(0), " t=100:", size.Get(100))
# 間は線形補間
print("t=30.5:", size.Get(30.5))
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>stage.SetStartTimeCode(t)</code> / <code>SetEndTimeCode(t)</code></td><td>タイムラインの範囲</td></tr>
<tr><td><code>stage.GetTimeCodesPerSecond()</code></td><td>秒への換算率</td></tr>
<tr><td><code>attr.Set(value, time)</code></td><td>タイムサンプルを書く</td></tr>
<tr><td><code>attr.Get(time)</code></td><td>その時刻の値（補間あり）</td></tr>
<tr><td><code>attr.GetTimeSamples()</code></td><td>サンプルのある時刻一覧</td></tr>
<tr><td><code>Usd.TimeCode(30)</code> / <code>Usd.TimeCode.Default()</code></td><td>時刻オブジェクト／デフォルト時刻</td></tr>
<tr><td><code>XformCommonAPI.SetTranslate(v, time=t)</code></td><td>時刻つきで移動を設定</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="raw", title="📈 タイムサンプルの補間を動かして見る", html=SLIDER_HTML, js=SLIDER_JS),
        dict(kind="raw", title="⏱ タイムコード → 秒 計算機", html=CALC_HTML, js=CALC_JS),
    ],
    cards=[
        ["Time Code", "タイムコード", "単位のない時間の点。フレームのようなもの。"],
        ["Time Sample", "タイムサンプル", "ある時刻におけるアトリビュートの値。"],
        ["timeCodesPerSecond", "1秒あたりのタイムコード数", "ルートレイヤーのメタデータ。秒への換算に使う。"],
        ["startTimeCode / endTimeCode", "開始／終了タイムコード", "ステージのタイムライン範囲を示すメタデータ。"],
        ["Linear interpolation", "線形補間", "前後のサンプルを直線でつないで値を求めること。"],
        ["Default time", "デフォルト時刻", "時刻を指定しない問い合わせ。デフォルト値を見る。"],
        ["Baked animation", "焼き込みアニメーション", "フレームごとに値を書いたアニメーション。"],
        ["Usd.TimeCode", "UsdTimeCode", "時刻を表すクラス。Default() や数値で作る。"],
    ],
    traps=[
        ("タイムコードに単位はない", "「タイムコードは秒」は誤り。秒への換算は timeCodesPerSecond（ルートレイヤー）で決まる。"),
        ("換算に使うのはルートレイヤー", "timeCodesPerSecond はルートレイヤーのメタデータが使われる（原典）。サブレイヤーの値ではない。"),
        ("補間は線形", "サンプル間の値は前後のサンプルから線形補間される。"),
        ("Get() はデフォルト時刻（補足）", "時刻なしの <code>Get()</code> はタイムサンプルを見ない。アニメーション値が欲しいなら時刻を渡す。"),
        ("タイムサンプル ≠ カーブ", "タイムサンプルは焼き込み向け。アニメーションカーブの代わりではない（原典）。"),
    ],
    quiz=[
        dict(d="Data Modeling", en="The root layer has timeCodesPerSecond = 24. How much real time after time code 0 does time code 48 represent?", ja="ルートレイヤーの timeCodesPerSecond が 24。タイムコード 48 は 0 から何秒後？", o=[["0.5 seconds", "0.5 秒"], ["24 seconds", "24 秒"], ["48 seconds", "48 秒"], ["2 seconds", "2 秒"]], a=3, x="48 ÷ 24 = 2 秒。原典の例そのものです。"),
        dict(d="Data Modeling", en="An attribute has time samples {1: 1.0, 60: 10.0}. What does Get(30.5) return by default?", ja="タイムサンプル {1: 1.0, 60: 10.0}。Get(30.5) は既定で何を返す？", o=[["5.5 (linearly interpolated)", "5.5（線形補間）"], ["1.0 (held from the previous sample)", "1.0（直前の値を保持）"], ["10.0 (next sample)", "10.0（次の値）"], ["None, because no sample exists at 30.5", "None（サンプルがない）"]], a=0, x="既定は線形補間。1 + (10−1)×(29.5/59) = 5.5（実行確認済み）。"),
        dict(d="Debugging and Troubleshooting", en="A Cube's size has only time samples authored. A script calls size.Get() with no time argument and gets the schema fallback instead of animated values. Why?", ja="size にはタイムサンプルだけ。時刻なしの Get() がフォールバックを返す。なぜ？", o=[["Time samples are ignored unless the stage is playing back", "再生中でないとタイムサンプルは無視される"], ["Time samples only work when stored in a sublayer", "サンプルはサブレイヤーにあるときだけ働く"], ["Get() with no time reads the default time code, not samples", "時刻なしの Get() はサンプルを読まない"], ["The stage has no endTimeCode, so samples are skipped", "endTimeCode がないのでサンプルが飛ばされる"]], a=2, x="補足（実行確認済み）。アニメーション値は Get(time) で取ります。"),
        dict(d="Pipeline Development", en="Which call sets the stage's timeline start metadata?", ja="ステージのタイムライン開始メタデータを設定する呼び出しは？", o=[["stage.SetTimeCodesPerSecond(1)", ""], ["stage.SetStartTimeCode(1)", ""], ["attr.Set(1, time=0)", ""], ["Usd.TimeCode.Default()", ""]], a=1, x="startTimeCode は SetStartTimeCode で書きます。"),
        dict(d="Data Exchange", en="According to Learn OpenUSD, time samples are well suited for which use?", ja="原典によると、タイムサンプルが向いている用途は？", o=[["Replacing editable animation curves inside DCC tools", "DCC 内の編集用アニメーションカーブの置き換え"], ["Storing shader networks that change per material", "マテリアルごとに変わるシェーダーネットワークの保存"], ["Defining unitless metadata that applies to a layer", "レイヤーに適用する単位なしメタデータの定義"], ["Baked per-frame animation for reproducible interchange", "交換用の、フレームごとの焼き込みアニメ"]], a=3, x="原典：good for interchange that is reproducible / not a replacement for animation curves。"),
    ],
    summary=[
        "タイムコード＝単位のない時間の点、タイムサンプル＝時刻ごとの値",
        "秒への換算はルートレイヤーの <code>timeCodesPerSecond</code>（24 なら 48 は 2 秒）",
        "<code>SetStartTimeCode</code> / <code>SetEndTimeCode</code> でタイムライン範囲",
        "<code>attr.Set(value, time)</code> で書き、<code>attr.Get(time)</code> は線形補間",
        "タイムサンプルは焼き込み・交換向け。カーブの代わりではない",
    ],
    new_terms="線形補間（Linear interpolation）／デフォルト時刻（Default time）／焼き込み（Baked）／保持（Held）",
    next="<p>第1部の5章目。次は <b>1-6 プリムとプロパティのパス</b>で、Sdf.Path を学びます。</p>",
)
