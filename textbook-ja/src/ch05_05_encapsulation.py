"""5-5 カプセル化（Encapsulation）＋演習"""

BODY = r"""
<h3>何に困っていたのか</h3>
<p>赤い箱のアセットを作り、箱のメッシュを <code>/World/Cube</code>、赤いマテリアルを <code>/Looks/Red</code> に置いたとします。自分のファイルで開くと赤く見えますが、ほかのシーンからこのファイルの <code>/World</code> をリファレンスすると、箱は来るのにマテリアルは来ず、白くなります。リファレンスは<b>指定したプリムの下だけ</b>をつなぎ込むからです。</p>
<h3>全体の流れ</h3>
<ol>
<li>リファレンスは、ターゲット（ここでは <code>/World</code>）とその子孫だけを、参照する側のパスへ付け替えて持ち込む</li>
<li>箱のマテリアルの割り当て（リレーションシップ）は <code>/Looks/Red</code> を指している。この場所は持ち込まれた範囲の外なので、付け替え先がない</li>
<li>USD は「参照のスコープ外を指しているので無視する」と警告し、割り当ては効かない</li>
</ol>
<p>対策は、アセットに必要な部品を<b>すべてデフォルトプリムの下に入れる</b>ことです。これをカプセル化と呼びます。</p>

<h3>カプセル化とは</h3>
<p>プリムは<b>カプセル化されている（encapsulated）</b>か<b>されていない（unencapsulated）</b>かのどちらかで、これはリファレンスなどの合成アークに影響します。<b class="k">参照するターゲットのプリムの子孫に入っているプリムは、カプセル化されている</b>＝ターゲットと一緒に参照されます。</p>
<div class="cols2">
<div class="box tip"><span class="lbl">◯ カプセル化（GOOD）</span>Cube も赤いマテリアル（Looks）も <b>World の下</b>。World を参照すれば、マテリアルのバインドも一緒に持ってこられる。</div>
<div class="box warn"><span class="lbl">✕ 非カプセル化（BAD）</span>Looks スコープが World の<b>外</b>。World を参照すると Cube は来るが、マテリアルは新しい文脈に存在しないので<b>バインドが効かない</b>。</div>
</div>
<figure class="diagram">
<svg viewBox="0 0 340 170" role="img" aria-label="カプセル化の良い例と悪い例">
 <g font-size="10.5" font-family="monospace">
  <rect x="5" y="8" width="160" height="120" rx="8" fill="#ebfbee" stroke="#76b900" stroke-width="2"/>
  <text x="15" y="26" fill="#4e7a00" font-family="sans-serif" font-weight="700">GOOD</text>
  <text x="15" y="46" fill="#1d2330">World ★defaultPrim</text>
  <text x="25" y="64" fill="#1d2330">├ Cube</text>
  <text x="35" y="80" fill="#1c7ed6">binding→/World/Looks/Red</text>
  <text x="25" y="98" fill="#1d2330">└ Looks</text>
  <text x="45" y="114" fill="#1d2330">└ RedMaterial</text>
  <rect x="175" y="8" width="160" height="120" rx="8" fill="#fff5f5" stroke="#e03131" stroke-width="2"/>
  <text x="185" y="26" fill="#e03131" font-family="sans-serif" font-weight="700">BAD</text>
  <text x="185" y="46" fill="#1d2330">World ★defaultPrim</text>
  <text x="195" y="64" fill="#1d2330">└ Cube</text>
  <text x="205" y="80" fill="#1c7ed6">binding→/Looks/Red</text>
  <text x="185" y="104" fill="#e03131">Looks（World の外）</text>
  <text x="195" y="120" fill="#e03131">└ RedMaterial</text>
 </g>
 <text x="170" y="150" text-anchor="middle" font-size="11" fill="#1d2330">World を参照すると、BAD 側の RedMaterial は付いてこない</text>
 <text x="170" y="166" text-anchor="middle" font-size="11" fill="#e8590c">→ 「参照のスコープ外を指すターゲット」として無視される</text>
</svg>
<figcaption>図1　アセットの大事な部品はすべてデフォルトプリムの下に入れる</figcaption>
</figure>

<h3>演習のポイント</h3>
<ul>
<li><b>encapsulated_GOOD.usd</b>：すべてのプリムがデフォルトプリム <code>World</code> の下にある</li>
<li><b>unencapsulated_BAD.usd</b>：マテリアルが World の外の <code>Looks</code> にある＝アセットの大事な部品がデフォルトプリムに含まれていない</li>
<li>両方を参照すると、<b>メッシュとマテリアルの両方が来るのは1つだけ</b>。非カプセル化のレイヤーは World をターゲットにしているので、外のマテリアルは来ない</li>
<li>もう1つの失敗：<code>unencapsulated_BAD_02</code> は GOOD のアセットを参照しているが、<b>Cube をソースのプリム</b>にしている（意図されていない使い方）。Cube の階層にマテリアルはないので来ない</li>
<li>ターミナルには合成エラーの警告が出る：「リレーションシップのターゲット &lt;/Looks/RedMaterial&gt; は、&lt;/World/unencapsulated_BAD_01&gt; からの<b>参照のスコープ外</b>を指しているので<b>無視する</b>」</li>
</ul>
<div class="box note"><span class="lbl">学習目標（原典）</span>カプセル化の定義と重要性を説明できる／アセット作成で正しくカプセル化できる／デフォルトプリムを効果的に使って再利用性を上げる。</div>
"""

GOOD = '#usda 1.0\n(\n    defaultPrim = "World"\n)\ndef Xform "World"\n{\n    def Cube "Cube" (\n        prepend apiSchemas = ["MaterialBindingAPI"]\n    )\n    {\n        rel material:binding = </World/Looks/RedMaterial>\n    }\n    def Scope "Looks"\n    {\n        def Material "RedMaterial"\n        {\n        }\n    }\n}\n'
BAD = '#usda 1.0\n(\n    defaultPrim = "World"\n)\ndef Xform "World"\n{\n    def Cube "Cube" (\n        prepend apiSchemas = ["MaterialBindingAPI"]\n    )\n    {\n        rel material:binding = </Looks/RedMaterial>\n    }\n}\ndef Scope "Looks"\n{\n    def Material "RedMaterial"\n    {\n    }\n}\n'

CH = dict(
    id="5-5", part=5, title="カプセル化", title_en="Encapsulation",
    domains=["comp", "agg", "dbg"],
    sources=[("Encapsulation", "creating-composition-arcs/encapsulation/index.html"), ("What Is Encapsulation?", "creating-composition-arcs/encapsulation/what-is-encapsulation.html"), ("Exercise: Experimenting With Encapsulation", "creating-composition-arcs/encapsulation/experimenting-with-encapsulation.html")],
    learn=[
        "カプセル化（Encapsulation）＝参照ターゲットの子孫に入っていること",
        "マテリアルがデフォルトプリムの外にあるとバインドが壊れる",
        "Cube だけを参照するなど、意図しないターゲットでも壊れる",
        "「参照のスコープ外」の警告の読み方",
    ],
    body=BODY,
    examples=[
        dict(title="演習の再現：GOOD と BAD を参照する", run=True, files={"encapsulated_GOOD.usda": GOOD, "unencapsulated_BAD.usda": BAD}, py='''
from pxr import Usd, UsdShade

stage = Usd.Stage.CreateNew("references_encapsulation.usda")
stage.DefinePrim("/World", "Xform")
targets = {
    "encapsulated_GOOD": ("./encapsulated_GOOD.usda", None),
    "unencapsulated_BAD_01": ("./unencapsulated_BAD.usda", None),
    "unencapsulated_BAD_02": ("./encapsulated_GOOD.usda", "/World/Cube"),  # Cube をターゲットに
}
for name, (path, prim_path) in targets.items():
    p = stage.DefinePrim(f"/World/{name}")
    if prim_path:
        p.GetReferences().AddReference(path, prim_path)
    else:
        p.GetReferences().AddReference(path)

for name in targets:
    root = stage.GetPrimAtPath(f"/World/{name}")
    cube = root if root.GetTypeName() == "Cube" else root.GetChild("Cube")
    mat, rel = UsdShade.MaterialBindingAPI(cube).ComputeBoundMaterial()
    print(f"{name:22} bound material: {mat.GetPath() if mat else None}")
''', usda_title="encapsulated_GOOD.usda", usda='''
#usda 1.0
(
    # 参照の入口
    defaultPrim = "World"
)

def Xform "World"
{
    def Cube "Cube" (
        prepend apiSchemas = ["MaterialBindingAPI"]
    )
    {
        # World の中を指す → 参照後も有効
        rel material:binding = </World/Looks/RedMaterial>
    }
    # マテリアルも World の下にカプセル化
    def Scope "Looks"
    {
        def Material "RedMaterial"
        {
        }
    }
}
''', note="BAD の2つでは usd-core が「refers to a path outside the scope of the reference … Ignoring.」の警告を出します（stderr）。"),
    ],
    api_table="""<div class="box note"><span class="lbl">確認に使う API</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>AddReference(path)</code></td><td>defaultPrim をターゲットに参照</td></tr>
<tr><td><code>AddReference(path, "/World/Cube")</code></td><td>特定のプリムをターゲットに（意図しない使い方に注意）</td></tr>
<tr><td><code>UsdShade.MaterialBindingAPI(prim).ComputeBoundMaterial()</code></td><td>実際にバインドされたマテリアル</td></tr>
<tr><td><code>rel.GetTargets()</code></td><td>スコープ外のターゲットは除かれる</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="raw", title="📦 カプセル化チェッカー", desc="マテリアルの置き場所と、参照のターゲットを選ぶと、参照後にバインドが効くかを判定します。",
             html="""<div class="small">RedMaterial の置き場所</div><div class="chips" id="enL"><button type="button" data-v="in">/World/Looks（中）</button><button type="button" data-v="out">/Looks（外）</button></div>
<div class="small">参照のターゲット</div><div class="chips" id="enT"><button type="button" data-v="w">defaultPrim（/World）</button><button type="button" data-v="c">/World/Cube</button></div><div class="log" id="enO"></div>""",
             js="""{let l='out',t='w';const O=document.getElementById('enO');
const d=()=>{document.querySelectorAll('#enL button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===l));document.querySelectorAll('#enT button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===t));
const mp=l==='in'?'/World/Looks/RedMaterial':'/Looks/RedMaterial',scope=t==='w'?'/World':'/World/Cube';const ok=mp.startsWith(scope+'/');
O.innerHTML='参照のスコープ：<code>'+scope+'</code> 以下<br>バインド先：<code>'+mp+'</code><br>'+(ok?'✅ スコープ内 → パスが変換され、マテリアルも一緒に来る':'❌ スコープ外 → <b>Ignoring</b>（バインドが効かない）')};
document.getElementById('enL').addEventListener('click',e=>{const b=e.target.closest('button');if(b){l=b.dataset.v;d()}});document.getElementById('enT').addEventListener('click',e=>{const b=e.target.closest('button');if(b){t=b.dataset.v;d()}});d();}"""),
    ],
    cards=[
        ["Encapsulation", "カプセル化", "参照ターゲットの子孫にすべて入っていること。"],
        ["Unencapsulated", "非カプセル化", "大事な部品がターゲットの外にある状態。"],
        ["Reference scope", "参照のスコープ", "参照ターゲット以下の名前空間。外を指すターゲットは無視。"],
        ["Source prim", "ソースのプリム", "参照で持ってくる側のターゲットプリム。"],
    ],
    traps=[
        ("外を指すリレーションシップは無視", "参照のスコープ外のターゲットは警告つきで無視される（エラーで止まらない）。"),
        ("defaultPrim の下に全部", "マテリアル・ルックも含め、アセットの部品はすべてデフォルトプリムの下へ。"),
        ("ターゲットの選び方", "GOOD なアセットでも Cube だけを参照すればマテリアルは来ない。"),
        ("カプセル化は参照以外にも効く", "リファレンスに限らず、ほかの合成アーク（ペイロードなど）でも同じ考え方。"),
    ],
    quiz=[
        dict(d="Content Aggregation", en="When is a prim considered encapsulated with respect to a reference?", ja="参照に関してプリムがカプセル化されているとは？", o=[["When the reference target is its ancestor", "参照ターゲットが祖先のとき"], ["When it is defined directly in the root layer", "ルートレイヤーで直接定義されているとき"], ["When it has a default value authored", "default 値が書かれているとき"], ["When its specifier is class, not def", "指定子が def でなく class のとき"]], a=0, x="A prim is encapsulated when it is an ancestor of the referenced target prim.（ターゲットの子孫にあること）"),
        dict(d="Debugging and Troubleshooting", en="After referencing an asset, its cube shows no material and the log says the binding target 'refers to a path outside the scope of the reference ... Ignoring.' What is the cause?", ja="参照後マテリアルが付かず、「参照のスコープ外…Ignoring」と出る。原因は？", o=[["The material's file is missing on disk", "マテリアルのファイルがない"], ["The cube mesh has no UV coordinates", "キューブに UV 座標がない"], ["The material sits outside the referenced prim", "マテリアルが参照したプリムの外にある"], ["The stage was opened with payloads unloaded", "ペイロードを外してステージを開いた"]], a=2, x="演習の警告。"),
        dict(d="Content Aggregation", en="What is the best practice for structuring an asset for referencing?", ja="参照されるアセットの構造のベストプラクティスは？", o=[["Put materials at the root of the layer", "マテリアルはレイヤーのルート直下に置く"], ["Put all prims under the default prim", "すべてのプリムをデフォルトプリムの下に置く"], ["Write one file for every single prim", "1プリムごとに1ファイルにする"], ["Avoid setting a default prim at all", "デフォルトプリムを設定しない"]], a=1, x="encapsulated_GOOD は全部 World の下。"),
        dict(d="Composition", en="A well-encapsulated asset is referenced with primPath '/World/Cube'. Does the material come along?", ja="カプセル化された良いアセットを '/World/Cube' をターゲットに参照。マテリアルは来る？", o=[["Yes, materials always come along", "はい、マテリアルは常についてくる"], ["Only if it is brought in as a payload", "ペイロードで持ち込んだときだけ"], ["Only when viewed in usdview", "usdview で見たときだけ持ち込まれる"], ["No, it is outside the Cube's subtree", "いいえ、Cube のサブツリー外にある"]], a=3, x="unencapsulated_BAD_02 の例。"),
        dict(d="Composition", en="How does USD treat a relationship target that points outside the referenced scope?", ja="参照のスコープ外を指すリレーションシップのターゲットを USD はどう扱う？", o=[["Raises an exception and stops", "例外で停止"], ["Copies the target into the scope", "スコープ内にコピー"], ["Ignores it and reports a warning", "警告を出して無視"], ["Converts it to an internal reference", "内部リファレンスに変換"]], a=2, x="... Ignoring."),
        dict(d="Content Aggregation", en="In unencapsulated_BAD.usd, where is the material?", ja="unencapsulated_BAD.usd でマテリアルはどこにある？", o=[["Under /Looks, outside the default prim", "/Looks（デフォルトプリムの外）"], ["Under /World/Looks, inside the default prim", "/World/Looks（デフォルトプリムの中）"], ["Inside a variant of the default prim", "デフォルトプリムのバリアントの中"], ["Inside a payload of the cube prim", "キューブのペイロードの中"]], a=0, x="A key part of this asset is not included under the default prim."),
        dict(d="Debugging and Troubleshooting", en="Which API confirms which material is actually bound after composition?", ja="合成後に実際にバインドされたマテリアルを確かめる API は？", o=[["UsdShade.Material.Get(stage, prim.GetPath()).GetSurface()", ""], ["UsdShade.MaterialBindingAPI(prim).ComputeBoundMaterial()", ""], ["prim.GetRelationship('material:binding').GetTargets()", ""], ["UsdGeom.Mesh(prim).GetDisplayColorAttr().Get()", ""]], a=1, x="2-6 でも使った API。"),
        dict(d="Composition", en="Why does encapsulation matter for path translation?", ja="カプセル化がパスの変換に関係するのはなぜ？", o=[["Paths are never remapped by references", "リファレンスはパスを変換しない"], ["Absolute paths are always kept as written", "絶対パスは常に書いたまま残る"], ["It does not matter for path translation at all", "パスの変換にはまったく関係ない"], ["Only paths inside the referenced scope remap", "参照スコープ内のパスだけが変換される"]], a=3, x="スコープ外のパスは写す先がないため無視される。"),
    ],
    summary=[
        "カプセル化＝参照ターゲット（通常 defaultPrim）の子孫にすべて入っていること",
        "マテリアルが外にあると、参照後にバインドが効かない",
        "意図しないターゲット（Cube だけ）を参照しても壊れる",
        "スコープ外のターゲットは警告つきで無視される",
        "アセットはデフォルトプリムの下に全部入れる",
    ],
    new_terms="カプセル化（Encapsulation）／参照のスコープ（Reference scope）",
    next="<p>第5部の5章目。次は <b>5-6 バリアントセット（Variant Sets）</b>です。</p>",
)
