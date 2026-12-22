"""4-7 編集ターゲットとレイヤーミュート（Edit Targets and Layer Muting）"""

BODY = r"""
<h3>2つのつまみ</h3>
<p>これまでの編集はすべて、黙って<b>ルートレイヤー</b>に書き込まれていました。実際のパイプラインでは、モデラーの変更はモデリングのレイヤーへ、ショットの上書きはショットのレイヤーへ、使い捨ての実験はディスクに残らない場所へ書くべきです。</p>
<div class="cols2">
<div class="box tip"><span class="lbl">編集ターゲット（Edit Target）</span>編集を<b>どこに書くか</b>を決める</div>
<div class="box note"><span class="lbl">レイヤーミュート（Layer Muting）</span>どのレイヤーを<b>読むか</b>を決める</div>
</div>
<p>どちらも<b>レイヤースタックの構造を変えずに</b>、書き込み先の操作や寄与の切り分けができます。</p>

<h3>編集ターゲット</h3>
<ul>
<li>ステージは<b>常に1つ</b>の編集ターゲットを持つ。変えない限り<b>ルートレイヤー</b>（だから CreateNew してすぐ書くと全部その1ファイルに入る）</li>
<li>変えても、ステージの<b>見え方は変わらない</b>（合成結果のまま）。次の編集をどのレイヤーに書くか＝その編集の強さが変わるだけ</li>
</ul>
<div class="box warn"><span class="lbl">重要</span>編集ターゲットは<b>強さの順序を上書きしない</b>。弱いレイヤーに書けば弱いオピニオンになり、強いレイヤーが勝つ。編集が効かないように見えたら、API の失敗を疑う前に<b>どこに書かれたか</b>を確認。</div>

<figure class="diagram">
<svg viewBox="0 0 340 150" role="img" aria-label="編集ターゲットとミュート">
 <g font-size="11">
  <rect x="10" y="10" width="200" height="30" rx="6" fill="#f8f9fa" stroke="#adb5bd"/><text x="110" y="30" text-anchor="middle" fill="#1d2330">root.usda（空：サブレイヤーのみ）</text>
  <rect x="10" y="50" width="200" height="38" rx="6" fill="#e7f5ff" stroke="#1c7ed6" stroke-width="2"/><text x="110" y="66" text-anchor="middle" fill="#1d2330">shot.usda（強）</text><text x="110" y="81" text-anchor="middle" fill="#1c7ed6" font-family="monospace" font-size="10">over Ball { radius = 5 }</text>
  <rect x="10" y="98" width="200" height="38" rx="6" fill="#ebfbee" stroke="#76b900" stroke-width="2"/><text x="110" y="114" text-anchor="middle" fill="#1d2330">base.usda（弱）</text><text x="110" y="129" text-anchor="middle" fill="#4e7a00" font-family="monospace" font-size="10">def Sphere Ball { radius = 1 }</text>
  <text x="275" y="60" text-anchor="middle" fill="#1c7ed6">EditContext</text><text x="275" y="74" text-anchor="middle" fill="#1c7ed6">(stage, shot)</text>
  <path d="M240 70 H214" stroke="#1c7ed6" stroke-width="2" marker-end="url(#etA)"/>
  <text x="275" y="110" text-anchor="middle" fill="#4e7a00">EditContext</text><text x="275" y="124" text-anchor="middle" fill="#4e7a00">(stage, base)</text>
  <path d="M240 118 H214" stroke="#76b900" stroke-width="2" marker-end="url(#etB)"/>
  <defs><marker id="etA" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#1c7ed6"/></marker><marker id="etB" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#76b900"/></marker></defs>
 </g>
</svg>
<figcaption>図1　書き込み先を切り替える。shot には既存プリムへの <code>over</code> が書かれる</figcaption>
</figure>
<p>shot.usda に <code>over</code> が書かれる点に注目：プリムは base.usda ですでに定義されているので、2つ目の def ではなく上書きになります。<b>編集ターゲットはどのレイヤーが受け取るかを決め、どんなスペックが必要かは USD が決める</b>のです。</p>

<h3>レイヤーミュート</h3>
<ul>
<li>レイヤーを削除したりレイヤースタックを編集したりせずに、その寄与を<b>合成から外す</b>。レイヤーのデータはそのまま</li>
<li>最重要：ミュートは<b class="k">ステージの状態であってシーン記述ではない</b>。どのレイヤーにも記録されず、保存されず、同じルートレイヤーで開いた<b>別のステージには見えない</b></li>
<li>だから、問題のオピニオンを入れたレイヤーの<b>二分探索</b>、ライティング部門抜きの見た目の確認、重いレイヤーを飛ばしての反復などに安全に使える</li>
<li>ミュート／解除のたびに<b>再合成</b>が走る。複数をまとめて変えるなら <code>MuteAndUnmuteLayers</code></li>
</ul>
<div class="box warn"><span class="lbl">注意：無言で失敗する</span>ミュートは<b>レイヤーの識別子の文字列</b>で照合する。違う文字列（<code>./shot.usda</code> と絶対パスなど）を渡すと、<code>GetMutedLayers</code> にはその文字列が出るのに合成は<b>まったく変わらない</b>。効かないときは <code>stage.GetLayerStack()</code> の識別子と比べる。</div>
<div class="box note"><span class="lbl">関連</span><b>セッションレイヤー</b>は、ルートレイヤースタックの最上位にある作業用レイヤー。一時的なアプリの上書きの編集ターゲットに向き、<code>Stage.Save()</code> は意図的にこれを保存しない。</div>
"""

SETUP = '''
import os
from pxr import Usd, UsdGeom, Sdf

def p(name):
    return os.path.abspath(name)   # ミュートの照合のため絶対パスで統一

base = Sdf.Layer.CreateNew(p("base.usda"))
shot = Sdf.Layer.CreateNew(p("shot.usda"))
root = Sdf.Layer.CreateNew(p("root.usda"))
root.subLayerPaths = ["./shot.usda", "./base.usda"]   # 先頭が強い
stage = Usd.Stage.Open(root)
'''

CH = dict(
    id="4-7", part=4, title="編集ターゲットとレイヤーミュート", title_en="Edit Targets and Layer Muting",
    domains=["pipe", "dbg", "comp"],
    sources=[("Edit Targets and Layer Muting", "beyond-basics/edit-targets-layer-muting.html")],
    learn=[
        "編集ターゲット（Edit Target）＝書く場所、レイヤーミュート（Layer Muting）＝読む場所",
        "編集ターゲットは強さの順序を変えない",
        "ミュートはステージの状態（保存されない・他のステージに見えない）",
        "識別子の不一致で無言で失敗する",
        "<code>Usd.EditContext</code> / <code>SetEditTarget</code> / <code>MuteLayer</code> / <code>MuteAndUnmuteLayers</code>",
    ],
    body=BODY,
    examples=[
        dict(title="例1：編集を特定のレイヤーに向ける", run=True, py=SETUP + '''
print("edit target is root:", stage.GetEditTarget().GetLayer() == root)

with Usd.EditContext(stage, base):          # 弱いレイヤーに公開値
    ball = UsdGeom.Sphere.Define(stage, "/World/Ball")
    ball.GetRadiusAttr().Set(1.0)
with Usd.EditContext(stage, shot):          # 強いレイヤーにショットの上書き
    ball.GetRadiusAttr().Set(5.0)

print("composed radius:", ball.GetRadiusAttr().Get())
print("base holds:", base.GetAttributeAtPath("/World/Ball.radius").default)
print("shot holds:", shot.GetAttributeAtPath("/World/Ball.radius").default)
print("root is empty:", root.GetPrimAtPath("/World") is None)
print("--- shot.usda ---")
print(shot.ExportToString())
''', usda_title="shot.usda", usda='''
#usda 1.0

# 既存プリムなので def ではなく over
over "World"
{
    over "Ball"
    {
        # ショットの上書き（強い）
        double radius = 5
    }
}
'''),
        dict(title="例2・3：ミュートで切り分け／ミュートはステージごと", run=True, py=SETUP + '''
with Usd.EditContext(stage, base):
    UsdGeom.Sphere.Define(stage, "/World/Ball").GetRadiusAttr().Set(1.0)
with Usd.EditContext(stage, shot):
    UsdGeom.Sphere.Get(stage, "/World/Ball").GetRadiusAttr().Set(5.0)
r = lambda st: UsdGeom.Sphere.Get(st, "/World/Ball").GetRadiusAttr().Get()

print("before mute:", r(stage))
stage.MuteLayer(shot.identifier)
print("after mute :", r(stage), "muted:", [os.path.basename(x) for x in stage.GetMutedLayers()])
print("shot still holds:", shot.GetAttributeAtPath("/World/Ball.radius").default)
print("mute written to root?", "mute" in root.ExportToString().lower())

other = Usd.Stage.Open(root)                 # 同じルートで別のステージ
print("other stage muted?", other.IsLayerMuted(shot.identifier), "radius:", r(other))
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>with Usd.EditContext(stage, layer):</code></td><td>ブロック内だけ編集ターゲットを変え、抜けたら戻す（推奨）</td></tr>
<tr><td><code>stage.SetEditTarget(layer)</code> / <code>GetEditTarget()</code></td><td>直接設定／取得（戻すのは自分の責任）</td></tr>
<tr><td><code>stage.MuteLayer(id)</code> / <code>UnmuteLayer(id)</code></td><td>ミュート／解除（識別子で照合）</td></tr>
<tr><td><code>stage.IsLayerMuted(id)</code> / <code>GetMutedLayers()</code></td><td>確認</td></tr>
<tr><td><code>stage.MuteAndUnmuteLayers(mute, unmute)</code></td><td>まとめて1回の再合成</td></tr>
<tr><td><code>stage.GetLayerStack()</code></td><td>識別子の確認に</td></tr>
<tr><td><code>stage.GetSessionLayer()</code></td><td>保存されない作業用レイヤー</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="layers", title="🔇 ミュートで二分探索", desc="ボールが赤くて大きい原因のレイヤーを、チェックを外して（ミュートして）探してください。",
             root="root.usda のレイヤースタック（強い順）", rootFile="root.usda", base={"/World": "Xform", "/World/Ball": "Sphere"},
             overCreates=False,
             layers=[
                 dict(file="fx.usda", vals={"/World/Ball": {"color": "red"}}),
                 dict(file="shot.usda", vals={"/World/Ball": {"radius": "5"}}),
                 dict(file="lighting.usda", vals={"/World/Ball": {"intensity": "2"}}),
                 dict(file="base.usda", vals={"/World/Ball": {"radius": "1", "color": "gray"}}),
             ],
             note="ミュートはステージの状態なので、ファイルには何も書かれません。"),
    ],
    cards=[
        ["Edit Target", "編集ターゲット", "編集を書き込むレイヤー。既定はルートレイヤー。"],
        ["UsdEditContext", "Usd.EditContext", "with ブロックで一時的に編集ターゲットを変え、自動で戻す。"],
        ["Layer Muting", "レイヤーミュート", "レイヤーの寄与を合成から外す。ステージの状態。"],
        ["MuteAndUnmuteLayers", "MuteAndUnmuteLayers", "複数の変更を1回の再合成でまとめる。"],
        ["Layer identifier", "レイヤー識別子", "ミュートの照合に使う文字列。"],
        ["Session Layer", "セッションレイヤー", "最上位の作業用レイヤー。保存されない。"],
        ["Bisecting", "二分探索", "ミュートで原因のレイヤーを絞り込む手法。"],
    ],
    traps=[
        ("強さは変わらない", "弱いレイヤーを編集ターゲットにすれば、書いたのは弱いオピニオン。"),
        ("見え方は変わらない", "編集ターゲットを変えてもステージの合成結果の表示は同じ。"),
        ("ミュートは保存されない", "シーン記述ではなくステージの状態。別のステージにも共有されない。"),
        ("識別子の文字列", "相対パスと絶対パスは別の文字列。合わないと無言で失敗。"),
        ("ループで MuteLayer しない", "毎回再合成が走る。MuteAndUnmuteLayers でまとめる。"),
        ("SetEditTarget より EditContext", "EditContext は元に戻してくれる。"),
    ],
    quiz=[
        dict(d="Pipeline Development", en="What is a stage's edit target by default?", ja="ステージの編集ターゲットの既定は？", o=[["The session layer", "セッションレイヤー"], ["The root layer", "ルートレイヤー"], ["The strongest sublayer", "最強のサブレイヤー"], ["None until set", "設定するまでなし"]], a=1, x="Unless you change it, it is the root layer."),
        dict(d="Composition", en="You set the edit target to a weak sublayer and set radius = 3. The stronger sublayer has radius = 5. What is the composed radius?", ja="弱いサブレイヤーに radius=3 を書いた。強い側は 5。合成結果は？", o=[["5", ""], ["3", ""], ["4", ""], ["An error", "エラー"]], a=0, x="An edit target does not override strength ordering."),
        dict(d="Debugging and Troubleshooting", en="Which statement about layer muting is true?", ja="レイヤーミュートについて正しいものは？", o=[["It is saved into the root layer's metadata", "ルートレイヤーのメタデータに保存される"], ["It deletes the muted layer file from disk", "ミュートしたレイヤーをディスクから消す"], ["It is stage-level state, never saved or shared", "ステージだけの状態で、保存も共有もされない"], ["It removes that layer's entry from subLayers", "subLayers からそのレイヤーの記述を消す"]], a=2, x="muting is stage-level state, not scene description."),
        dict(d="Debugging and Troubleshooting", en="stage.MuteLayer('shot.usda') reports the layer in GetMutedLayers(), but the composed result is unchanged. Most likely cause?", ja="MuteLayer('shot.usda') で GetMutedLayers に出るのに結果が変わらない。原因は？", o=[["Muting takes effect only after stage.Save()", "stage.Save() の後でないと効かない"], ["Binary layers cannot be muted at runtime", "バイナリのレイヤーは実行時にミュートできない"], ["Muting only applies to the stage's session layer", "ミュートはステージのセッションレイヤーにしか効かない"], ["The string isn't the layer's resolved identifier", "文字列がレイヤーの解決済み識別子と違う"]], a=3, x="GetLayerStack() の識別子と比較する。"),
        dict(d="Pipeline Development", en="Which is the recommended way to temporarily author into a specific layer?", ja="特定レイヤーに一時的に書く推奨の方法は？", o=[["stage.SetEditTarget(layer) without restoring", "SetEditTarget して戻さない"], ["layer.Export()", ""], ["with Usd.EditContext(stage, layer):", ""], ["stage.MuteLayer(root)", ""]], a=2, x="ブロックを抜けると前の編集ターゲットに戻る。"),
        dict(d="Pipeline Development", en="You need to mute five layers and unmute two. What is the efficient approach?", ja="5つをミュート、2つを解除したい。効率的な方法は？", o=[["Call MuteLayer and UnmuteLayer in a loop", "MuteLayer と UnmuteLayer をループで呼ぶ"], ["Batch them with MuteAndUnmuteLayers", "MuteAndUnmuteLayers でまとめる"], ["Reopen the stage once per layer change", "レイヤーの変更ごとにステージを開き直す"], ["Edit subLayerPaths on the root layer", "ルートレイヤーの subLayerPaths を編集する"]], a=1, x="Each mute or unmute triggers a recomposition."),
        dict(d="Composition", en="A sphere is defined in base.usda. With the edit target set to shot.usda (stronger), you set its radius. What spec is written to shot.usda?", ja="base.usda に定義済みの球。強い shot.usda を編集ターゲットにして radius を設定。shot.usda に書かれるのは？", o=[["over \"Ball\"", ""], ["def Sphere \"Ball\"", ""], ["class \"Ball\"", ""], ["Nothing", "何も書かれない"]], a=0, x="編集ターゲットは受け取るレイヤーを決め、スペックの種類は USD が決める。"),
        dict(d="Debugging and Troubleshooting", en="What is a typical use of layer muting?", ja="レイヤーミュートの典型的な用途は？", o=[["Permanently deleting unwanted opinions", "不要なオピニオンを永久に削除する"], ["Publishing approved assets to a library", "承認済みアセットをライブラリに公開する"], ["Changing the up axis of a single layer", "1つのレイヤーだけアップ軸を変える"], ["Bisecting which layer added a bad opinion", "原因のレイヤーを二分探索で探す"]], a=3, x="ミュートして問題が消えれば、そのレイヤーが原因。"),
        dict(d="Pipeline Development", en="Which layer is a natural edit target for temporary application-level overrides that should not be saved?", ja="保存すべきでない一時的なアプリの上書きに向く編集ターゲットは？", o=[["The root layer", "ルート"], ["The session layer", "セッションレイヤー"], ["The weakest sublayer", "最弱サブレイヤー"], ["A payload layer", "ペイロード"]], a=1, x="Stage.Save() deliberately does not write it."),
    ],
    summary=[
        "編集ターゲット＝書く場所（既定はルート）。強さの順序は変えない",
        "<code>Usd.EditContext</code> を使えば自動で戻る",
        "ミュート＝読まない。ステージの状態で保存・共有されない",
        "識別子の文字列が合わないと無言で失敗",
        "まとめて変えるなら <code>MuteAndUnmuteLayers</code>",
    ],
    new_terms="レイヤー識別子（Layer identifier）／二分探索（Bisecting）",
    next="<p>第4部の7章目。次は <b>4-8 リスト編集（List Editing）</b>です。</p>",
)
