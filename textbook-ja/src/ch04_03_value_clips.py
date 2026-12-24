"""4-3 バリュークリップ（Value Clips）"""

BODY = r"""
<h3>何に困っていたのか</h3>
<p>水や煙のシミュレーションは、1フレームごとに結果を書き出すのがふつうです。1000フレームなら <code>sim.0001.usd</code> 〜 <code>sim.1000.usd</code> の1000ファイルになります。1ファイルにまとめないのは、データが巨大なことと、計算しながら順に書き出したいからです（この段落の背景は補足）。</p>
<p>この連番を1つのアニメーションとしてステージで再生したいとき、すぐ思いつく方法は2つあります。</p>
<ul>
<li><b>全部を1ファイルにまとめ直す</b>：巨大なファイルができ、作り直すたびに時間がかかる</li>
<li><b>サブレイヤーで全部重ねる</b>：サブレイヤー（3-1、詳しくは 5-2）は「複数のファイルを1つのステージに重ねる」道具なので、1000ファイルを subLayers に並べれば全部入りそうに見える</li>
</ul>
<p>ところが、サブレイヤーで重ねる方法はうまくいきません。理由は2つあります。</p>
<ol>
<li><b>アニメーションがつながらない</b>：値の解決（4-2）は、ある属性の時間サンプルを持つレイヤーのうち<b class="k">一番強い1枚のサンプルだけ</b>を使います。ほかのレイヤーのサンプルとは混ぜません。ですから1枚目のフレームしか再生されず、あとは最後の値で止まります</li>
<li><b>開くのが重い</b>：サブレイヤーはステージを開いた時点で全部読み込まれ、合成の対象になります。1000ファイルなら、まだ見ないフレームの分まで最初に全部開きます</li>
</ol>
<p>バリュークリップは、この2つを解決するための機能です。ファイルは連番のまま、<b>時刻に応じて担当のファイルに切り替えて</b>値を読みます。必要なファイルは<b>その時刻の値を読むときに初めて</b>開きます。</p>

<h3>「クリップ」という言葉</h3>
<p>動画編集の「クリップ」と同じ意味です。連番の1ファイルが、アニメーション全体から一部の時間を切り取った<b>クリップ</b>にあたり、USD ではこれを<b>クリップレイヤー（clip layer）</b>と呼びます。「バリュークリップ（Value Clips）」は、そのクリップを時間軸に並べて、つなげて再生する<b>機能の名前</b>です。</p>
<p>動画編集ソフトのタイムラインにクリップを並べるのと同じ考え方です。どの時刻にどのクリップを使うか、クリップのどの部分をどの速さで流すかを、表として書いておきます（このたとえは補足）。</p>

<h3>全体の流れ：1つの値を読むまで</h3>
<p>3つのクリップ <code>sim_1</code>（フレーム1〜2）、<code>sim_2</code>（3〜4）、<code>sim_3</code>（5〜6）で、<code>/World/Water</code> の <code>height</code> を動かす例です。</p>
<ol>
<li>ショットのプリム <code>/World/Water</code> に「1〜2は sim_1、3〜4は sim_2、5〜6は sim_3 を見て。読む場所は各ファイルの /Water」という<b>再生表</b>を書いておく。ステージを開いても、まだどのクリップも開かない</li>
<li><code>height.Get(3)</code> と聞かれる。プリム自身に height の時間サンプルや default が書かれていなければ、USD は再生表を見る</li>
<li>時刻3の担当は sim_2 だと分かる。必要なら、時刻3を sim_2 の中の時刻に置き換える（速さの変更や逆再生ができる）</li>
<li>このとき初めて sim_2 を開き、その中の <code>/Water.height</code> の値（30）を返す</li>
</ol>
<table>
<tr><th></th><th>サブレイヤーで3枚重ねる</th><th>バリュークリップ</th></tr>
<tr><td>ステージを開いた直後に開くファイル</td><td>3枚すべて</td><td>0枚</td></tr>
<tr><td>時刻1〜6の値</td><td>10, 20, 20, 20, 20, 20（最強の sim_1 だけ）</td><td>10, 20, 30, 40, 50, 60</td></tr>
</table>
<p class="small muted">usd-core で実行確認済み。クリップ側はマニフェストを指定した場合で、Get(1) で sim_1、Get(3) で sim_2、Get(6) で sim_3 が開いた。</p>

<h3>流れの各段と部品の名前</h3>
<p>上の流れに出てきたものに、USD の名前を当てはめます。</p>
<table>
<tr><th>流れの中の役割</th><th>USD での名前</th></tr>
<tr><td>連番の1ファイル（アニメの断片）</td><td><b>クリップレイヤー</b>。並び順を <code>assetPaths</code> に書く</td></tr>
<tr><td>各ファイルの中で読む場所（/Water）</td><td><code>primPath</code>。ステージ側のパスと違ってよいので、同じクリップで複数のプリムを動かせる</td></tr>
<tr><td>どの時刻にどのクリップを使うか</td><td><code>active</code>：(ステージ時刻, クリップ番号) の組</td></tr>
<tr><td>ステージの時刻をクリップ内の時刻に置き換える</td><td><code>times</code>：(ステージ時刻, クリップ時刻) の組。省略すると同じ時刻のまま</td></tr>
<tr><td>どの属性をクリップから読むかの目次</td><td><b>マニフェスト（manifest）</b>。これがあるので、全ファイルを開かなくても「height はクリップから来る」と分かる</td></tr>
<tr><td>上の全部をまとめた再生表</td><td><b>クリップセット（clip set）</b>。プリムの <code>clips</code> メタデータに名前つきで入る。1プリムに複数持てて、Python API は名前を省くと <code>default</code> を使う</td></tr>
</table>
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
<p>マニフェストを省くと、USD は目次を作るために<b>クリップを開いて調べます</b>。必要なときだけ開く利点を活かすなら、マニフェストを用意しておきます（下の「マニフェスト」）。</p>
<p>クリップは<b>値の解決</b>の中で使われ、ステージ上に<b>すでに定義されている属性</b>（書かれた宣言かスキーマ）に、アニメーションの値を渡すだけです。クリップのレイヤーからは、<b class="k">プリムの構造・メタデータ・default 値は持ち込まれません</b>。</p>

<h3>なぜ、同じ場所の default や時間サンプルがクリップに勝つのか</h3>
<p>原典の決まりでは、同じ場所での値の解決は「時間サンプル → スプライン → default → クリップ」の順です。ですから、プリムに直接書いた値がクリップより優先されます（実行確認済み：同じプリムに default 99 を書くと Get(3) は 99。default の代わりに時間サンプルを1つだけ書くと、全時刻がその値になり、クリップはすべて隠れた）。</p>
<p><b>理由の考え方（補足：原典に理由の説明はなく、本書の解釈です）</b>：クリップは、外のプログラムが書き出した大量のキャッシュです。一方、プリムに直接書いた値は、そのショットで人が「ここはこの値にしたい」と決めた意見です。キャッシュを作り直さずに手元の1行で上書きできるよう、直接書いた値を強くしておくのが自然です。これは LIVERPS でローカルが一番強いのと同じ考え方です（3-2）。逆に言えば、クリップを効かせたい属性には、同じプリムで default や時間サンプルを書かないようにします。</p>

<h3>明示的なクリップセットの項目</h3>
<p>ここからは、上の流れの「再生表」を実際に書くときの細かい決まりです。まず、再生表に書く項目の一覧です。最初の3つがないと、USD はどのファイルのどこをいつ読めばよいか決められないので、クリップは何も返しません。</p>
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
<p>マニフェストは「どの属性をクリップから読むか」の目次です。目次がないと、USD は全クリップを開いて中身を調べて目次を作るので、「必要なときだけ開く」利点が薄れます。</p>
<ul>
<li>省略すると USD がクリップを開いて調べて生成する。大量のクリップでは <code>Usd.ClipsAPI.GenerateClipManifest()</code> か <b><code>usdstitchclips</code></b> で事前に作って保存すると実行時の手間を省ける</li>
<li>書かれたマニフェストは<b class="k">どの属性がクリップの値を受け取れるかを決める</b>。クリップにサンプルがあっても、マニフェストに宣言がない属性は受け取れない。宣言は <code>double size</code> だけで十分（サンプルの複製は不要）</li>
</ul>

<h3>times による時間の写像（リタイム）</h3>
<p>流れの3番目「ステージの時刻をクリップの中の時刻に置き換える」を決めるのが times です。動画編集で、クリップの再生速度を変えたり、静止させたり、逆再生したりするのと同じことができます。2つの組の間は直線でつながれます。</p>
<table>
<tr><th>times</th><th>効果</th></tr>
<tr><td><code>[(0, 0), (24, 24)]</code></td><td>そのままの速さ</td></tr>
<tr><td><code>[(0, 0), (48, 24)]</code></td><td>24フレームを48フレームに引き伸ばす（半速）</td></tr>
<tr><td><code>[(0, 0), (12, 0), (36, 24)]</code></td><td>12フレーム止めてから再生</td></tr>
<tr><td><code>[(0, 24), (24, 0)]</code></td><td>逆再生</td></tr>
</table>

<h3>テンプレートクリップ</h3>
<p>1000ファイルの連番を、assetPaths と active に1000行ずつ書くのは大変です。ファイル名が規則どおりの連番なら、「名前のパターン・開始・終了・間隔」の4つを書くだけで、USD が再生表を自動で作ってくれます。</p>
<p>連番ファイルなら、パターン・開始・終了・ストライドから assetPaths とタイミングを導けます。<code>#</code> は最小の桁数（<code>cache.###.usda</code> → <code>cache.001.usda</code>）。テンプレートの写像は恒等なので、独自の times（ホールドやループ）が必要なら明示的な形式を使います。どちらの形式もレイヤーオフセットでずらし・伸縮できます。<b>両方書かれていたら明示的な形式が優先</b>されます。</p>
<pre class="code"><code>api.SetClipTemplateAssetPath("./cache.###.usda")  <span class="cm"># 連番のパターン</span>
api.SetClipTemplateStartTime(1)    <span class="cm"># 開始</span>
api.SetClipTemplateEndTime(10)     <span class="cm"># 終了</span>
api.SetClipTemplateStride(1)       <span class="cm"># 間隔</span>
api.SetClipPrimPath("/Cache")      <span class="cm"># 読むプリム</span></code></pre>

<h3>トラブルシューティング</h3>
<p>クリップの値が出ないときは、上の流れのどの段で止まっているかを考えると原因を絞れます。再生表の必須項目、目次（マニフェスト）、ステージ側の属性の宣言、クリップの中の読む場所、の順に確かめます。</p>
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
        "連番のキャッシュをサブレイヤーで重ねても、なぜうまくいかないのか",
        "バリュークリップ＝時刻に応じて担当のファイルに切り替えて値を読む機能",
        "1つの値を読むまでの流れと、クリップレイヤー・マニフェスト・クリップセットの役割",
        "同じ場所の default や時間サンプルがクリップに勝つ理由",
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
        "連番キャッシュはサブレイヤーで重ねるとつながらず（最強の1枚のサンプルだけ）、全部開いてしまう",
        "バリュークリップ＝時刻ごとに担当のクリップを選び、そのとき初めて開いて値を読む",
        "再生表＝クリップセット（clips 辞書）、目次＝マニフェスト、断片＝クリップレイヤー",
        "必須は assetPaths / primPath / active。times でリタイム",
        "クリップは属性・構造・default を作らない。default はクリップに勝つ",
        "連番はテンプレート、独自タイミングは明示形式（両方なら明示が優先）",
    ],
    new_terms="クリップセット（Clip set）／マニフェスト（Manifest）／テンプレートクリップ（Template clips）／リタイム（Retiming）",
    next="<p>第4部の3章目。次は <b>4-4 スプラインアニメーション（Spline Animation）</b>です。</p>",
)
