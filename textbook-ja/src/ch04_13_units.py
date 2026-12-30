"""4-13 単位（Units in OpenUSD）"""

BODY = r"""
<h3>単位とは</h3>
<p>Blender（メートル）、Houdini（センチメートル）、Revit（フィート）など、いろいろなソースの 3D コンテンツを組み立てるとき、<b>単位を一貫して解釈する</b>ことが重要です。USD はステージのメタデータで単位を表します。</p>
<table>
<tr><th>メタデータ</th><th>意味</th><th>フォールバック</th></tr>
<tr><td><code>metersPerUnit</code>（MPU）</td><td>1単位が何メートルか。0.01＝センチ、1.0＝メートル</td><td><b>0.01</b>（センチ）</td></tr>
<tr><td><code>upAxis</code></td><td>座標系の上方向。"Y" か "Z"</td><td><b>"Y"</b></td></tr>
<tr><td><code>kilogramsPerUnit</code>（KGPU）</td><td>物理用の質量・密度のスケール</td><td></td></tr>
<tr><td><code>timeCodesPerSecond</code></td><td>タイムコードと実時間（秒）の対応</td><td></td></tr>
</table>

<div class="box note"><span class="lbl">補足：右手系か左手系か</span>upAxis が決めるのは「どの軸が上か」だけで、右手系か左手系かは決めません。USD では利き手は選べず、<b>常に右手系</b>と決まっています（OpenUSD の UsdGeom の仕様）。Y-up なら +X が右、+Y が上、+Z が画面の手前です。左手系の Unity とやり取りするときは、インポーター／エクスポーターが軸を1本反転して変換します。メッシュの <code>orientation</code> 属性は座標系ではなく<b>面の巻き順（表裏）</b>の指定で、別物です（章末の質疑応答コラム）。</div>
<h3>なぜ大事か</h3>
<p>メートルで作った環境（MPU 1.0）とセンチで作ったキャラクター（MPU 0.01）を同じシーンに参照すると、何もしなければ 2m のキャラクターが <b>2cm</b>（100分の1）に見えます。</p>

<h3>自動で処理されるもの・されないもの</h3>
<div class="cols2">
<div class="box tip"><span class="lbl">自動</span><code>timeCodesPerSecond</code>：サブレイヤー・リファレンス・ペイロードで値が違っても、USD が<b>時間サンプルを自動でスケール</b>し、ルートレイヤーの値に合わせて正しく再生する（値の解決の中で行われる）</div>
<div class="box warn"><span class="lbl">手動</span><code>upAxis</code>・<code>metersPerUnit</code>・<code>kilogramsPerUnit</code>：<b>自動では調整されない</b>。異なる単位のアセットを組み立てるときは、<b>組み立てる側の責任</b>で補正する</div>
</div>
<figure class="diagram">
<svg viewBox="0 0 340 130" role="img" aria-label="metersPerUnit の不一致">
 <g font-size="11" text-anchor="middle">
  <rect x="10" y="10" width="140" height="60" rx="8" fill="#e7f5ff" stroke="#1c7ed6"/>
  <text x="80" y="28" fill="#1d2330" font-weight="700">cube_cm.usda</text><text x="80" y="44" fill="#1d2330" font-family="monospace" font-size="10">MPU 0.01, size 100</text><text x="80" y="60" fill="#1c7ed6">= 1 m</text>
  <rect x="190" y="10" width="140" height="60" rx="8" fill="#fff4e6" stroke="#e8590c"/>
  <text x="260" y="28" fill="#1d2330" font-weight="700">scene.usda</text><text x="260" y="44" fill="#1d2330" font-family="monospace" font-size="10">MPU 0.001（mm）</text><text x="260" y="60" fill="#e8590c">参照すると…</text>
  <path d="M150 40 H188" stroke="#5b6475" stroke-width="1.5"/>
  <text x="170" y="92" fill="#1d2330">値はそのまま：size 100 × 0.001 = <tspan fill="#e03131" font-weight="700">0.1 m</tspan></text>
  <text x="170" y="112" fill="#e03131">10分の1に！ → 10倍のスケールで補正が必要</text>
 </g>
</svg>
<figcaption>図1　ジオメトリの値は単位変換なしで文字どおりに持ち込まれる</figcaption>
</figure>

<h3>よく使う metersPerUnit</h3>
<table>
<tr><th>単位</th><th>MPU</th><th>単位</th><th>MPU</th></tr>
<tr><td>キロメートル</td><td>1000</td><td>ミリメートル</td><td>0.001</td></tr>
<tr><td>メートル</td><td>1.0</td><td>インチ</td><td>0.0254</td></tr>
<tr><td>センチメートル</td><td>0.01</td><td>フィート</td><td>0.3048</td></tr>
<tr><td colspan="2"></td><td>マイル</td><td>1609.34</td></tr>
</table>

<h3>パイプラインの戦略</h3>
<ol>
<li><b>組織全体の標準</b>（例：全アセットはセンチ・Z-up）を決めて作成時に徹底する ← 最も効果的</li>
<li>単位の違うアセットを参照するとき<b>補正のトランスフォーム</b>をかける</li>
<li>取り込み時に単位を正規化する<b>変換ツール</b>（インポーター／エクスポーター）を作る</li>
<li>合成の前に単位の不一致を見つける<b>検証ツール</b>を使う</li>
</ol>
"""

CH = dict(
    id="4-13", part=4, title="単位", title_en="Units in OpenUSD",
    domains=["dx", "pipe", "dbg"],
    sources=[("Units in OpenUSD", "beyond-basics/units.html")],
    learn=[
        "単位のメタデータ：metersPerUnit / upAxis / kilogramsPerUnit / timeCodesPerSecond",
        "フォールバック：metersPerUnit 0.01、upAxis Y",
        "timeCodesPerSecond は自動で調整、それ以外は手動（組み立てる側の責任）",
        "パイプラインでの戦略（標準・補正・変換・検証）",
        "<code>UsdGeom.SetStageMetersPerUnit</code> / <code>SetStageUpAxis</code> / <code>UsdPhysics.SetStageKilogramsPerUnit</code>",
    ],
    body=BODY,
    examples=[
        dict(title="単位のメタデータを読み書きする", run=True, py='''
from pxr import Usd, UsdGeom, UsdPhysics

stage = Usd.Stage.CreateNew("example.usda")
print("fallback MPU:", UsdGeom.GetStageMetersPerUnit(stage), "upAxis:", UsdGeom.GetStageUpAxis(stage))

UsdGeom.SetStageMetersPerUnit(stage, 0.0254)        # インチ
UsdGeom.SetStageUpAxis(stage, UsdGeom.Tokens.z)     # Z-up
stage.SetTimeCodesPerSecond(48)                     # Stage のメソッド
UsdPhysics.SetStageKilogramsPerUnit(stage, 0.001)   # グラム
print("MPU:", UsdGeom.GetStageMetersPerUnit(stage), "up:", UsdGeom.GetStageUpAxis(stage),
      "tcps:", stage.GetTimeCodesPerSecond(), "kgpu:", UsdPhysics.GetStageKilogramsPerUnit(stage))
print(stage.GetRootLayer().ExportToString())
''', usda_title="example.usda", usda='''
#usda 1.0
(
    # 物理の質量単位（グラム）
    kilogramsPerUnit = 0.001
    # 1単位 = 0.0254 m（インチ）
    metersPerUnit = 0.0254
    # 1秒 = 48 タイムコード
    timeCodesPerSecond = 48
    # 上方向
    upAxis = "Z"
)
'''),
        dict(title="例1：metersPerUnit は自動で変換されない", run=True, py='''
from pxr import Usd, UsdGeom, Gf

def cube_asset(path, mpu, size):
    st = Usd.Stage.CreateNew(path)
    UsdGeom.SetStageMetersPerUnit(st, mpu)
    c = UsdGeom.Cube.Define(st, "/Cube")
    c.GetSizeAttr().Set(size)
    st.SetDefaultPrim(c.GetPrim())
    st.Save()
    print(f"{path}: size {size} x MPU {mpu} = {size * mpu:.1f} m")

cube_asset("1m_cube_cm.usda", 0.01, 100.0)     # センチで 1m
cube_asset("1m_cube_mm.usda", 0.001, 1000.0)   # ミリで 1m

scene = Usd.Stage.CreateNew("units_mismatch_scene.usda")
UsdGeom.SetStageMetersPerUnit(scene, 0.001)    # シーンはミリ
for name, f in [("CubeCm", "1m_cube_cm.usda"), ("CubeMm", "1m_cube_mm.usda")]:
    p = scene.DefinePrim(f"/World/{name}")
    p.GetReferences().AddReference("./" + f)
    size = UsdGeom.Cube(p).GetSizeAttr().Get()
    print(f"{name}: composed size {size} -> {size * 0.001:.1f} m in the mm scene")
'''),
        dict(title="例2：timeCodesPerSecond は自動でスケールされる", run=True, py='''
from pxr import Usd, UsdGeom, Gf

anim = Usd.Stage.CreateNew("animated_60fps.usda")
anim.SetTimeCodesPerSecond(60)                       # 60 fps
s = UsdGeom.Sphere.Define(anim, "/AnimatedSphere")
api = UsdGeom.XformCommonAPI(s)
api.SetTranslate(Gf.Vec3d(-5, 0, 0), Usd.TimeCode(0))
api.SetTranslate(Gf.Vec3d(5, 0, 0), Usd.TimeCode(120))   # 2 秒
anim.SetDefaultPrim(s.GetPrim())
anim.Save()

scene = Usd.Stage.CreateNew("units_timecode_scene.usda")
scene.SetTimeCodesPerSecond(24)                      # 24 fps
ref = scene.DefinePrim("/World/Ref")
ref.GetReferences().AddReference("./animated_60fps.usda")
attr = ref.GetAttribute("xformOp:translate")
print("time samples in the 24fps scene:", attr.GetTimeSamples())
print("x at t=24 (1 sec):", attr.Get(24)[0], " x at t=48 (2 sec):", attr.Get(48)[0])
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>UsdGeom.Get/SetStageMetersPerUnit(stage[, v])</code></td><td>metersPerUnit</td></tr>
<tr><td><code>UsdGeom.Get/SetStageUpAxis(stage[, UsdGeom.Tokens.z])</code></td><td>upAxis</td></tr>
<tr><td><code>stage.Get/SetTimeCodesPerSecond()</code></td><td>timeCodesPerSecond（UsdGeom ではなく Stage）</td></tr>
<tr><td><code>UsdPhysics.Get/SetStageKilogramsPerUnit(stage[, v])</code></td><td>kilogramsPerUnit（UsdPhysics）</td></tr>
<tr><td><code>UsdGeom.LinearUnits.centimeters</code> など</td><td>単位の定数（補足）</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="raw", title="📏 単位ミスマッチ計算機", desc="アセットとシーンの単位を選ぶと、参照したときの見かけの大きさと、必要な補正スケールを計算します。",
             html="""<div class="small">アセット（1m の立方体）の単位</div><div class="chips" id="unA"></div><div class="small">シーンの単位</div><div class="chips" id="unS"></div><div class="log" id="unO"></div>""",
             js="""{const U=[['m',1],['cm',0.01],['mm',0.001],['inch',0.0254],['ft',0.3048]];let a=1,s=2;const A=document.getElementById('unA'),S=document.getElementById('unS'),O=document.getElementById('unO');
const mk=(el,f)=>{el.innerHTML=U.map((u,i)=>'<button type="button" data-i="'+i+'">'+u[0]+'</button>').join('');el.addEventListener('click',e=>{const b=e.target.closest('button');if(b){f(+b.dataset.i);d()}})};
const d=()=>{A.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.i===a));S.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.i===s));
const size=1/U[a][1],look=size*U[s][1],k=U[a][1]/U[s][1];const r=x=>+x.toPrecision(4);
O.innerHTML='アセット：size = <b>'+r(size)+'</b>（MPU '+U[a][1]+'）<br>シーンでの見かけ：'+r(size)+' × '+U[s][1]+' = <b>'+r(look)+' m</b>'+(Math.abs(look-1)<1e-9?' ✅ 正しい':' ⚠️ 1 m ではない')+'<br>必要な補正スケール：<b>× '+r(k)+'</b>'};
mk(A,i=>a=i);mk(S,i=>s=i);d();}"""),
    ],
    cards=[
        ["metersPerUnit", "metersPerUnit（MPU）", "1単位が何メートルか。フォールバック 0.01。"],
        ["upAxis", "upAxis", "上方向。Y か Z。フォールバック Y。"],
        ["kilogramsPerUnit", "kilogramsPerUnit（KGPU）", "物理の質量スケール。UsdPhysics で扱う。"],
        ["timeCodesPerSecond", "timeCodesPerSecond", "タイムコードと秒の対応。合成時に自動スケール。"],
        ["Corrective transform", "補正トランスフォーム", "単位の違いを埋めるためのスケールや回転。"],
        ["Assembler's responsibility", "組み立てる側の責任", "異なる単位の補正はアセンブラーが行う。"],
    ],
    traps=[
        ("MPU のフォールバックは 0.01", "書いていなければセンチ扱い。メートルではない。"),
        ("自動は timeCodesPerSecond だけ", "metersPerUnit・upAxis・kilogramsPerUnit は自動で調整されない。"),
        ("値はそのまま持ち込まれる", "参照してもジオメトリの値に単位変換はかからない。"),
        ("API の置き場所", "MPU と upAxis は UsdGeom、KGPU は UsdPhysics、tcps は Stage のメソッド。"),
        ("ステージ全体の設定", "linear units はステージ単位でエンコードされる（プリムごとではない）。"),
    ],
    quiz=[
        dict(d="Data Exchange", en="What is the fallback value of metersPerUnit if it is not authored?", ja="metersPerUnit が書かれていないときのフォールバックは？", o=[["1.0", ""], ["0.001", ""], ["0.0254", ""], ["0.01", ""]], a=3, x="センチメートル。"),
        dict(d="Data Exchange", en="Which unit metadata does USD automatically reconcile during composition?", ja="合成時に USD が自動で調整する単位メタデータは？", o=[["metersPerUnit (linear units)", "metersPerUnit（長さの単位）"], ["upAxis (Y or Z up)", "upAxis（Y か Z）"], ["timeCodesPerSecond (time)", "timeCodesPerSecond（時間）"], ["kilogramsPerUnit (mass)", "kilogramsPerUnit（質量）"]], a=2, x="time samples are scaled automatically."),
        dict(d="Data Exchange", en="A 6 m tree (metersPerUnit = 1.0) is referenced into a centimeter stage (metersPerUnit = 0.01) with no correction. How tall does it appear?", ja="6m の木（MPU 1.0）を補正なしでセンチのステージに参照。見かけの高さは？", o=[["6 cm", ""], ["6 m", ""], ["600 m", ""], ["60 cm", ""]], a=0, x="値 6 がそのまま 6 単位＝6cm。"),
        dict(d="Pipeline Development", en="According to OpenUSD documentation, who must correct unit mismatches when assembling assets?", ja="OpenUSD の文書によると、アセット組み立て時の単位の不一致を直すのは？", o=[["The renderer", "レンダラー側"], ["The assembler", "組み立てる側"], ["The asset resolver", "アセットリゾルバー"], ["USD composition automatically", "合成が自動で行う"]], a=1, x="it is the assembler's responsibility to apply suitable correctives."),
        dict(d="Pipeline Development", en="Which API sets kilogramsPerUnit?", ja="kilogramsPerUnit を設定する API は？", o=[["UsdPhysics.SetStageKilogramsPerUnit", ""], ["UsdGeom.SetStageKilogramsPerUnit", ""], ["Usd.Stage.SetKilogramsPerUnit", ""], ["Sdf.Layer.SetKilogramsPerUnit", ""]], a=0, x="UsdPhysics スキーマ。"),
        dict(d="Data Exchange", en="What metersPerUnit value represents inches?", ja="インチを表す metersPerUnit は？", o=[["0.3048", ""], ["0.0254", ""], ["0.01", ""], ["25.4", ""]], a=1, x="フィートは 0.3048。"),
        dict(d="Data Exchange", en="A 60 fps animated asset is referenced into a 24 fps scene. What happens to its time samples?", ja="60fps のアニメを 24fps のシーンに参照。時間サンプルは？", o=[["They play 2.5 times too fast in the scene", "シーンで2.5倍速く再生される"], ["They are dropped because the rates differ", "レートが違うので値が捨てられる"], ["They must be resampled by hand first", "先に手動で再サンプルが必要"], ["USD scales them so the timing stays correct", "USD が時間をスケールして保つ"]], a=3, x="例2：t=120 のサンプルが 24fps で t=48 に。"),
        dict(d="Pipeline Development", en="What is the most effective strategy for handling units in a pipeline according to Learn OpenUSD?", ja="原典が最も効果的とするパイプラインの単位戦略は？", o=[["Fix any unit mismatches at render time", "単位の不一致は描画時に直す"], ["Ignore units, since USD always converts them", "USD が必ず変換するので単位は気にしない"], ["Enforce shared unit rules at asset creation", "アセット作成時に共通の単位規約を徹底する"], ["Use Z-up everywhere and skip the rest", "すべて Z-up にして他は気にしない"]], a=2, x="Standards and conventions are essential."),
        dict(d="Debugging and Troubleshooting", en="Two layers composed together have upAxis Y and Z. What does USD do?", ja="upAxis が Y と Z のレイヤーを合成。USD は？", o=[["Rotates the Z-up layer to match automatically", "Z-up のレイヤーを自動で回転させる"], ["Stops composition with an upAxis error", "upAxis エラーで合成を止める"], ["Uses Z for all layers, as it is stronger", "Z のほうが強いので全レイヤーに使う"], ["Nothing; you must transform coordinates yourself", "何もしない。座標変換は自分で行う"]], a=3, x="Different upAxis values across composed layers require manual coordinate transformations."),
    ],
    summary=[
        "metersPerUnit（既定 0.01）・upAxis（既定 Y）・kilogramsPerUnit・timeCodesPerSecond",
        "timeCodesPerSecond だけは合成時に自動でスケールされる",
        "MPU・upAxis・KGPU は自動調整なし。値はそのまま→組み立てる側が補正",
        "標準化・補正・変換ツール・検証で対処",
        "UsdGeom（MPU・upAxis）、UsdPhysics（KGPU）、Stage（tcps）",
    ],
    new_terms="補正トランスフォーム（Corrective transform）",
    next="<p>第4部はここまで。次は第5部 <b>5-1 プリムの合成（Prim Composition）</b>から、合成アークを一つずつ深く学びます。</p>",
)
