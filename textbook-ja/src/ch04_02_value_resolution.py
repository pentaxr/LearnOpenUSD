"""4-2 値の解決（Value Resolution）"""

BODY = r"""
<h3>何に困っていたのか</h3>
<p>USD では、1つのアトリビュートに値の候補がいくつもあります。複数のレイヤーやアークから届いた意見に加えて、時間サンプル・スプライン・default 値・バリュークリップ・スキーマの初期値もあります。「今のフレームで、この属性はいくつ？」と聞いたとき、どれを使うかの決まりがないと、アプリごとに答えが変わってしまいます。値の解決は、その答えを1つに決める決まりです（何が「値」かは下の質疑応答コラムも参照）。</p>
<h3>全体の流れ：attr.Get(t) が値を返すまで</h3>
<ol>
<li><b>合成</b>（ステージを開いたときに済んでいる）が、そのプリムに意見を書いた場所を強い順に並べたリストを作る</li>
<li><code>Get(t)</code> が呼ばれると、<b>値の解決</b>がそのリストを強い順に見ていく</li>
<li>各場所で、時間サンプル → スプライン → default → バリュークリップの順に調べ、<b>時刻 t の値を出せる最初のもの</b>を使う。サンプルの間なら補間する</li>
<li>どこにも値がなければ、スキーマのフォールバック値を返す</li>
</ol>
<p>合成の結果は覚えておかれますが、値の解決の結果は覚えておかれず、Get() のたびに計算されます（下の表と質疑応答コラム）。</p>

<h3>値の解決とは</h3>
<p>値の解決（Value Resolution）は、プロパティやメタデータについて<b>情報を持つすべてのソース</b>を見て、<b class="k">最終的な値</b>を決める処理です。たくさんのデータを組み合わせますが、<b>合成（Composition）とは別のもの</b>です。</p>
<p>アニメーションする属性は<b>時間サンプル</b>か<b>アニメーションスプライン（Animation Spline）</b>で動かせます。どちらも、指定したタイムコードで評価され、レイヤーオフセット（Layer Offset）による時間の写像や <code>timeCodesPerSecond</code> の違いの調整も含まれます。</p>

<h3>合成と値の解決の違い</h3>
<table>
<tr><th></th><th>合成</th><th>値の解決</th></tr>
<tr><td>キャッシュ</td><td><b>される</b>：ステージを開くとプリム単位のインデックス（Index）を作る</td><td><b>されない</b>：最終値は事前計算しない（速く、メモリも少ない）</td></tr>
<tr><td>ルールの違い</td><td><b>合成アークごと</b>に異なる</td><td><b>データの型ごと</b>に異なる</td></tr>
<tr><td>役割</td><td>データの出どころを調べ、強い順のソース一覧を作る</td><td>その一覧（強い→弱い）を型に応じて組み合わせる</td></tr>
</table>
<div class="box tip"><span class="lbl">ヒント</span>同じ属性を何度も読むなら <code>Usd.AttributeQuery</code> で自分でキャッシュできます。</div>

<h3>データの型ごとのルール</h3>
<ul>
<li><b>メタデータ</b>：ほとんどは<b class="k">最も強いオピニオンが勝つ</b>。ただしプリムの指定子や属性の typeName などは特別なルール。<b>辞書（customData など）は要素ごとに合成</b>：あるレイヤーに keyOne、別のレイヤーに keyTwo があれば、結果は両方を持つ</li>
<li><b>リレーションシップ</b>：複数のターゲットを持てるので、最強を選ぶのではなく、すべてのオピニオンを<b>リスト編集（list ops）</b>のルールで<b>まとめる</b></li>
<li><b>属性</b>：同じ場所（location）に複数の種類が書かれていたら、下の順に調べ、<b>要求したタイムコードで値を持つ最初のもの</b>を使う</li>
</ul>
<figure class="diagram">
<svg viewBox="0 0 340 120" role="img" aria-label="属性の値を調べる順">
 <g font-size="11.5">
  <rect x="10" y="8" width="75" height="44" rx="8" fill="#ebfbee" stroke="#76b900" stroke-width="2"/><text x="47" y="28" text-anchor="middle" font-weight="700" fill="#1d2330">① 時間</text><text x="47" y="44" text-anchor="middle" fill="#1d2330">サンプル</text>
  <rect x="93" y="8" width="75" height="44" rx="8" fill="#e7f5ff" stroke="#1c7ed6"/><text x="130" y="28" text-anchor="middle" font-weight="700" fill="#1d2330">② スプ</text><text x="130" y="44" text-anchor="middle" fill="#1d2330">ライン</text>
  <rect x="176" y="8" width="75" height="44" rx="8" fill="#fff4e6" stroke="#e8590c"/><text x="213" y="28" text-anchor="middle" font-weight="700" fill="#1d2330">③ default</text><text x="213" y="44" text-anchor="middle" fill="#1d2330">値</text>
  <rect x="259" y="8" width="75" height="44" rx="8" fill="#f3f0ff" stroke="#7048e8"/><text x="296" y="28" text-anchor="middle" font-weight="700" fill="#1d2330">④ バリュー</text><text x="296" y="44" text-anchor="middle" fill="#1d2330">クリップ</text>
  <text x="170" y="76" text-anchor="middle" fill="#1d2330">同じ場所に複数あれば、左から順に最初に値があるもの</text>
  <text x="170" y="96" text-anchor="middle" fill="#e8590c">時間サンプルを書くとスプラインは完全に隠れる</text>
  <text x="170" y="113" text-anchor="middle" fill="#7048e8">同じ場所の default はバリュークリップより優先</text>
 </g>
</svg>
<figcaption>図1　属性の値ソースの順序（どれもなければスキーマのフォールバック値）</figcaption>
</figure>
<p>アニメーションのデータ（クリップ・時間サンプル・スプライン）の解決では、レイヤーオフセットのような<b>時間のスケールとオフセット</b>や、サンプルの間の<b>補間</b>も考慮されます。</p>

<h3>Default と EarliestTime</h3>
<ul>
<li><code>attr.Get()</code> は <code>Get(Usd.TimeCode.Default())</code> と同じ。<b>時間サンプルではなく default 値</b>（なければフォールバック）を返す</li>
<li>アニメーションがあるなら <code>Usd.TimeCode.EarliestTime()</code> を使うと<b>最初の時間サンプル</b>が得られる</li>
<li>最初のサンプルより前の時刻を聞くと、<b>最初のサンプルの値</b>が返る（クランプ）</li>
<li>サンプルの間の時刻は<b>補間</b>される</li>
</ul>
"""

SORT_ITEMS = [
    ["時間サンプル（Time samples）", "特定の時刻の値。最初に調べる"],
    ["アニメーションスプライン（Animation splines）", "曲線データ。サンプルと同じように評価"],
    ["default 値（Default value）", "時間変化しない値"],
    ["バリュークリップ（Value clips）", "別ファイルのアニメーション（4-3）"],
]

CH = dict(
    id="4-2", part=4, title="値の解決", title_en="Value Resolution",
    domains=["comp", "dbg", "model"],
    sources=[("Value Resolution", "beyond-basics/value-resolution.html")],
    learn=[
        "値の解決（Value Resolution）と合成の違い（キャッシュの有無・ルールの単位）",
        "メタデータは最強が勝つ。辞書（customData）は要素ごと",
        "リレーションシップはリスト編集でまとめる",
        "属性：時間サンプル → スプライン → default → バリュークリップ",
        "<code>Usd.TimeCode.Default()</code> と <code>EarliestTime()</code> の違い",
    ],
    body=BODY,
    examples=[
        dict(title="例1：属性の値の解決とアニメーション", run=True, py='''
from pxr import Usd, UsdGeom

stage = Usd.Stage.CreateNew("value_resolution_attr.usda")
stage.SetStartTimeCode(1)
stage.SetEndTimeCode(120)
world = UsdGeom.Xform.Define(stage, "/World")
stage.SetDefaultPrim(world.GetPrim())

# scale op はあるが値を書かない → フォールバック
fb = UsdGeom.Cube.Define(stage, "/World/StaticDefaultCube")
UsdGeom.Xformable(fb).AddScaleOp()
# default 値だけ
static = UsdGeom.XformCommonAPI(UsdGeom.Cube.Define(stage, "/World/StaticCube"))
static.SetScale((1.5, 1.5, 1.5))
# default 値＋時間サンプル
anim = UsdGeom.XformCommonAPI(UsdGeom.Cube.Define(stage, "/World/AnimCube"))
anim.SetScale((1.5, 1.5, 1.5))
anim.SetScale((2.5, 2.5, 2.5), Usd.TimeCode(60))
anim.SetScale((5, 5, 5), Usd.TimeCode(120))

def scale(api, t):
    return api.GetXformVectors(t)[2]
D = Usd.TimeCode.Default()
print("fallback        :", scale(UsdGeom.XformCommonAPI(fb), D))
print("StaticCube Def  :", scale(static, D))
print("AnimCube Default:", scale(anim, D))
print("AnimCube Earliest:", scale(anim, Usd.TimeCode.EarliestTime()))
print("AnimCube t=1 (clamped):", scale(anim, Usd.TimeCode(1)))
print("AnimCube t=90 (interp):", scale(anim, Usd.TimeCode(90)))
stage.Save()
''', usda_title="value_resolution_attr.usda（AnimCube 抜粋）", usda='''
def Cube "AnimCube"
{
    # default 値（Get() で返る）
    float3 xformOp:scale = (1.5, 1.5, 1.5)
    # 時間サンプル（時刻を指定すると優先）
    float3 xformOp:scale.timeSamples = {
        60: (2.5, 2.5, 2.5),
        120: (5, 5, 5),
    }
    uniform token[] xformOpOrder = ["xformOp:scale"]
}
'''),
        dict(title="例2：customData とリレーションシップの解決", run=True, py='''
from pxr import Usd, UsdGeom

# 弱いレイヤー
l1 = Usd.Stage.CreateNew("layer_1.usda")
p1 = UsdGeom.Xform.Define(l1, "/World/XformPrim").GetPrim()
p1.SetCustomDataByKey("source", "layer_1")
p1.SetCustomDataByKey("opinion", "weak")
p1.SetCustomDataByKey("unique_layer_value", "layer_1_unique_value")
p1.CreateRelationship("look:targets").AddTarget("/World/Looks/LookA")
l1.Save()

# 強いレイヤー
l2 = Usd.Stage.CreateNew("layer_2.usda")
p2 = UsdGeom.Xform.Define(l2, "/World/XformPrim").GetPrim()
p2.SetCustomDataByKey("source", "layer_2")
p2.SetCustomDataByKey("opinion", "strong")
p2.CreateRelationship("look:targets").AddTarget("/World/Looks/LookB")
l2.Save()

# 先頭のサブレイヤー（layer_2）が強い
stage = Usd.Stage.CreateNew("composed.usda")
stage.GetRootLayer().subLayerPaths = ["layer_2.usda", "layer_1.usda"]
prim = stage.GetPrimAtPath("/World/XformPrim")
for k, v in sorted(prim.GetCustomData().items()):
    if k == "userDocBrief":  # スキーマ由来のキー（補足）は省く
        continue
    print(f"- {k}: {v}")
print("targets:", [str(t) for t in prim.GetRelationship("look:targets").GetTargets()])
''', usda_title="layer_2.usda（強い側・抜粋）", usda='''
def Xform "XformPrim" (
    # 辞書はキーごとに合成される
    customData = {
        string opinion = "strong"
        string source = "layer_2"
    }
)
{
    # リスト編集で弱い側の LookA とまとめられる
    prepend rel look:targets = </World/Looks/LookB>
}
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>attr.Get()</code></td><td>= <code>Get(Usd.TimeCode.Default())</code>。default 値</td></tr>
<tr><td><code>attr.Get(100)</code></td><td>時刻 100 の値（補間あり）</td></tr>
<tr><td><code>attr.Get(Usd.TimeCode.EarliestTime())</code></td><td>最初の時間サンプル（あれば）</td></tr>
<tr><td><code>Usd.AttributeQuery(attr)</code></td><td>何度も読むときのキャッシュ</td></tr>
<tr><td><code>prim.GetCustomData()</code> / <code>SetCustomDataByKey()</code></td><td>辞書メタデータ</td></tr>
<tr><td><code>rel.GetTargets()</code></td><td>リスト編集でまとめたターゲット</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="sorter", title="🔢 属性の値ソースを順に並べる", desc="同じ場所に複数の種類が書かれているとき、USD が調べる順に並べてください。",
             items=SORT_ITEMS, top="最初に調べる", bottom="最後に調べる", ok="正解！ 時間サンプル → スプライン → default → バリュークリップ"),
        dict(kind="raw", title="⏱️ 時刻を動かして値を読む", desc="AnimCube（default 1.5、t=60 で 2.5、t=120 で 5）の scale を、時刻を変えて読みます。",
             html="""<input type="range" id="vrT" min="1" max="120" value="90" style="width:100%" aria-label="時刻"><div class="chips"><button type="button" id="vrD">Default()</button><button type="button" id="vrE">EarliestTime()</button></div><div class="log" id="vrO"></div>""",
             js="""{const T=document.getElementById('vrT'),O=document.getElementById('vrO');
const v=t=>t<=60?2.5:(t>=120?5:2.5+(t-60)/60*2.5);
const show=(lab,val,why)=>{O.innerHTML='<b>'+lab+'</b> → scale = <b>'+val.toFixed(3).replace(/\\.?0+$/,'')+'</b><br><span class="small">'+why+'</span>'};
T.addEventListener('input',()=>{const t=+T.value;show('Get('+t+')',v(t),t<60?'最初のサンプル（t=60）より前 → 最初の値にクランプ':t>=120?'最後のサンプル以降 → 最後の値':t===60?'サンプルちょうど':'60 と 120 の間 → 線形補間')});
document.getElementById('vrD').onclick=()=>show('Get(Default())',1.5,'時間サンプルを無視して default 値。Get() と同じ');
document.getElementById('vrE').onclick=()=>show('Get(EarliestTime())',2.5,'最初の時間サンプル（t=60）');
T.dispatchEvent(new Event('input'));}"""),
    ],
    cards=[
        ["Value Resolution", "値の解決", "全ソースから最終値を決める処理。合成とは別。"],
        ["Index", "インデックス（合成結果）", "合成が作るプリム単位のキャッシュ。値はキャッシュしない。"],
        ["Default value", "default 値", "時間変化しない値。Get() で返る。"],
        ["Fallback", "フォールバック値", "何も書かれていないときのスキーマの既定値。"],
        ["EarliestTime", "EarliestTime", "最初の時間サンプルを得るためのタイムコード。"],
        ["Animation Spline", "アニメーションスプライン", "曲線で値を表す。pxr.Ts で作る（4-4）。"],
        ["customData", "customData（辞書メタデータ）", "辞書はキーごとに合成される。"],
        ["AttributeQuery", "Usd.AttributeQuery", "繰り返し読むための属性値の問い合わせキャッシュ。"],
    ],
    traps=[
        ("合成はキャッシュ、値の解決はしない", "逆に覚えやすいので注意。"),
        ("ルールの単位", "合成のルールはアークごと、値の解決のルールはデータ型ごと。"),
        ("Get() は default", "時間サンプルがあっても Get() は default 値（なければフォールバック）。アニメを読むなら EarliestTime か時刻を指定。"),
        ("時間サンプルはスプラインを隠す", "同じ場所にサンプルを書くとスプラインは完全に隠れる。"),
        ("default はクリップより強い", "同じ場所の default 値はバリュークリップより優先される。"),
        ("辞書とリレーションシップは合わさる", "customData はキーごと、リレーションシップはリスト編集で両方残る。"),
    ],
    quiz=[
        dict(d="Composition", en="Which statement about composition and value resolution is correct?", ja="合成と値の解決について正しいものは？", o=[["Both are cached when the stage is opened", "どちらもステージを開くときキャッシュされる"], ["Value resolution is cached; composition is not", "値の解決はキャッシュされ、合成はされない"], ["Composition is cached; value resolution is not", "合成はキャッシュされ、値の解決はされない"], ["Neither is cached; both run on every query", "どちらもされず、問い合わせごとに実行"]], a=2, x="Composition is cached, value resolution is not."),
        dict(d="Composition", en="An attribute has both time samples and a default value authored in the same layer. Which is used when querying time code 50?", ja="同じレイヤーに時間サンプルと default 値。時刻 50 で問い合わせると？", o=[["The default value", "default 値"], ["The time samples", "時間サンプル"], ["The fallback", "フォールバック"], ["An error", "エラー"]], a=1, x="時間サンプル → スプライン → default → クリップ の順。"),
        dict(d="Debugging and Troubleshooting", en="A script prints attr.Get() and gets the static value even though the attribute is animated. Why?", ja="アニメーションしているのに attr.Get() が静的な値を返す。なぜ？", o=[["The time samples were never saved to the layer", "時間サンプルがレイヤーに保存されていない"], ["The layer holding the time samples is currently muted", "サンプルを持つレイヤーがミュートされている"], ["Value clips always override authored samples", "バリュークリップが常にサンプルに勝つから"], ["Get() with no time uses Default(), which skips samples", "時刻なしの Get() はサンプルを読まない"]], a=3, x="EarliestTime() か時刻を指定する。"),
        dict(d="Composition", en="Layer A (stronger) has customData {source:'A'}; layer B (weaker) has customData {source:'B', extra:'x'}. What is the resolved customData?", ja="強い A に {source:'A'}、弱い B に {source:'B', extra:'x'}。結果は？", o=[["{source:'A', extra:'x'}", ""], ["{source:'A'}", ""], ["{source:'B', extra:'x'}", ""], ["An error due to conflict", "衝突エラー"]], a=0, x="辞書は要素ごと。source は強い A、extra は B から残る。"),
        dict(d="Composition", en="How are relationship targets from two layers resolved?", ja="2つのレイヤーのリレーションシップターゲットはどう解決される？", o=[["Only the strongest layer's targets are kept", "最強レイヤーのターゲットだけが残る"], ["Their target paths are merged alphabetically", "ターゲットパスをアルファベット順に統合する"], ["They are combined by list editing (list op) rules", "リスト編集（list op）のルールで組み合わせる"], ["The weakest layer's targets always win over the others", "最弱レイヤーのターゲットが常にほかに勝つ"]], a=2, x="例2：LookA と LookB の両方が残る。"),
        dict(d="Composition", en="What is the order USD consults attribute value sources at a single location?", ja="同じ場所で USD が属性の値ソースを調べる順序は？", o=[["Time samples, splines, default, value clips", ""], ["Default, time samples, splines, clips", ""], ["Value clips, time samples, splines, default", ""], ["Splines, time samples, clips, default", ""]], a=0, x="図1の順。"),
        dict(d="Data Modeling", en="An animated attribute has samples at t=60 and t=120. What is returned for t=1?", ja="t=60 と t=120 にサンプル。t=1 では？", o=[["The default value, since t=1 has no sample", "default 値（t=1 にサンプルがない）"], ["Zero, since no time sample covers that frame", "0（そのフレームのサンプルがない）"], ["A value extrapolated from t=60 and t=120", "t=60 と t=120 から外挿した値"], ["The value at t=60, held before the first sample", "t=60 の値（最初のサンプル以前は保持）"]], a=3, x="最初のサンプルより前は最初のサンプルの値。"),
        dict(d="Pipeline Development", en="A tool reads the same attribute thousands of times per frame. What does Learn OpenUSD suggest?", ja="同じ属性をフレームごとに何千回も読む。原典の提案は？", o=[["Flatten the whole stage again before every frame", "毎フレーム前にステージ全体をフラット化する"], ["Use Usd.AttributeQuery to cache resolution", "Usd.AttributeQuery で解決結果をキャッシュ"], ["Convert the layers to .usdc for speed", "速度のためレイヤーを .usdc に変換"], ["Read with Usd.TimeCode.EarliestTime()", "Usd.TimeCode.EarliestTime() で読む"]], a=1, x="値の解決はキャッシュされないので、自分でキャッシュする。"),
        dict(d="Composition", en="Time samples are authored on an attribute that already has a spline at the same location. What happens to the spline?", ja="スプラインのある属性の同じ場所に時間サンプルを書くと、スプラインは？", o=[["It is blended with samples", "混ざる"], ["It wins over samples", "スプラインが勝つ"], ["It is hidden entirely", "完全に隠れる"], ["It becomes the default", "default になる"]], a=2, x="authoring time samples on an attribute that already has a spline hides the spline entirely."),
        dict(d="Debugging and Troubleshooting", en="Composition rules vary by composition arc. What do value resolution rules vary by?", ja="合成のルールはアークごと。値の解決のルールは何ごと？", o=[["By data type", "データの型"], ["By layer format", "レイヤー形式"], ["By prim kind", "kind"], ["By time code", "タイムコード"]], a=0, x="value resolution rules vary by data type."),
    ],
    summary=[
        "値の解決＝全ソースから最終値を決める。合成とは別",
        "合成はキャッシュ（Index）、値の解決はしない（必要なら AttributeQuery）",
        "メタデータは最強が勝つ。辞書はキーごと。リレーションシップはリスト編集",
        "属性：時間サンプル → スプライン → default → バリュークリップ",
        "Get() は Default()。アニメは EarliestTime か時刻指定。範囲外はクランプ",
    ],
    new_terms="インデックス（Index）／フォールバック値（Fallback）／アニメーションスプライン（Animation Spline）／レイヤーオフセット（Layer Offset）",
    next="<p>第4部の2章目。次は <b>4-3 バリュークリップ（Value Clips）</b>です。</p>",
)
