"""8-5 ポイントインスタンシング"""
import importlib.util
from pathlib import Path
def _load(n):
    s = importlib.util.spec_from_file_location(n, Path(__file__).with_name(n + ".py"))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
W, P = _load("_warehouse"), _load("_pointinst")

BODY = r"""
<h3>何に困っていたのか</h3>
<p>森の木の葉10万枚や、地面の小石のように、数がとても多く、1つ1つは単純なものがあります。シーングラフ・インスタンシングでも、インスタンスごとにプリムが1つずつ必要なので、10万個のプリムになります。</p>
<p>ポイントインスタンサーは、<b>プリムを1つだけ</b>置き、その中に「位置の配列」「向きの配列」「どの原本を使うかの番号の配列」を持たせます。描くときに、配列の要素の数だけ原本をコピーして並べます。プリムが増えないので、とても多くの数を扱えます。その代わり、1個ずつを名前で指して編集することはできません。</p>

<h3>ポイントインスタンシングとは</h3>
<p>ポイントインスタンシング（Point Instancing）は、OpenUSD では<b>スキーマ</b>として実装されています。<code>PointInstancer</code> というプリム型です。</p>
<ul>
<li>3D 空間の点を<b>配列アトリビュート</b>で表す</li>
<li>プロトタイプは<b>明示的</b>。ステージ上のプリム階層を、PointInstancer の<b>リレーションシップのターゲット</b>として指定する</li>
<li>点・プロトタイプ・その対応を表すインデックス配列を組み合わせ、<b>数十万</b>の繰り返しをベクトル化した形でコンパクトに扱える</li>
</ul>
<p>シーングラフ インスタンシングと比べると、記述の大半が大きな配列に隠れて人間には読みにくく、<b>リファイン（上書き）もしにくい</b>のが難点です。</p>
<div class="box tip"><span class="lbl">どんなときに使う？</span>インスタンスのオーバーヘッドが再利用の利点を上回るような、<b>大量の単純なもの</b>向け。例：木の葉 100,000 枚。シーングラフ インスタンシングでは <code>Leaf_000001</code>… という instanceable プリムが 10 万個できてしまう。それはシーングラフに本当に必要？ ここでポイントインスタンシングが明らかに勝ちます。</div>

<h3>しくみ：梱包材（packing peanuts）の例</h3>
<p>原典は、箱の中の梱包材ピーナッツを例にします。1箱の量はそれほど多くなくても、シーングラフに<b>列挙したいプリムではない</b>ものです。</p>
<figure class="diagram">
<svg viewBox="0 0 340 170" role="img" aria-label="protoIndices が prototypes の何番目かを指す図">
 <g font-size="10.5" font-family="sans-serif" fill="#1d2330">
  <rect x="8" y="8" width="150" height="58" rx="8" fill="#f1ecff" stroke="#7048e8"/>
  <text x="16" y="26" font-weight="700">prototypes（rel）</text>
  <text x="16" y="44" font-family="monospace">[0] Peanut_01 blue</text>
  <text x="16" y="60" font-family="monospace">[1] Peanut_02 red</text>
  <circle cx="200" cy="38" r="9" fill="#3b82f6"/><circle cx="224" cy="38" r="9" fill="#3b82f6"/><circle cx="248" cy="38" r="9" fill="#3b82f6"/><circle cx="272" cy="38" r="9" fill="#ef4444"/>
  <text x="200" y="66" font-size="10">点0〜2→[0]、点3→[1]</text>
  <rect x="8" y="88" width="324" height="30" rx="8" fill="#e7f5ff" stroke="#1c7ed6"/>
  <text x="16" y="108" font-family="monospace">protoIndices = [0, 0, 0, 1, …]</text>
  <rect x="8" y="128" width="324" height="34" rx="8" fill="#ebfbee" stroke="#2f9e44"/>
  <text x="16" y="149" font-family="monospace" font-size="10">positions / orientations / scales</text>
 </g>
</svg>
<figcaption>どの配列も「点の数」と同じ長さ。i 番目の要素が i 番目の点</figcaption>
</figure>
<p><b>必須</b>のプロパティは3つです。</p>
<ol>
<li><code>prototypes</code>：インスタンスのプロトタイプにするプリム階層を指す<b>リレーションシップ</b></li>
<li><code>protoIndices</code>：インスタンスの宣言。各要素が、点をプロトタイプの番号に対応づける</li>
<li><code>positions</code>：各インスタンスの位置（<b>ローカル空間</b>の点）</li>
</ol>
<p><code>orientations</code>（quath）と <code>scales</code> は<b>任意</b>で、各インスタンスの姿勢を完全に決めるのに使います。<code>ids</code> も任意で、インスタンスの整数 id を明示したいとき用。省略すると <code>protoIndices</code> の要素の番号が id になります（index 0 → id 0）。</p>
<div class="box note"><span class="lbl">ベストプラクティス</span>プロトタイプは PointInstancer の子孫の <b>Scope</b> の下に定義し、その Scope を <b><code>over</code></b> にする。既定の走査で辿られなくなり、「プロトタイプ自体はレンダリング不要」という合図になる。レンダリングしたいのは<b>インスタンス</b>の方。シーングラフ インスタンシングの<b>暗黙の</b>プロトタイプと違い、自分で<b>明示的に</b>定義する。</div>

<h3>問い合わせと上書き</h3>
<p>多くのプロパティは配列なので、個々のインスタンスについて簡単に尋ねる方法はありません。<b>自分で配列にインデックスして</b>調べたり上書きしたりします。</p>
<div class="box warn"><span class="lbl">配列の上書きはオール・オア・ナッシング</span>1点だけ動かしたくても、<code>positions</code> 配列<b>全体</b>を新しいオピニオンとして書き直す必要がある。時間サンプルがあればサンプルごとに全配列。下流での上書きや、レイヤー形式（USDA か USDC か）の判断に影響する。<br><b>変わりつつある点</b>：OpenUSD 25.11 で、配列への<b>疎な編集</b>を表せる <code>VtArrayEdit</code> が追加され、.usda / .usdc に保存できるようになった。ただし値の解決での<b>合成はまだ</b>なので、今のところは全配列を書くのが確実な方法。</div>

<h3>インスタンスの変換の計算順</h3>
<p><code>positions</code> は PointInstancer の<b>ローカル座標</b>での位置です。最終的なワールド位置は、次の順に<b>ローカルな方から</b>掛け合わされます。</p>
<ol>
<li><b>プロトタイプ ルートの変換</b>（最もローカル）</li>
<li><b>インスタンスごとの変換</b>：<code>scales[i]</code> → <code>orientations[i]</code> → <code>positions[i]</code></li>
<li><b>PointInstancer プリム自身の変換</b>（最も外側）</li>
</ol>
<p>だから PointInstancer プリムを動かせば全体が動き、プロトタイプ自身の変換も各インスタンスに反映されます。速度・角速度の扱いを含む詳細は <code>UsdGeomPointInstancer</code> のドキュメントへ。</p>

<h3>演習：JSON から PointInstancer を作る</h3>
<p>シミュレーション アプリからの書き出しを模した JSON（位置・向き・プロトタイプ番号）を読み、箱とパレットの2つのプロトタイプで <code>/World/Scatter</code> に数千のインスタンスを作ります。原典ではこれを usdview の ExCam_01 で確認し、シーングラフ インスタンシングと同じ見た目のまま、<b>1つの PointInstancer プリム</b>にまとまることを見ます。</p>
"""

CH = dict(
    id="8-5", part=8, title="ポイントインスタンシング", title_en="Point Instancing",
    domains=["model", "vis", "pipe"],
    sources=[("Introduction to Point Instancing", "asset-modularity-instancing/authoring-point-instancing/point-instancing-intro.html"), ("Exercise: Authoring Point Instancing", "asset-modularity-instancing/authoring-point-instancing/exercise-authoring-point-instancing.html")],
    learn=[
        "PointInstancer はスキーマベースのインスタンシング",
        "必須の3プロパティ prototypes / protoIndices / positions と任意の orientations / scales / ids",
        "プロトタイプを over の Scope に置く理由",
        "配列の上書きはオール・オア・ナッシング（VtArrayEdit の現状）",
        "インスタンス変換の掛け合わせ順",
    ],
    body=BODY,
    examples=[
        dict(title="演習：author_point_instancer.py（倉庫アセットで再現）", run=True, setup=W.BUILD, files=P.FILES,
             note="原典のスクリプトを、この教材の小さな倉庫アセット（CubeBox / BlockPallet）用にパスだけ変えて実行。JSON は原典の points_export.json そのもの。",
             py=P.AUTHOR + '''
print("instances:", pi.GetInstanceCount())
ids = list(pi.GetProtoIndicesAttr().Get())
print("boxes:", ids.count(0), "| pallets:", ids.count(1))
print("Prototypes in Traverse():", any(p.GetName() == "Prototypes" for p in stage.Traverse()))
print("Prototypes in TraverseAll():", any(p.GetName() == "Prototypes" for p in stage.TraverseAll()))
xf = pi.ComputeInstanceTransformsAtTime(Usd.TimeCode.Default(), Usd.TimeCode.Default())
print("instance 0 at", xf[0].ExtractTranslation())
''', usda_title="できあがり（概略）", usda='''
def PointInstancer "Scatter"
{
    # 0 → CubeBox、1 → BlockPallet
    rel prototypes = [</World/Scatter/Prototypes/CubeBox>,
                      </World/Scatter/Prototypes/BlockPallet>]
    int[] protoIndices = [0, 0, 1, ...]      # 点ごとのプロトタイプ番号
    point3f[] positions = [(416.85, -688.83, -0.06), ...]
    quath[] orientations = [(0.987, 0.001, -0.001, -0.158), ...]

    # over なので既定の走査に出てこない
    over Scope "Prototypes"
    {
        def "CubeBox" (references = @./CubeBox.usda@) { }
        def "BlockPallet" (references = @./BlockPallet.usda@) { }
    }
}
'''),
        dict(title="補足：変換の掛け合わせ順を数値で確かめる", run=True, setup="from pxr import Usd, UsdGeom, Gf, Sdf\n", py='''
stage = Usd.Stage.CreateInMemory()
pi = UsdGeom.PointInstancer.Define(stage, "/PI")
pi.AddTranslateOp().Set(Gf.Vec3d(0, 0, 100))          # ③ PointInstancer 自身
proto = UsdGeom.Xform.Define(stage, "/PI/Prototypes/P")
proto.AddTranslateOp().Set(Gf.Vec3d(1, 0, 0))          # ① プロトタイプ ルート
pi.CreatePrototypesRel().SetTargets([proto.GetPath()])
pi.CreateProtoIndicesAttr([0])
pi.CreateScalesAttr([Gf.Vec3f(2, 2, 2)])              # ② scales
rot = Gf.Rotation(Gf.Vec3d(0, 0, 1), 90).GetQuat()
pi.CreateOrientationsAttr([Gf.Quath(rot)])            # ② orientations（Z 軸 90°）
pi.CreatePositionsAttr([Gf.Vec3f(10, 0, 0)])          # ② positions

m = pi.ComputeInstanceTransformsAtTime(Usd.TimeCode.Default(), Usd.TimeCode.Default())[0]
local = m.Transform(Gf.Vec3d(0, 0, 0))
print("PI local :", Gf.Vec3d(*[round(v, 3) for v in local]))
world = pi.ComputeLocalToWorldTransform(Usd.TimeCode.Default()).Transform(local)
print("world    :", Gf.Vec3d(*[round(v, 3) for v in world]))
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>UsdGeom.PointInstancer.Define(stage, path)</code></td><td>PointInstancer を定義</td></tr>
<tr><td><code>pi.CreatePrototypesRel().SetTargets([...])</code></td><td>プロトタイプを指定（必須）</td></tr>
<tr><td><code>pi.CreateProtoIndicesAttr(list)</code></td><td>点 → プロトタイプ番号（必須）</td></tr>
<tr><td><code>pi.CreatePositionsAttr(list)</code></td><td>位置（必須）</td></tr>
<tr><td><code>CreateOrientationsAttr / CreateScalesAttr / CreateIdsAttr</code></td><td>任意の姿勢・大きさ・id</td></tr>
<tr><td><code>prim.SetSpecifier(Sdf.SpecifierOver)</code></td><td>プロトタイプの Scope を over に</td></tr>
<tr><td><code>pi.ComputeInstanceTransformsAtTime(t, base)</code></td><td>インスタンスごとの変換行列（PI ローカル）</td></tr>
<tr><td><code>pi.GetInstanceCount()</code></td><td>インスタンス数</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="raw", title="🎯 protoIndices を書き換えてみる", desc="点をタップすると、その点の protoIndices の値が 0 ↔ 1 に切り替わります。下の配列も同時に変わります。",
             html="""<svg viewBox="0 0 320 90" id="piSvg" style="width:100%;max-width:340px"></svg><div class="log" id="piLog"></div>""",
             js="""{const ix=[0,0,0,1,0,1,0,0];const S=document.getElementById('piSvg'),L=document.getElementById('piLog');const C=['#3b82f6','#ef4444'];
function draw(){S.innerHTML=ix.map((v,i)=>`<g data-i="${i}" style="cursor:pointer"><rect x="${8+i*38}" y="${v?18:30}" width="30" height="${v?42:30}" rx="${v?2:15}" fill="${C[v]}"/><text x="${23+i*38}" y="84" text-anchor="middle" font-size="11" fill="currentColor">${i}</text></g>`).join('');
L.innerHTML='prototypes = [&lt;CubeBox&gt;, &lt;BlockPallet&gt;]<br>protoIndices = ['+ix.join(', ')+']<br>CubeBox ×'+ix.filter(v=>!v).length+' / BlockPallet ×'+ix.filter(v=>v).length;}
S.addEventListener('click',e=>{const g=e.target.closest('g');if(!g)return;ix[+g.dataset.i]^=1;draw()});draw();}"""),
        dict(kind="sorter", title="🔢 変換の順番（ローカル → 外側）", desc="インスタンスの最終位置を求めるとき、最もローカルに適用されるものから順に並べ替えてください。",
             items=[["prototype root transform", "プロトタイプ ルートの変換"], ["scales[i]", "インスタンスの大きさ"], ["orientations[i]", "インスタンスの向き"], ["positions[i]", "インスタンスの位置"], ["PointInstancer prim transform", "PointInstancer 自身の変換"]]),
    ],
    cards=[
        ["Point instancing", "ポイントインスタンシング", "PointInstancer スキーマで、配列により大量の繰り返しを表す。"],
        ["PointInstancer", "ポイントインスタンサー", "prototypes / protoIndices / positions が必須のプリム型。"],
        ["prototypes (rel)", "プロトタイプのリレーションシップ", "明示的プロトタイプのプリム階層を指す。"],
        ["protoIndices", "プロトタイプ番号の配列", "点ごとに prototypes の何番目を使うか。"],
        ["ids", "インスタンス id", "任意。省略時は protoIndices の要素番号が id。"],
        ["VtArrayEdit", "配列の疎な編集", "25.11 で追加。保存はできるが合成はまだ。"],
    ],
    traps=[
        ("必須は3つ", "prototypes / protoIndices / positions。orientations・scales・ids は任意。"),
        ("Scope を over にする理由", "既定の走査から外し、プロトタイプを描画させないため（def のままだと Traverse に出る）。"),
        ("1点だけの上書きでも全配列", "現状は all-or-nothing。VtArrayEdit は値の解決でまだ合成されない。"),
        ("変換順", "プロトタイプ ルート → scales → orientations → positions → PointInstancer。positions はワールドではなくローカル。"),
        ("ComputeInstanceTransformsAtTime", "PI のローカル空間での行列。PI 自身の変換は含まない（補足・実行確認済み）。"),
    ],
    quiz=[
        dict(d="Data Modeling", en="Which properties are required on a PointInstancer?", ja="PointInstancer で必須のプロパティは？", o=[["positions, orientations, scales", ""], ["prototypes, protoIndices, positions", ""], ["ids, positions, prototypes", ""], ["protoIndices, scales, ids, velocities", "protoIndices, scales, ids, velocities"]], a=1, x=""),
        dict(d="Data Modeling", en="If ids is not authored, how is each instance id determined?", ja="ids を書かない場合、インスタンス id は？", o=[["From the element index in protoIndices", "protoIndices の要素番号"], ["Assigned randomly when the stage opens", "ステージを開くときにランダムで"], ["From the name of each prototype", "各プロトタイプの名前から決まる"], ["They have no ids without that attribute", "その属性がなければ id はない"]], a=0, x=""),
        dict(d="Visualization", en="Why are prototypes placed under a Scope with an 'over' specifier?", ja="プロトタイプを over の Scope の下に置く理由は？", o=[["So they become instanceable prims automatically", "自動で instanceable なプリムにするため"], ["So the prototypes load faster than other prims", "ほかのプリムより速く読み込むため"], ["So default traversals skip them and they don't render", "既定の走査で飛ばされ、直接描画されないように"], ["Because the PointInstancer schema requires a Scope", "PointInstancer スキーマが Scope を求めるから"]], a=2, x="ベストプラクティスであり必須ではない。"),
        dict(d="Content Aggregation", en="For which content is point instancing the clear winner?", ja="ポイントインスタンシングが明らかに勝つのは？", o=[["A few complex robots, each with many moving parts", "可動部の多い複雑なロボットが数台"], ["Shelves that need per-instance edits by path", "パスで個別に編集したい棚"], ["A single hero asset seen up close on screen", "画面に大きく映る1つのヒーローアセット"], ["Huge numbers of simple items, like 100,000 leaves", "葉 10 万枚のような大量の単純なもの"]], a=3, x=""),
        dict(d="Pipeline Development", en="You need to move one point out of 2,000 in a downstream layer. What must you author?", ja="下流レイヤーで 2,000 点のうち1点だけ動かすには？", o=[["The entire positions array", "positions 配列全体"], ["Only that element using positions[5]", "positions[5] だけ"], ["A VtArrayEdit that composes automatically", "自動で合成される VtArrayEdit"], ["An inactiveIds entry", "inactiveIds"]], a=0, x="VtArrayEdit は 25.11 で追加されたが、合成はまだ。"),
        dict(d="Data Modeling", en="In which order are per-instance transforms applied, most local first?", ja="インスタンスごとの変換の適用順（ローカルから）は？", o=[["positions, orientations, scales", ""], ["orientations, scales, positions", ""], ["positions, scales, orientations", ""], ["scales, orientations, positions", ""]], a=3, x="その前にプロトタイプ ルート、最後に PointInstancer 自身。"),
        dict(d="Data Modeling", en="Which transform is applied least locally to a point instance?", ja="ポイントインスタンスに最も外側で適用される変換は？", o=[["The transform on each prototype's root", "各プロトタイプのルートの変換"], ["The per-instance positions[i] value", "インスタンスごとの positions[i]"], ["The PointInstancer prim's own transform", "PointInstancer プリム自身の変換"], ["The per-instance scales[i] value", "インスタンスごとの scales[i]"]], a=2, x=""),
        dict(d="Composition", en="How do point instancing prototypes differ from scenegraph instancing prototypes?", ja="ポイントインスタンシングのプロトタイプは、シーングラフ インスタンシングとどう違う？", o=[["Implicit, generated from composition arcs", "合成アークから暗黙に作られる"], ["Explicit hierarchies targeted by a relationship", "リレーションシップで指す明示的な階層"], ["Hidden under a /__Prototype_N namespace on the stage", "ステージの /__Prototype_N の下に隠れている"], ["Each one stored in its own separate file", "それぞれ別ファイルに保存される"]], a=1, x=""),
        dict(d="Pipeline Development", en="What is the type of the orientations attribute in the Learn OpenUSD example?", ja="原典の例での orientations の型は？", o=[["float3[]", ""], ["matrix4d[]", ""], ["double3[]", ""], ["quath[]", ""]], a=3, x="スクリプトでは Gf.Quath(*vector) で作る。"),
    ],
    summary=[
        "PointInstancer はスキーマベース。点・プロトタイプ・インデックス配列で大量の繰り返しを表す",
        "必須：prototypes（rel）/ protoIndices / positions。任意：orientations / scales / ids",
        "プロトタイプは over の Scope の下に明示的に定義する",
        "配列の上書きは全体単位（VtArrayEdit は合成がまだ）",
        "変換順：プロトタイプ ルート → scales → orientations → positions → PointInstancer",
    ],
    new_terms="ポイントインスタンサー（PointInstancer）／プロトタイプ番号（protoIndices）／配列の疎な編集（VtArrayEdit）",
    next="<p>第8部の5章目。次は <b>8-6 ポイントインスタンスのリファインメントと FAQ</b> です。</p>",
)
