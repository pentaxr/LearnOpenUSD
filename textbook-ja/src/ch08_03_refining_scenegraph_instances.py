"""8-3 シーングラフ・インスタンスのリファインメント（編集可能性・非インスタンス化・バリアント・階層的）"""
import importlib.util
from pathlib import Path
_s = importlib.util.spec_from_file_location("_warehouse", Path(__file__).with_name("_warehouse.py"))
W = importlib.util.module_from_spec(_s); _s.loader.exec_module(W)

BODY = r"""
<h3>何に困っていたのか</h3>
<p>インスタンスは中身を共有しているので、1万個の箱のうち1個だけ色を変える、ということがそのままではできません。でも現場では「この棚の箱だけラベルを変えたい」「1つだけ壊れた箱にしたい」が必ず出てきます。この章と次の章は、<b>共有の利点をなるべく保ったまま、一部だけ変える</b>方法（リファインメント）を扱います。</p>

<h3>インスタンスの編集可能性（Instance editability）</h3>
<p>インスタンシングの性能は、<b>インスタンスを編集できない</b>ことから生まれます。疎な上書きというスーパーパワーを制限する代わりに性能を得るのです。3つのルール：</p>
<div class="scroll-x"><table>
<tr><th>対象</th><th>編集</th><th>原典の例</th></tr>
<tr><td>プロトタイプ</td><td>❌ ランタイムのデータモデル</td><td>ツリーに見える <code>/__Prototype_01</code> に <code>over</code> を書いても、実際のプロトタイプとは無関係な<b>宙に浮いた上書き</b>になる</td></tr>
<tr><td>インスタンスプロキシ</td><td>❌ ローカルなオピニオンは捨てられる</td><td><code>/World/RobotArm_01/joint_1</code> の rotateX</td></tr>
<tr><td>instanceable プリム</td><td>✅</td><td><code>/World/RobotArm_01</code> の <code>xformOp:translate = (10, 0, 20)</code></td></tr>
</table></div>
<p>演習では、プロキシ（箱のデカール）の visibility を <code>Set</code> すると「<b>authoring to an instance proxy is not allowed</b>」のエラー。一方 instanceable プリム（箱）の translate を +20 しても問題なく動きます。可視性や active なども instanceable プリムに書けます。usdview の Interpreter では <code>usdviewApi.property</code> / <code>usdviewApi.prim</code> で選択中のものにアクセスできます。</p>

<h3>リファインメントとは</h3>
<p>バリエーションが要るならインスタンシングを諦めるしかない？ そうとは限りません。インスタンスは編集できなくても<b>リファイン</b>できます。リファインメントとは、instanceable プリムへの許された編集で、次のどちらかの効果を持つもの：</p>
<ol><li>編集がインスタンスに<b>自然に継承</b>される</li><li>編集がそのインスタンスの<b>合成を変え</b>、<b>新しいプロトタイプ</b>の作成を引き起こす</li></ol>
<p>主な手法：<b>非インスタンス化</b>／<b>階層的リファインメント</b>（primvar・xformOp・可視性）／<b>バリアントセット</b>／<b>アドホックなアーク</b>／<b>ブロードキャスト</b>（後ろ2つは 8-4）。</p>

<h3>① 非インスタンス化（Deinstancing）</h3>
<ul>
<li>最も簡単：そのインスタンスだけ <code>instanceable = false</code> にして、子孫を自由に上書きする（強いレイヤーで）</li>
<li>合成とモジュール型の再利用の性能の利点はそのまま。失うのはそのコピーの<b>インスタンシングの利点だけ</b></li>
<li>1つだけ特別扱いしたいなら妥当。多くのコピーを非インスタンス化したくなったら、他の手法を検討。複雑さは非インスタンス化した数に<b>線形に</b>増える</li>
<li>同じ上書きを複数にするなら、共有できる新しいプロトタイプを作る手法の方が良い</li>
</ul>

<h3>② バリアントセットによるリファインメント</h3>
<ul>
<li>バリアントセットは合成の一部なので、<b>選択はプロトタイプを決めるときに評価</b>される。選択の違いに応じて OpenUSD が追加のプロトタイプを作る</li>
<li>バリアントセットを<b>instanceable プリム（アセットのルート）に置く</b>と、インスタンス化したままでも選択を変えられる。6-4 の<b>アセットのパラメーター化</b>と相性が良い</li>
<li>例：箱の 50% が open、50% が closed → プロトタイプは1つから2つになるが、全部インスタンスのまま</li>
<li>演習：<code>statusVariant</code> を <code>allocated</code> にすると出荷ラベルが付き、カスタム属性 <code>status</code> が "ALLOCATED" に。名前でなく属性で状態を問い合わせられる</li>
<li>非インスタンス化よりプリム数が少なく、<b>何個 allocated にしてもプリム数は増えない</b>（スケールする）。少しの先読みと計画で、非インスタンス化と同じくらい簡単に、最適化を失わずに済む</li>
</ul>

<h3>③ 階層的リファインメント（Hierarchical refinement）</h3>
<p>祖先プリムに<b>継承されるプロパティ</b>を書いてインスタンスを調整します。<b>新しいプロトタイプを作らない</b>のが重要な点です。</p>
<ul>
<li><b>xformOps</b>：祖先を動かす・回す・拡大すると、子孫のインスタンスすべてに効く</li>
<li><b>可視性（Visibility）</b>：祖先を invisible にすれば子孫のインスタンスも隠れる</li>
<li><b>primvar</b>：階層を下へ継承される。instanceable プリム（や祖先）に書いた値を、インスタンスのサブグラフ内のマテリアルが読める</li>
</ul>
<p>演習：箱のマテリアルの <code>UsdPrimvarReader_cleanness</code> が <code>primvars:cleanness</code> を読み、<code>UsdPreviewSurface</code> の <code>inputs:occlusion</code> につながっている（0 に近いほど暗い＝倉庫に長く置かれた箱を表せる）。2つの箱に 0.8 と 0.6 を設定 → 暗くなるが、<b>プリム数もプロトタイプ数も変わらない</b>。primvar は多様さを出す非常に軽い手段です。</p>

<div class="scroll-x"><table>
<tr><th>原典の統計</th><th>Prims</th><th>Instances</th><th>Prototypes</th></tr>
<tr><td>Instancing</td><td>1711</td><td>1450</td><td>3</td></tr>
<tr><td>1 De-instanced Box</td><td>1741</td><td>1449</td><td>3</td></tr>
<tr><td>2 De-instanced Boxes</td><td>1771</td><td>1448</td><td>3</td></tr>
<tr><td>2 Allocated Variant Boxes</td><td>1737</td><td>1450</td><td>4</td></tr>
<tr><td>Primvar Refinement</td><td>1711</td><td>1450</td><td>3</td></tr>
</table></div>
"""

CH = dict(
    id="8-3", part=8, title="インスタンスの編集とリファインメント", title_en="Refining Scenegraph Instances",
    domains=["agg", "comp", "dbg"],
    sources=[("Refining Scenegraph Instances", "asset-modularity-instancing/refining-scenegraph-instances/index.html"), ("Introduction to Scenegraph Instance Refinement", "asset-modularity-instancing/refining-scenegraph-instances/scenegraph-instance-refinement.html"), ("Deinstancing Refinement", "asset-modularity-instancing/refining-scenegraph-instances/scenegraph-deinstance-refinement.html"), ("Refinement Using Variant Sets", "asset-modularity-instancing/refining-scenegraph-instances/scenegraph-variant-set-refinement.html"), ("Hierarchical Refinement", "asset-modularity-instancing/refining-scenegraph-instances/scenegraph-hierarchical-refinement.html")],
    learn=[
        "編集可能性の3つのルール（プロトタイプ・プロキシ・instanceable プリム）",
        "リファインメントの2つの効果（継承される／新しいプロトタイプ）",
        "非インスタンス化：簡単だが数に比例してコスト増",
        "バリアントセット：プロトタイプが増えるがスケールする",
        "階層的リファインメント：primvar・xformOp・可視性はプロトタイプを増やさない",
    ],
    body=BODY,
    examples=[
        dict(title="演習：プロキシは編集できず、instanceable プリムはできる", run=True, setup=W.BUILD, py='''
instance_components(True)
box = stage.GetPrimAtPath(BOX)
decal = box.GetChild("SM_CubeBox_Decal_01")
try:
    decal.GetAttribute("visibility").Set(UsdGeom.Tokens.invisible)   # プロキシへの書き込み
except Exception as e:
    msg = [l for l in str(e).splitlines() if "instance proxy" in l]
    print("ERROR:", msg[0].split(": ", 1)[-1][-80:] if msg else str(e)[:80])

translate = UsdGeom.XformCommonAPI(box)
t = box.GetAttribute("xformOp:translate").Get()
translate.SetTranslate((t[0], t[1], t[2] + 20.0))                  # ルートへの書き込み
print("box translate:", box.GetAttribute("xformOp:translate").Get())
'''),
        dict(title="演習：非インスタンス化・バリアント・primvar の統計を比べる", run=True, setup=W.BUILD, py='''
instance_components(True)
stats("Instancing")
box1, box2 = stage.GetPrimAtPath(BOX), stage.GetPrimAtPath(BOX2)

# ① 非インスタンス化して子孫を編集
for b in (box1, box2):
    b.SetInstanceable(False)
    b.GetChild("SM_CubeBox_Decal_01").GetAttribute("visibility").Set(UsdGeom.Tokens.invisible)
stats("2 de-instanced boxes")
for b in (box1, box2):            # 元に戻す
    b.SetInstanceable(True)

# ② バリアントの選択
for b in (box1, box2):
    b.GetVariantSet("statusVariant").SetVariantSelection("allocated")
stats("2 allocated variant boxes")
print("status:", box1.GetAttribute("status").Get())
for b in (box1, box2):
    b.GetVariantSet("statusVariant").ClearVariantSelection()

# ③ primvar（階層的リファインメント）
box1.GetAttribute("primvars:cleanness").Set([0.8])
box2.GetAttribute("primvars:cleanness").Set([0.6])
stats("primvar refinement")
''', usda_title="リファインメントの書き方（抜粋）", usda='''
over "CubeBox_18" (
    # ② バリアント選択 → 新しいプロトタイプ
    variants = {
        string statusVariant = "allocated"
    }
)
{
    # ③ instanceable プリムの primvar → 継承され、プロトタイプは増えない
    float[] primvars:cleanness = [0.8]
}

over "CubeBox_17" (
    # ① 非インスタンス化 → 子孫も編集可能に
    instanceable = false
)
{
    over "SM_CubeBox_Decal_01"
    {
        token visibility = "invisible"
    }
}
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>手法</th><th>API</th><th>プロトタイプ</th></tr>
<tr><td>非インスタンス化</td><td><code>prim.SetInstanceable(False)</code></td><td>増えない（インスタンスが減り、プリムが増える）</td></tr>
<tr><td>バリアント</td><td><code>prim.GetVariantSet(name).SetVariantSelection(v)</code></td><td>選択の組み合わせごとに増える</td></tr>
<tr><td>primvar</td><td><code>UsdGeom.PrimvarsAPI(prim).CreatePrimvar(...)</code> / <code>attr.Set</code></td><td>増えない</td></tr>
<tr><td>xformOp・可視性</td><td><code>XformCommonAPI</code> / <code>Imageable.MakeInvisible()</code></td><td>増えない</td></tr>
<tr><td>usdview</td><td><code>usdviewApi.prim</code> / <code>usdviewApi.property</code></td><td>選択中のプリム・属性</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="raw", title="🛠️ その編集、できる？", desc="編集する対象を選ぶと、結果を表示します。",
             html="""<div class="chips" id="edM"><button type="button" data-v="0">/__Prototype_01 に over</button><button type="button" data-v="1">プロキシ joint_1 の rotateX</button><button type="button" data-v="2">RobotArm_01 の translate</button><button type="button" data-v="3">RobotArm_01 の primvars:arm_color</button><button type="button" data-v="4">RobotArm_01 のバリアント選択</button><button type="button" data-v="5">RobotArm_01 を instanceable=false にして joint_1</button></div><div class="log" id="edO"></div>""",
             js="""{const R=[['❌','プロトタイプはランタイムのデータモデル。無関係な宙に浮いた上書きになる'],['❌','プロキシは不変。ローカルなオピニオンは捨てられる（Python で Set するとエラー）'],['✅','instanceable プリムは編集可能。インスタンスごとの位置'],['✅ プロトタイプ増えず','階層的リファインメント。マテリアルが継承された primvar を読む'],['✅ プロトタイプ増える','合成が変わるので、選択の組ごとに新しいプロトタイプ'],['✅ インスタンス減る','非インスタンス化。そのコピーだけインスタンシングの利点を失う']];
const O=document.getElementById('edO');document.getElementById('edM').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;document.querySelectorAll('#edM button').forEach(x=>x.setAttribute('aria-pressed',x===b));const r=R[+b.dataset.v];O.innerHTML='<b>'+r[0]+'</b>：'+r[1]});}"""),
    ],
    cards=[
        ["Instance editability", "インスタンスの編集可能性", "プロトタイプとプロキシは不変、instanceable プリムは可変。"],
        ["Refinement", "リファインメント", "instanceable プリムへの許された編集。継承されるか、新プロトタイプを作る。"],
        ["Deinstancing", "非インスタンス化", "instanceable=false にして自由に編集。"],
        ["Variant set refinement", "バリアントによるリファインメント", "選択の違いで新しいプロトタイプ。スケールする。"],
        ["Hierarchical refinement", "階層的リファインメント", "祖先の xformOp・可視性・primvar。プロトタイプを増やさない。"],
        ["Dangling override", "宙に浮いた上書き", "実在しないパス（/__Prototype_01 など）への over。"],
    ],
    traps=[
        ("/__Prototype に over しない", "ツリーに見えるのは参照用。実際のプロトタイプとは無関係。"),
        ("プロキシへの Set はエラー", "authoring to an instance proxy is not allowed。"),
        ("非インスタンス化は線形にコスト増", "多いならバリアントなど他の手法を。"),
        ("バリアントはプロトタイプが増える", "が、選択を増やしてもプリム数は増えない。"),
        ("primvar は最軽量", "プリム数もプロトタイプ数も変わらない。"),
        ("全部インスタンス化する必要はない", "非インスタンス化は簡単で正当な選択肢。"),
    ],
    quiz=[
        dict(d="Content Aggregation", en="Which of the following is editable in a scenegraph instance?", ja="シーングラフ・インスタンスで編集できるのは？", o=[["Instance proxies", "インスタンスプロキシ"], ["The prototype", "プロトタイプ"], ["The instanceable prim", "instanceable プリム"], ["/__Prototype_01 in the tree view", "ツリーの /__Prototype_01"]], a=2, x=""),
        dict(d="Debugging and Troubleshooting", en="Setting visibility on a prim inside an instance raises 'authoring to an instance proxy is not allowed'. Which fix gives full editability for that one copy?", ja="インスタンス内のプリムの visibility を設定すると「instance proxy への書き込みは不可」。その1つだけ完全に編集したい。どうする？", o=[["Edit the prim under /__Prototype_1 instead", "代わりに /__Prototype_1 の下のプリムを編集"], ["Set instanceable = false on its root (deinstance)", "ルートを instanceable = false に"], ["Mute the layer that authors instanceable on it", "instanceable を書いたレイヤーをミュートする"], ["Move the visibility edit into a payload", "可視性の編集をペイロードの中へ移す"]], a=1, x=""),
        dict(d="Content Aggregation", en="Which refinement technique does NOT create new prototypes?", ja="新しいプロトタイプを作らないリファインメントは？", o=[["Hierarchical refinement with primvars", "primvar による階層的な調整"], ["Changing a variant selection on it", "バリアント選択の変更"], ["Adding ad hoc references to it", "アドホックなリファレンスの追加"], ["Broadcasting through a new class", "新しいクラスによるブロードキャスト"]], a=0, x=""),
        dict(d="Content Aggregation", en="Two boxes switch statusVariant to 'allocated'. What happens to prototype count compared with basic instancing (3)?", ja="2つの箱の statusVariant を allocated に。プロトタイプ数（元は3）は？", o=[["3", ""], ["5", ""], ["2", ""], ["4", ""]], a=3, x="原典の表：2 Allocated Variant Boxes = 4。補足・実行確認済み。"),
        dict(d="Content Aggregation", en="Why does variant set refinement scale better than deinstancing?", ja="バリアントがリファインメントとして非インスタンス化よりスケールするのはなぜ？", o=[["Variants take no memory once they are selected", "選択したバリアントはメモリを使わない"], ["Many boxes can switch without raising the prim count", "多くの箱が切り替えてもプリム数が増えない"], ["It removes every prototype from the stage entirely", "ステージからすべてのプロトタイプを取り除く"], ["It turns off composition for those boxes", "その箱の合成を止める"]], a=1, x=""),
        dict(d="Composition", en="Where should variant sets be placed so they can still be selected when an asset is instanced?", ja="インスタンス化されても選択を変えられるよう、バリアントセットはどこに置く？", o=[["On the instanceable prim (asset root)", "instanceable プリム（ルート）"], ["On a deep descendant inside the asset", "アセット内の深い階層の子孫"], ["In the session layer of the stage", "ステージのセッションレイヤー"], ["On the generated prototype prim", "生成されたプロトタイプのプリム"]], a=0, x=""),
        dict(d="Visualization", en="Which properties are commonly used for hierarchical refinement?", ja="階層的リファインメントによく使うプロパティは？", o=[["points, normals and face counts", "points・normals・面の数"], ["kind, active and instanceable", "kind・active・instanceable"], ["subLayers and layer offsets", "subLayers とレイヤーオフセット"], ["xformOps, visibility and primvars", "xformOp・可視性・primvar"]], a=3, x=""),
        dict(d="Content Aggregation", en="What are the two possible effects of a refinement edit on an instanceable prim?", ja="instanceable プリムへのリファインメントが持つ2つの効果は？", o=[["Edits the prototype, or deletes it outright", "プロトタイプを編集するか、削除する"], ["Flattens the stage, or mutes the layer", "ステージをフラット化するか、レイヤーをミュート"], ["Inherited by the instance, or a new prototype", "インスタンスに継承されるか、新しいプロトタイプになる"], ["None; edits on instances are discarded", "なし（インスタンスへの編集は捨てられる）"]], a=2, x=""),
        dict(d="Debugging and Troubleshooting", en="A developer authors over \"__Prototype_01\" to change a color. What is the result?", ja="色を変えるために over \"__Prototype_01\" を書いた。結果は？", o=[["Every instance of the asset changes color", "アセットの全インスタンスの色が変わる"], ["A dangling override unrelated to the prototype", "プロトタイプと無関係な宙に浮いた上書き"], ["An error, and the stage fails to open", "エラーになり、ステージが開けない"], ["The prototype is deinstanced automatically", "プロトタイプが自動で非インスタンス化される"]], a=1, x=""),
    ],
    summary=[
        "プロトタイプとプロキシは不変、instanceable プリムは可変",
        "リファインメント＝instanceable プリムへの編集（継承される／新プロトタイプ）",
        "非インスタンス化：簡単。数に比例してコスト増",
        "バリアント：プロトタイプは増えるがプリム数は増えにくくスケールする",
        "primvar・xformOp・可視性：プロトタイプを増やさない最軽量の手段",
    ],
    new_terms="非インスタンス化（Deinstancing）／階層的リファインメント（Hierarchical refinement）／宙に浮いた上書き（Dangling override）",
    next="<p>第8部の3章目。次は <b>8-4 アドホックなアークとブロードキャスト</b>です。</p>",
)
