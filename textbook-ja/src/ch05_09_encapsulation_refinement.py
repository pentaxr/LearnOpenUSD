"""5-9 カプセル化とリファインメント（Encapsulation and Refinement）＋演習"""

BODY = r"""
<h3>何に困っていたのか</h3>
<p>inherits や specializes で「まとめて変える」とき、変えたい範囲は2通りあります。「作品中の全部のキューブ」と、「このピラミッドの中のキューブだけ」です。どちらになるかは、継承元のクラスをアセットの<b>どこに置いたか</b>で決まります。この章は、その置き場所と範囲の関係を扱います。</p>
<h3>全体の流れ</h3>
<ol>
<li>クラスをデフォルトプリムの<b>外</b>（<code>/_cube_asset</code>）に置くと、参照してもパスが変わらない。どのピラミッドのキューブも同じ <code>/_cube_asset</code> を見るので、そこへの上書きは<b>全部</b>に届く</li>
<li>クラスをデフォルトプリムの<b>内側</b>（<code>/Pyramid/_local_cube</code>）に置くと、参照するたびに <code>/World/cube_pyramid_01/_local_cube</code> のようにパスが付け替わる。ピラミッドごとに別のクラスになるので、上書きは<b>そのピラミッドだけ</b>に届く</li>
</ol>

<h3>ソースプリムはカプセル化の内側？外側？</h3>
<p>inherits と specializes は、どちらも<b>カプセル化された（encapsulated）</b>プリムと<b>カプセル化されていない（unencapsulated）</b>プリムの両方をソースプリムにできます。どちらを選ぶかで、継承先のプリムが<b>別のレイヤースタックへ参照されたとき</b>のブロードキャストの届き方が変わります。</p>
<p class="small">補足：「カプセル化」は 5-5 で学んだとおり、参照されるのはデフォルトプリム（またはターゲット）の階層だけで、その外は持ち込まれない、という性質です。</p>

<div class="cols2">
<div class="box tip"><span class="lbl">グローバル リファインメント（Global refinement）</span>ソースが<b>カプセル化の外</b>（例 <code>/_cube_asset</code>）。参照されても<b>パスが変わらない（re-path されない）</b>。シーンで <code>/_cube_asset</code> を上書きすると、<b>すべての</b>継承先に届く。</div>
<div class="box note"><span class="lbl">ローカル リファインメント（Local refinement）</span>ソースが<b>カプセル化の内側</b>（例 <code>/Pyramid/_local_cube</code>）。参照されると<b>パスが付け替えられる</b>（<code>/World/cube_pyramid_01/_local_cube</code>）。上書きは<b>その参照の中だけ</b>に届く。</div>
</div>

<figure class="diagram">
<svg viewBox="0 0 340 200" role="img" aria-label="グローバルとローカルのリファインメント">
 <g font-size="10.5">
  <rect x="6" y="6" width="328" height="34" rx="8" fill="#f3f0ff" stroke="#7048e8"/>
  <text x="170" y="20" text-anchor="middle" fill="#7048e8" font-family="monospace">class "_cube_asset"</text>
  <text x="170" y="34" text-anchor="middle" fill="#1d2330">パスが変わらない → 全ピラミッドの全キューブへ</text>
  <rect x="6" y="56" width="158" height="138" rx="8" fill="#fff" stroke="#adb5bd"/>
  <text x="85" y="72" text-anchor="middle" font-weight="700" fill="#1d2330">cube_pyramid_01</text>
  <rect x="16" y="80" width="138" height="30" rx="6" fill="#e3fafc" stroke="#1098ad" stroke-width="2"/>
  <text x="85" y="99" text-anchor="middle" fill="#0b7285" font-family="monospace" font-size="9.5">_local_cube（ここを上書き）</text>
  <text x="85" y="135" text-anchor="middle" font-size="18">🟦🟦🟦</text>
  <text x="85" y="160" text-anchor="middle" fill="#0b7285">シアンになる</text>
  <rect x="176" y="56" width="158" height="138" rx="8" fill="#fff" stroke="#adb5bd"/>
  <text x="255" y="72" text-anchor="middle" font-weight="700" fill="#1d2330">cube_pyramid_02</text>
  <rect x="186" y="80" width="138" height="30" rx="6" fill="#f8f9fa" stroke="#adb5bd"/>
  <text x="255" y="99" text-anchor="middle" fill="#5b6475" font-family="monospace" font-size="9.5">_local_cube（別のパス）</text>
  <text x="255" y="135" text-anchor="middle" font-size="18">🟥🟥🟥</text>
  <text x="255" y="160" text-anchor="middle" fill="#5b6475">影響なし</text>
  <path d="M120 40 L85 56 M220 40 L255 56" stroke="#7048e8" stroke-dasharray="3 3"/>
 </g>
</svg>
<figcaption>図1　外側のクラスは全体に、内側のクラスは参照ごとに効く</figcaption>
</figure>

<h3>演習の構成</h3>
<ul>
<li><code>cube.usd</code>：キューブが class <code>_cube_asset</code> を継承</li>
<li><code>cube_pyramid.usd</code>：class <code>_local_cube</code> を持ち、各キューブは <code>_cube_asset</code> に加えて <code>_local_cube</code> も継承</li>
<li><code>global_refinement.usd</code>：<code>/_cube_asset</code> を上書きしてマゼンタ → <b>全キューブがマゼンタ</b></li>
<li><code>local_refinement.usd</code>：<code>/World/cube_pyramid_01/_local_cube</code> をシアンに → <b>cube_pyramid_01 のキューブだけ</b>シアン。ほかのピラミッドはそのまま</li>
</ul>
<div class="box tip"><span class="lbl">この先</span>inherits / specializes は、<b>インスタンシング</b>と組み合わせるとさらに役立ちます。第8部で詳しく扱います。</div>
"""

SETUP = '''
from pxr import Usd, Sdf

# cube.usda：キューブが外側の class を継承
cube = Sdf.Layer.CreateNew("cube.usda")
cube.ImportFromString("""#usda 1.0
(
    defaultPrim = "Cube"
)
def Cube "Cube" (
    prepend inherits = </_cube_asset>
)
{
    custom string color = "red"
}
class "_cube_asset"
{
}
""")
cube.Save()

# cube_pyramid.usda：内側に class _local_cube、各キューブが両方を継承
pyr = Usd.Stage.CreateNew("cube_pyramid.usda")
pyr.SetDefaultPrim(pyr.DefinePrim("/Pyramid", "Xform"))
local = pyr.CreateClassPrim("/Pyramid/_local_cube")
for i in (1, 2, 3):
    c = pyr.DefinePrim(f"/Pyramid/cube_0{i}")
    c.GetReferences().AddReference("./cube.usda")
    c.GetInherits().AddInherit(local.GetPath())
pyr.Save()

def scene():
    st = Usd.Stage.CreateInMemory()
    for n in (1, 2):
        st.DefinePrim(f"/World/cube_pyramid_0{n}").GetReferences().AddReference("./cube_pyramid.usda")
    return st

def show(st):
    for n in (1, 2):
        cols = [st.GetPrimAtPath(f"/World/cube_pyramid_0{n}/cube_0{i}").GetAttribute("color").Get() for i in (1, 2, 3)]
        print(f"pyramid_0{n}:", cols)
'''

CH = dict(
    id="5-9", part=5, title="カプセル化とリファインメント", title_en="Encapsulation and Refinement",
    domains=["comp", "agg"],
    sources=[("Encapsulation and Refinement", "creating-composition-arcs/inherits-specializes/encapsulation-refinement.html"), ("Exercise: Experimenting With Encapsulation and Refinement", "creating-composition-arcs/inherits-specializes/experimenting-with-encapsulation-refinement.html")],
    learn=[
        "inherits / specializes のソースは、カプセル化の内側にも外側にも置ける",
        "グローバル リファインメント：外側のソースはパスが変わらず全体に効く",
        "ローカル リファインメント：内側のソースは参照時に付け替えられ、その参照の中だけに効く",
        "usd-core で両方を再現する",
    ],
    body=BODY,
    examples=[
        dict(title="グローバル リファインメント：/_cube_asset を上書き", run=True, py=SETUP + '''
g = scene()
g.OverridePrim("/_cube_asset").CreateAttribute("color", Sdf.ValueTypeNames.String).Set("magenta")
show(g)
''', usda_title="global_refinement.usda（抜粋）", usda='''
def "World"
{
    def "cube_pyramid_01" (
        prepend references = @./cube_pyramid.usda@
    )
    {
    }
}

# 外側のクラス：パスは参照後も同じ
over "_cube_asset"
{
    # 全ピラミッドの全キューブへ届く
    custom string color = "magenta"
}
'''),
        dict(title="ローカル リファインメント：参照の中のクラスを上書き", run=True, py=SETUP + '''
l = scene()
l.OverridePrim("/World/cube_pyramid_01/_local_cube").CreateAttribute(
    "color", Sdf.ValueTypeNames.String).Set("cyan")
show(l)
''', usda_title="local_refinement.usda（抜粋）", usda='''
def "World"
{
    def "cube_pyramid_01" (
        prepend references = @./cube_pyramid.usda@
    )
    {
        # 付け替え後のパス /World/cube_pyramid_01/_local_cube
        over "_local_cube"
        {
            # このピラミッドの中だけに届く
            custom string color = "cyan"
        }
    }
}
'''),
        dict(title="補足：参照後の継承先パスを確かめる", run=True, py=SETUP + '''
st = scene()
prim = st.GetPrimAtPath("/World/cube_pyramid_02/cube_01")
# 合成後のプリムインデックスから、inherits のノードを列挙
def walk(node):
    if node.arcType == Pcp.ArcTypeInherit:
        print("inherit:", node.path, "in", node.layerStack.identifier.rootLayer.GetDisplayName())
    for ch in node.children:
        walk(ch)
from pxr import Pcp
walk(prim.GetPrimIndex().rootNode)
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>stage.CreateClassPrim("/Pyramid/_local_cube")</code></td><td>カプセル化された（内側の）クラス</td></tr>
<tr><td><code>stage.CreateClassPrim("/_cube_asset")</code></td><td>カプセル化されていない（外側の）クラス</td></tr>
<tr><td><code>stage.OverridePrim(path)</code></td><td>どちらのクラスを上書きするかで、届く範囲が変わる</td></tr>
<tr><td><code>prim.GetPrimIndex().rootNode</code></td><td>合成のノードをたどる（補足、5-11 でも使う）</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="raw", title="🎯 どのパスを上書きする？", desc="上書きするパスを選ぶと、2つのピラミッドのキューブの色が変わります。",
             html="""<div class="chips" id="rfM"><button type="button" data-v="g">/_cube_asset</button><button type="button" data-v="l1">/World/cube_pyramid_01/_local_cube</button><button type="button" data-v="l2">/World/cube_pyramid_02/_local_cube</button><button type="button" data-v="n">なし</button></div><div id="rfS" style="display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:10px"></div><div class="log" id="rfO"></div>""",
             js="""{let m='l1';const S=document.getElementById('rfS'),O=document.getElementById('rfO');
const R={g:['🟪🟪🟪','🟪🟪🟪','<b>グローバル</b>：外側のクラスはパスが変わらないので、全ピラミッドに届く'],l1:['🟦🟦🟦','🟥🟥🟥','<b>ローカル</b>：pyramid_01 の中のクラスだけ。pyramid_02 は別のパス'],l2:['🟥🟥🟥','🟦🟦🟦','<b>ローカル</b>：pyramid_02 の中だけ'],n:['🟥🟥🟥','🟥🟥🟥','cube.usd の既定色']};
const d=()=>{document.querySelectorAll('#rfM button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===m));const r=R[m];
S.innerHTML=['cube_pyramid_01','cube_pyramid_02'].map((n,i)=>'<div style="border:1px solid #adb5bd;border-radius:8px;padding:8px;text-align:center"><div class="small">'+n+'</div><div style="font-size:20px">'+r[i]+'</div></div>').join('');O.innerHTML=r[2]};
document.getElementById('rfM').addEventListener('click',e=>{const b=e.target.closest('button');if(b){m=b.dataset.v;d()}});d();}"""),
    ],
    cards=[
        ["Encapsulated source", "カプセル化されたソース", "デフォルトプリムの内側にあるクラス。参照時にパスが付け替えられる。"],
        ["Unencapsulated source", "カプセル化されていないソース", "デフォルトプリムの外のクラス。パスが変わらない。"],
        ["Global refinement", "グローバル リファインメント", "外側のクラスを上書き→全継承先に届く。"],
        ["Local refinement", "ローカル リファインメント", "内側のクラスを上書き→その参照の中だけに届く。"],
        ["Re-path", "パスの付け替え", "参照時に、ターゲット内のパスが参照先のパスへ写像されること。"],
    ],
    traps=[
        ("外側のクラスも参照で入ってくる？", "演習では、外側の /_cube_asset はシーンのルートの名前空間で上書きする。継承の関係は参照をまたいでも保たれる（補足・実行確認済み）。"),
        ("ローカルは「参照ごと」", "pyramid_01 の _local_cube を上書きしても pyramid_02 は変わらない。"),
        ("どちらも inherits / specializes 共通", "カプセル化の考え方は両方のアークに当てはまる。"),
    ],
    quiz=[
        dict(d="Composition", en="An inherits source prim lies outside the referenced asset's default prim. When the asset is referenced, what happens to the inherit target path?", ja="継承元がデフォルトプリムの外にある。アセットを参照したとき継承先パスは？", o=[["It never gets re-pathed", "付け替えられない"], ["It is re-pathed to the referencing prim", "参照元に付け替えられる"], ["It is removed", "削除される"], ["It becomes a payload", "ペイロードになる"]], a=0, x="A path outside of encapsulation never gets re-pathed on reference."),
        dict(d="Composition", en="Overriding /World/cube_pyramid_01/_local_cube to cyan affects which cubes?", ja="/World/cube_pyramid_01/_local_cube をシアンに。影響するのは？", o=[["Every cube in the whole scene, in both pyramids", "両方のピラミッドを含む、シーン内の全キューブ"], ["Only the cubes in cube_pyramid_02", "cube_pyramid_02 のキューブだけ"], ["None, since local classes are ignored", "なし（ローカルのクラスは無視される）"], ["Only the inheriting cubes in cube_pyramid_01", "pyramid_01 内の継承するキューブだけ"]], a=3, x="ローカル リファインメント。"),
        dict(d="Composition", en="What is global refinement?", ja="グローバル リファインメントとは？", o=[["Overriding every variant selection in the scene", "シーン内のバリアント選択をすべて上書きすること"], ["Narrowing which of the payloads are loaded at once", "一度にロードするペイロードを絞り込むこと"], ["Overriding an outside class to affect all inheritors", "外側のクラスを上書きし、全継承先に効かせること"], ["Flattening the whole stage into a single layer", "ステージ全体を1つのレイヤーにまとめること"]], a=2, x="原典の定義。"),
        dict(d="Content Aggregation", en="A set dresser wants to tint the cubes of only one referenced pyramid in the scene. Which source prim should they override?", ja="シーンの1つのピラミッドだけ色を変えたい。どのソースを上書きする？", o=[["/_cube_asset", ""], ["/World/<that pyramid>/_local_cube", ""], ["/Pyramid/_local_cube in cube_pyramid.usd", "cube_pyramid.usd の /Pyramid/_local_cube"], ["The session layer root", "セッションレイヤーのルート"]], a=1, x="アセット側を直すと全参照に効いてしまう。"),
        dict(d="Composition", en="Which arcs can target either an encapsulated or unencapsulated source prim?", ja="カプセル化の内外どちらのソースも指せるアークは？", o=[["Only inherits", "inherits だけが可能"], ["Only specializes", "specializes だけが可能"], ["Sublayers and references", "サブレイヤーとリファレンス"], ["Inherits and specializes", "inherits と specializes"]], a=3, x="原典冒頭。"),
        dict(d="Composition", en="According to Learn OpenUSD, inherits/specializes arcs become more useful when combined with what?", ja="原典によると inherits / specializes は何と組み合わせると更に役立つ？", o=[["Value clips", "バリュークリップ"], ["Units", "単位"], ["Instancing", "インスタンシング"], ["Splines", "スプライン"]], a=2, x="future module で扱う。"),
        dict(d="Composition", en="cube_pyramid.usd has /Pyramid/_local_cube. After referencing it at /World/cube_pyramid_02, which path does the scene use to refine that class?", ja="/Pyramid/_local_cube を /World/cube_pyramid_02 に参照した。シーンで上書きするパスは？", o=[["/World/cube_pyramid_02/_local_cube", ""], ["/Pyramid/_local_cube", ""], ["/World/cube_pyramid_02/Pyramid/_local_cube", ""], ["/World/_local_cube/cube_pyramid_02", ""]], a=0, x="カプセル化されたパスは参照先へ付け替えられる（補足の実行結果参照）。"),
        dict(d="Composition", en="Editing the class /_cube_asset inside cube.usd itself (the asset file) would affect what?", ja="cube.usd（アセット本体）の /_cube_asset を直接編集すると影響範囲は？", o=[["Only the scene that is currently open", "今開いているシーンだけ"], ["Every stage that uses the asset", "アセットを使うすべてのステージ"], ["Nothing until each stage is reloaded", "各ステージを開き直すまで何も変わらない"], ["Only the local refinements in scenes", "シーン内のローカルな絞り込みだけ"]], a=1, x="ブロードキャストは書いた文脈に効く。アセット自体を直せば全利用先（5-7 と同じ考え方）。"),
    ],
    summary=[
        "ソースプリムがカプセル化の外→グローバル、内→ローカル",
        "外側のクラスはパスが変わらず、上書きが全継承先に届く",
        "内側のクラスは参照ごとに付け替えられ、その参照の中だけに届く",
        "インスタンシングと組み合わせると更に役立つ（第8部）",
    ],
    new_terms="グローバル リファインメント（Global refinement）／ローカル リファインメント（Local refinement）／パスの付け替え（Re-path）",
    next="<p>第5部の9章目。次は <b>5-10 relocates（再配置）</b>です。</p>",
)
