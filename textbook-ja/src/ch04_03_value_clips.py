"""4-3 バリュークリップ（Value Clips）"""

BODY = r"""
<h3>バリュークリップとは</h3>
<p>バリュークリップ（Value Clips）は、<b>外部のレイヤーの並び</b>から、属性の<b>時間サンプルの値を組み立てる</b>しくみです。シミュレーションのキャッシュのように、ファイルごとにアニメーションの一部しか入っていない<b>大きなアニメーションデータ</b>に向いています。</p>
<ul>
<li>クリップのレイヤーは<b class="k">値が必要になったときに開かれる</b>。すべてのキャッシュファイルをレイヤースタックに入れて合成で処理しなくて済む</li>
<li>サブレイヤーを並べるだけでは<b>サンプルはつながらない</b>：その属性の時間サンプルを持つ最も強いレイヤーだけがアニメーションを与える</li>
</ul>

<h3>しくみ</h3>
<p>バリュークリップは<b>値の解決</b>に参加し、ステージ上に<b>すでに定義されている属性</b>（書かれた宣言またはスキーマ）にアニメーションの値を与えます。クリップのレイヤーは<b class="k">プリムの構造・メタデータ・default 値を持ち込まない</b>。値の解決の順は「時間サンプル → スプライン → default → クリップ」なので、<b>同じ場所の default はクリップに勝ちます</b>。</p>

<figure class="diagram">
<svg viewBox="0 0 340 170" role="img" aria-label="クリップセット、マニフェスト、クリップレイヤー">
 <g font-size="11">
  <rect x="10" y="10" width="150" height="94" rx="8" fill="#f3f0ff" stroke="#7048e8"/>
  <text x="85" y="28" text-anchor="middle" font-weight="700" fill="#1d2330">クリップセット</text>
  <text x="85" y="44" text-anchor="middle" fill="#5b6475" font-size="10">プリムの clips メタデータ</text>
  <text x="20" y="62" fill="#1d2330" font-family="monospace" font-size="10">assetPaths ★</text>
  <text x="20" y="76" fill="#1d2330" font-family="monospace" font-size="10">primPath ★</text>
  <text x="20" y="90" fill="#1d2330" font-family="monospace" font-size="10">active ★  times</text>
  <rect x="190" y="10" width="140" height="44" rx="8" fill="#fff4e6" stroke="#e8590c"/>
  <text x="260" y="28" text-anchor="middle" font-weight="700" fill="#1d2330">マニフェスト</text>
  <text x="260" y="44" text-anchor="middle" fill="#5b6475" font-size="10">アニメする属性の宣言</text>
  <g fill="#ebfbee" stroke="#76b900">
   <rect x="190" y="66" width="44" height="38" rx="5"/><rect x="238" y="66" width="44" height="38" rx="5"/><rect x="286" y="66" width="44" height="38" rx="5"/></g>
  <text x="212" y="89" text-anchor="middle" fill="#1d2330" font-size="9.5">clip_a</text><text x="260" y="89" text-anchor="middle" fill="#1d2330" font-size="9.5">clip_b</text><text x="308" y="89" text-anchor="middle" fill="#1d2330" font-size="9.5">clip_c</text>
  <path d="M160 40 H188 M160 85 H188" stroke="#7048e8" stroke-width="1.5"/>
  <rect x="10" y="118" width="320" height="44" rx="8" fill="#f8f9fa" stroke="#adb5bd"/>
  <text x="170" y="136" text-anchor="middle" fill="#1d2330">ステージ時刻 → active でクリップを選ぶ</text>
  <text x="170" y="153" text-anchor="middle" fill="#1d2330">→ times でクリップ内の時刻に写像（線形補間）</text>
 </g>
</svg>
<figcaption>図1　バリュークリップの3つの部品（★は明示的なクリップセットの必須項目）</figcaption>
</figure>
<ul>
<li><b>クリップレイヤー</b>：アニメーションのデータ。読む場所は共通のプリムパス（primPath）で指定。ステージ側のプリムパスと違ってよいので、<b>同じクリップで複数のプリム</b>を動かせる</li>
<li><b>マニフェスト（manifest）</b>：クリップでアニメーションする属性を宣言。すべてのクリップファイルを調べなくても、属性がクリップの値を受け取れるか判断できる</li>
<li><b>クリップセット（clip set）</b>：プリムのメタデータ。クリップレイヤー・タイミング・マニフェストを指定。<code>clips</code> 辞書にセット名ごとに入る。1プリムに複数可。Python API は名前を省くと <code>default</code> を使う</li>
</ul>

<h3>明示的なクリップセットの項目</h3>
<table>
<tr><th>項目</th><th>必須</th><th>役割</th></tr>
<tr><td><code>assetPaths</code></td><td>✓</td><td>クリップレイヤーの順序つきリスト</td></tr>
<tr><td><code>primPath</code></td><td>✓</td><td>クリップ内で読むプリムパス</td></tr>
<tr><td><code>active</code></td><td>✓</td><td>(ステージ時刻, クリップ番号) の組：いつどのクリップを使うか</td></tr>
<tr><td><code>times</code></td><td></td><td>(ステージ時刻, クリップ時刻) の組で時間を写像。省略すると恒等</td></tr>
<tr><td><code>manifestAssetPath</code></td><td></td><td>マニフェストのパス。省略するとメモリ上で生成</td></tr>
</table>
<p>API ではそれぞれ <code>Clip</code> が付きます（<code>SetClipAssetPaths()</code> など）。</p>

<h3>マニフェスト</h3>
<ul>
<li>省略すると USD がクリップを開いて調べて生成する。大量のクリップでは <code>Usd.ClipsAPI.GenerateClipManifest()</code> か <b><code>usdstitchclips</code></b> で事前に作って保存すると実行時の手間を省ける</li>
<li>書かれたマニフェストは<b class="k">どの属性がクリップの値を受け取れるかを決める</b>。クリップにサンプルがあっても、マニフェストに宣言がない属性は受け取れない。宣言は <code>double size</code> だけで十分（サンプルの複製は不要）</li>
</ul>

<h3>times による時間の写像（リタイム）</h3>
<table>
<tr><th>times</th><th>効果</th></tr>
<tr><td><code>[(0, 0), (24, 24)]</code></td><td>そのままの速さ</td></tr>
<tr><td><code>[(0, 0), (48, 24)]</code></td><td>24フレームを48フレームに引き伸ばす（半速）</td></tr>
<tr><td><code>[(0, 0), (12, 0), (36, 24)]</code></td><td>12フレーム止めてから再生</td></tr>
<tr><td><code>[(0, 24), (24, 0)]</code></td><td>逆再生</td></tr>
</table>

<h3>テンプレートクリップ</h3>
<p>連番ファイルなら、パターン・開始・終了・ストライドから assetPaths とタイミングを導けます。<code>#</code> は最小の桁数（<code>cache.###.usda</code> → <code>cache.001.usda</code>）。テンプレートの写像は恒等なので、独自の times（ホールドやループ）が必要なら明示的な形式を使います。どちらの形式もレイヤーオフセットでずらし・伸縮できます。<b>両方書かれていたら明示的な形式が優先</b>されます。</p>
<pre class="code"><code>api.SetClipTemplateAssetPath("./cache.###.usda")  <span class="cm"># 連番のパターン</span>
api.SetClipTemplateStartTime(1)    <span class="cm"># 開始</span>
api.SetClipTemplateEndTime(10)     <span class="cm"># 終了</span>
api.SetClipTemplateStride(1)       <span class="cm"># 間隔</span>
api.SetClipPrimPath("/Cache")      <span class="cm"># 読むプリム</span></code></pre>

<h3>トラブルシューティング</h3>
<table>
<tr><th>状況</th><th>結果と対処</th></tr>
<tr><td>assetPaths・primPath・active のどれかがない</td><td>クリップセットは値を出さない。3つとも書く</td></tr>
<tr><td>マニフェストに属性がない</td><td>その属性は受け取れない。宣言を足すか再生成</td></tr>
<tr><td>ステージに属性が定義されていない</td><td>クリップは属性を作らない。宣言するかスキーマを使う</td></tr>
<tr><td>属性の型がクリップと違う</td><td>補間が失敗することがある。型を合わせる</td></tr>
<tr><td>primPath がクリップのデータと合わない</td><td>期待した値が出ない。クリップ内のパスを確認</td></tr>
<tr><td>assetPaths のファイルがない</td><td>警告が出る。パスとアセット解決を確認</td></tr>
</table>
<div class="box warn"><span class="lbl">注意</span>原典によると usd-core 25.11 では、必須項目の欠落や空のマニフェストで<b>警告が出なかった</b>。診断メッセージだけでなく、解決された値も確認すること。</div>
"""

SETUP = '''
from pxr import Usd, Sdf

def make_clip(name, samples):
    """/Clip.size の時間サンプルを持つクリップレイヤーを1つ作る"""
    layer = Sdf.Layer.CreateNew(name)
    stage = Usd.Stage.Open(layer)
    attr = stage.DefinePrim("/Clip").CreateAttribute("size", Sdf.ValueTypeNames.Double)
    for t, v in samples.items():
        attr.Set(v, t)
    layer.Save()

make_clip("clip_a.usda", {0: 0.0, 1: 1.0})
make_clip("clip_b.usda", {0: 10.0, 1: 11.0})
'''

CH = dict(
    id="4-3", part=4, title="バリュークリップ", title_en="Value Clips",
    domains=["agg", "pipe", "dbg"],
    sources=[("Value Clips", "beyond-basics/value-clips.html")],
    learn=[
        "バリュークリップ＝外部レイヤーの並びから時間サンプルを組み立てる",
        "クリップレイヤー・マニフェスト・クリップセットの役割",
        "必須項目 assetPaths / primPath / active と、times によるリタイム",
        "テンプレートクリップと明示的なクリップの使い分け",
        "値が出ないときのトラブルシューティング",
    ],
    body=BODY,
    examples=[
        dict(title="例1：動くクリップセット", run=True, py=SETUP + '''
stage = Usd.Stage.CreateNew("root.usda")
thing = stage.DefinePrim("/World/Thing", "Xform")
# ステージ側で属性を宣言（クリップは属性を作らない）
size = thing.CreateAttribute("size", Sdf.ValueTypeNames.Double)

api = Usd.ClipsAPI(thing)
api.SetClipAssetPaths([Sdf.AssetPath("./clip_a.usda"), Sdf.AssetPath("./clip_b.usda")])
api.SetClipPrimPath("/Clip")
api.SetClipActive([(0, 0), (2, 1)])           # t<2 は clip_a、t>=2 は clip_b
api.SetClipTimes([(0, 0), (1, 1), (2, 0), (3, 1)])

print("time samples:", size.GetTimeSamples())
print("values:", {t: size.Get(t) for t in [0, 0.5, 1, 2, 2.5, 3]})
stage.Save()
''', usda_title="root.usda", usda='''
def Xform "Thing" (
    # クリップセットはプリムのメタデータ
    clips = {
        # セット名（Python の既定は default）
        dictionary default = {
            # (ステージ時刻, クリップ番号)
            double2[] active = [(0, 0), (2, 1)]
            # クリップレイヤーの並び
            asset[] assetPaths = [@./clip_a.usda@, @./clip_b.usda@]
            # クリップ内で読むプリム
            string primPath = "/Clip"
            # (ステージ時刻, クリップ時刻)
            double2[] times = [(0, 0), (1, 1), (2, 0), (3, 1)]
        }
    }
)
{
    # 値はクリップから来る
    custom double size
}
'''),
        dict(title="例2：同じクリップをリタイムして使い回す", run=True, py='''
from pxr import Gf, Usd, UsdGeom, Sdf

# クリップ：自分の 0..24 フレームで x=0 → 6
slide = Sdf.Layer.CreateNew("slide.usda")
s = Usd.Stage.Open(slide)
op = UsdGeom.Xformable(s.DefinePrim("/Clip", "Xform")).AddTranslateOp()
op.Set(Gf.Vec3d(0, 0, 0), 0)
op.Set(Gf.Vec3d(6, 0, 0), 24)
slide.Save()

stage = Usd.Stage.CreateNew("offsets.usda")
def clipped_cube(name, times):
    cube = UsdGeom.Cube.Define(stage, f"/World/{name}")
    UsdGeom.Xformable(cube).AddTranslateOp()   # クリップで動かす属性
    api = Usd.ClipsAPI(cube.GetPrim())
    api.SetClipAssetPaths([Sdf.AssetPath("./slide.usda")])
    api.SetClipPrimPath("/Clip")
    api.SetClipActive([(0, 0)])
    api.SetClipTimes(times)
    return cube.GetPrim().GetAttribute("xformOp:translate")

full = clipped_cube("FullSpeed", [(0, 0), (24, 24)])
half = clipped_cube("HalfSpeed", [(0, 0), (48, 24)])
delayed = clipped_cube("Delayed", [(0, 0), (12, 0), (36, 24)])
print("frame  Full  Half  Delayed")
for f in (0, 12, 24, 36, 48):
    print(f"{f:5} {full.Get(f)[0]:5.2f} {half.Get(f)[0]:5.2f} {delayed.Get(f)[0]:5.2f}")
'''),
        dict(title="例3：マニフェストで属性を選ぶ／必須項目の欠落", run=True, py=SETUP + '''
good = Sdf.Layer.CreateNew("manifest_good.usda")
mstage = Usd.Stage.Open(good)  # 変数に保持（すぐ消えるとプリムが無効に）
mstage.OverridePrim("/Clip").CreateAttribute("size", Sdf.ValueTypeNames.Double)
good.Save()
Sdf.Layer.CreateNew("manifest_empty.usda").Save()

def build(manifest=None, omit=None):
    stage = Usd.Stage.CreateNew(f"root_{manifest}_{omit}.usda")
    prim = stage.DefinePrim("/World/Thing", "Xform")
    prim.CreateAttribute("size", Sdf.ValueTypeNames.Double)
    api = Usd.ClipsAPI(prim)
    if omit != "assetPaths":
        api.SetClipAssetPaths([Sdf.AssetPath("./clip_a.usda"), Sdf.AssetPath("./clip_b.usda")])
    if omit != "primPath":
        api.SetClipPrimPath("/Clip")
    if omit != "active":
        api.SetClipActive([(0, 0), (2, 1)])
    if manifest:
        api.SetClipManifestAssetPath(Sdf.AssetPath("./" + manifest))
    return stage

for m in (None, "manifest_good.usda", "manifest_empty.usda"):
    st = build(manifest=m)
    a = st.GetAttributeAtPath("/World/Thing.size")
    print(f"manifest={str(m):20} samples={a.GetTimeSamples()} Get(0)={a.Get(0)}")
for omit in ("assetPaths", "primPath", "active"):
    st = build(omit=omit)
    a = st.GetAttributeAtPath("/World/Thing.size")
    print(f"omit {omit:10} samples={a.GetTimeSamples()} Get(0)={a.Get(0)}")
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>Usd.ClipsAPI(prim)</code></td><td>クリップセットを設定する API</td></tr>
<tr><td><code>SetClipAssetPaths</code> / <code>SetClipPrimPath</code> / <code>SetClipActive</code></td><td>必須の3項目</td></tr>
<tr><td><code>SetClipTimes</code></td><td>リタイム（省略で恒等）</td></tr>
<tr><td><code>SetClipManifestAssetPath</code></td><td>マニフェスト指定</td></tr>
<tr><td><code>GenerateClipManifest</code> / <code>usdstitchclips</code></td><td>マニフェストを事前生成</td></tr>
<tr><td><code>SetClipTemplateAssetPath</code> ほか</td><td>テンプレートクリップ</td></tr>
<tr><td><code>api.GetClips()</code></td><td>clips 辞書を読む</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="raw", title="🎞️ times でリタイム", desc="同じクリップ（クリップ時刻 0→24 で x=0→6）を、times の設定を変えて再生します。",
             html="""<div class="chips" id="vcM"><button type="button" data-v="0">等速</button><button type="button" data-v="1">半速</button><button type="button" data-v="2">12F 待ち</button><button type="button" data-v="3">逆再生</button></div>
<input type="range" id="vcT" min="0" max="48" value="12" style="width:100%" aria-label="ステージ時刻">
<svg viewBox="0 0 300 40" width="100%" id="vcS" role="img" aria-label="位置"></svg><div class="log" id="vcO"></div>""",
             js="""{const M=[[[0,0],[24,24]],[[0,0],[48,24]],[[0,0],[12,0],[36,24]],[[0,24],[24,0]]];let m=0;const T=document.getElementById('vcT'),S=document.getElementById('vcS'),O=document.getElementById('vcO');
const map=(p,t)=>{if(t<=p[0][0])return p[0][1];for(let i=0;i<p.length-1;i++){const[a,b]=p[i],[c,d]=p[i+1];if(t<=c)return b+(d-b)*(t-a)/(c-a)}return p[p.length-1][1]};
const d=()=>{document.querySelectorAll('#vcM button').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.v===m));const t=+T.value,ct=map(M[m],t),x=6*Math.min(Math.max(ct,0),24)/24;
S.innerHTML='<line x1="20" y1="30" x2="280" y2="30" stroke="#adb5bd"/><rect x="'+(20+x/6*240)+'" y="8" width="20" height="20" rx="3" fill="#76b900"/>';
O.innerHTML='times = '+JSON.stringify(M[m]).replace(/\\],\\[/g,'), (').replace('[[','[(').replace(']]',')]')+'<br>ステージ時刻 <b>'+t+'</b> → クリップ時刻 <b>'+ct.toFixed(1)+'</b> → x = <b>'+x.toFixed(2)+'</b>'};
document.getElementById('vcM').addEventListener('click',e=>{const b=e.target.closest('button');if(b){m=+b.dataset.v;d()}});T.addEventListener('input',d);d();}"""),
    ],
    cards=[
        ["Value Clips", "バリュークリップ", "外部レイヤーの並びから時間サンプルを組み立てる。"],
        ["Clip set", "クリップセット", "プリムの clips 辞書。レイヤー・タイミング・マニフェスト。"],
        ["Manifest", "マニフェスト", "クリップの値を受け取れる属性の宣言。"],
        ["assetPaths", "assetPaths", "クリップレイヤーの順序つきリスト（必須）。"],
        ["active", "active", "(ステージ時刻, クリップ番号)。いつどのクリップか（必須）。"],
        ["times", "times", "(ステージ時刻, クリップ時刻)。リタイム。省略で恒等。"],
        ["Template clips", "テンプレートクリップ", "連番パターン＋開始・終了・ストライド。"],
        ["usdstitchclips", "usdstitchclips", "クリップ／マニフェストを作るコマンドラインツール。"],
    ],
    traps=[
        ("クリップは属性を作らない", "プリム構造・メタデータ・default 値は持ち込まない。属性はステージ側で宣言かスキーマで定義。"),
        ("default はクリップに勝つ", "同じ場所に default 値があるとクリップの値は使われない。"),
        ("サブレイヤーではつながらない", "サブレイヤーを並べても、最強レイヤーの時間サンプルだけが使われる。"),
        ("マニフェストは許可リスト", "書かれたマニフェストに宣言がない属性は、クリップにサンプルがあっても受け取れない。"),
        ("必須は3つ", "assetPaths / primPath / active。times と manifestAssetPath は任意。"),
        ("明示とテンプレートの両方", "両方あれば明示的な形式が優先。"),
        ("警告なしで失敗", "欠落や空のマニフェストでも警告が出ないことがある。値を確認する。"),
    ],
    quiz=[
        dict(d="Content Aggregation", en="Why use value clips instead of sublayering many cache files?", ja="キャッシュファイルを多数サブレイヤーする代わりにバリュークリップを使う理由は？", o=[["Sublayers cannot hold time samples at all", "サブレイヤーは時間サンプルを持てない"], ["Clip files are binary only, so they load much faster", "クリップはバイナリ限定なので読み込みがずっと速い"], ["Clips stitch samples across files; sublayers don't", "クリップはファイルをまたいでサンプルをつなぐ"], ["Sublayers are deprecated for animation data", "アニメ用途のサブレイヤーは非推奨"]], a=2, x="Using sublayers alone also does not join the samples."),
        dict(d="Pipeline Development", en="Which three fields are required for an explicit clip set?", ja="明示的なクリップセットの必須3項目は？", o=[["assetPaths, primPath, active", ""], ["assetPaths, times, manifestAssetPath", ""], ["primPath, times, active", ""], ["templateAssetPath, stride, active", ""]], a=0, x="times と manifestAssetPath は任意。"),
        dict(d="Debugging and Troubleshooting", en="Clip files contain samples for 'size', but the authored manifest declares nothing. What does the stage return for size?", ja="クリップに size のサンプルがあるが、マニフェストは空。size は？", o=[["The clip samples, read directly from files", "ファイルから直接読んだクリップのサンプル"], ["No clip values; Get() returns None", "クリップの値は来ず、Get() は None"], ["An error is raised about the manifest", "マニフェストのエラーが出る"], ["Zero for every time code queried", "どの時刻でも 0"]], a=1, x="例3：empty manifest で samples=[]、Get(0)=None。"),
        dict(d="Content Aggregation", en="times = [(0, 0), (48, 24)] does what?", ja="times = [(0,0),(48,24)] の効果は？", o=[["Plays the clip in reverse order", "クリップを逆順に再生する"], ["Holds the first clip frame for 24 frames", "クリップの最初のフレームを24フレーム止める"], ["Plays the clip at twice the speed", "クリップを倍速で再生する"], ["Stretches 24 clip frames over 48 frames", "クリップの24フレームを48フレームに伸ばす"]], a=3, x="半速。"),
        dict(d="Composition", en="A default value is authored at the same location as a clip set for an attribute. Which wins?", ja="同じ場所に default 値とクリップセット。勝つのは？", o=[["The default value", "default 値"], ["Clip values", "クリップの値"], ["Whichever was authored last", "後に書いた方"], ["They are blended", "両方が混ざる"]], a=0, x="時間サンプル → スプライン → default → クリップ。"),
        dict(d="Debugging and Troubleshooting", en="Clips are set up but the target attribute does not exist on the composed stage. What happens?", ja="クリップは設定済みだが、ステージ上に対象の属性がない。どうなる？", o=[["The clips create the attribute automatically", "クリップが属性を自動で作ってくれる"], ["The manifest creates it on the stage", "マニフェストがステージに作る"], ["usdview creates it when the stage opens", "usdview が開くときに作る"], ["Nothing appears; clips never create attributes", "何も現れない（属性は作られない）"]], a=3, x="Clip layers do not introduce prim structure, metadata, or default values."),
        dict(d="Pipeline Development", en="Which tool can pre-generate clips and manifests to avoid runtime inspection of every clip file?", ja="全クリップの実行時検査を避けるため、クリップ・マニフェストを事前生成するツールは？", o=[["usdcat", "usdcat"], ["usdresolve", "usdresolve"], ["usdstitchclips", "usdstitchclips"], ["usdrecord", "usdrecord"]], a=2, x="または Usd.ClipsAPI.GenerateClipManifest()。"),
        dict(d="Content Aggregation", en="Both template and explicit clip metadata are authored. Which is used?", ja="テンプレートと明示的なクリップ情報の両方がある。使われるのは？", o=[["Template", "テンプレート"], ["Explicit", "明示的"], ["Neither (error)", "どちらも使わない"], ["The one in the stronger layer only", "強い方のレイヤー"]], a=1, x="If you author both, OpenUSD prefers the explicit form."),
        dict(d="Content Aggregation", en="Why can one clip set's primPath differ from the target prim path on the stage?", ja="primPath がステージ側のプリムパスと違ってよいのはなぜ便利？", o=[["So one clip's data can drive many prims", "1つのクリップで複数プリムを動かす"], ["Because it greatly speeds up file I/O", "ファイル I/O が大きく速くなるから"], ["Because it hides the target prim", "ターゲットのプリムを隠しておくため"], ["Because template clips require it", "テンプレートクリップに必須だから"]], a=0, x="例2：3つのキューブが同じ slide.usda を使う。"),
    ],
    summary=[
        "バリュークリップ＝外部レイヤーの並びから時間サンプルを組み立てる（必要時に開く）",
        "クリップレイヤー・マニフェスト・クリップセット（clips 辞書）",
        "必須は assetPaths / primPath / active。times でリタイム",
        "クリップは属性・構造・default を作らない。default はクリップに勝つ",
        "連番はテンプレート、独自タイミングは明示形式（両方なら明示が優先）",
    ],
    new_terms="クリップセット（Clip set）／マニフェスト（Manifest）／テンプレートクリップ（Template clips）／リタイム（Retiming）",
    next="<p>第4部の3章目。次は <b>4-4 スプラインアニメーション（Spline Animation）</b>です。</p>",
)
