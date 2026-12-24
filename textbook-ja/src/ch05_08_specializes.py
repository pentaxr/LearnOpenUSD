"""5-8 specializes（Specializes）＋演習"""

BODY = r"""
<h3>何に困っていたのか</h3>
<p>マテリアルのライブラリで、「Plastic」をもとに「RoughPlastic（つやを抑えたもの）」を作るとします。inherits でつなぐと、Plastic に書いた値は強い道として RoughPlastic の値まで上書きしてしまい、「RoughPlastic だけはつやを低く」が守れません。欲しいのは、<b>RoughPlastic が自分で決めた値はそのまま、決めていない値だけを Plastic からもらう</b>関係です（例は原典の Plastic / RoughPlastic）。</p>
<h3>全体の流れ</h3>
<ol>
<li>RoughPlastic に <code>specializes = &lt;/Plastic&gt;</code> を書き、自分の glossiness だけを低く書く</li>
<li>合成のとき、Plastic の値は<b>一番弱い道（S）</b>として届く。RoughPlastic 自身の glossiness はどの道よりも強いので勝つ</li>
<li>RoughPlastic が書いていない色などは、ほかに意見がないので Plastic の値が使われる。後で Plastic の色を変えれば、RoughPlastic にも届く</li>
</ol>
<h3>なぜ specializes は一番弱いのか</h3>
<p>specializes の役目は「ほかに何もなければこの値」というデフォルトを足すことです。デフォルトは、アセット本体を含むどの意見にも負けなければ意味をなしません。だから LIVERPS の最後に置かれています（理由づけは本書の補足）。</p>

<h3>specializes アークとは</h3>
<p>specializes（特殊化）アークは inherits に似ていますが、スペック（プリムスペックやプロパティスペック）を<b>フォールバック値（fallback）として</b>、レイヤースタックをまたいでブロードキャストします。LIVERPS の最後の <b>S</b>＝<b class="k">最も弱いアーク</b>です。</p>
<p>specializes のソースプリムのスペックは、<b>そのスペックについてほかに書かれたオピニオンがない場合に限り</b>、すべての specializes 先のプリムに適用されます。</p>

<h3>いつ・なぜ使う？</h3>
<p>より伝統的な OOP（オブジェクト指向）の継承のように使えます。</p>
<ul>
<li>specializes として書いたスペックは、<b>既定値・フォールバック</b>として働く</li>
<li>OOP では、クラスのメンバーを<b>上書きしたオブジェクト</b>は、そのメンバーの更新を<b>無視</b>する</li>
<li>逆に、まだクラスの値を<b>使っているオブジェクト</b>は、クラスのメンバーへの実行時の変更を<b>反映</b>する</li>
</ul>

<figure class="diagram">
<svg viewBox="0 0 340 160" role="img" aria-label="inherits と specializes の違い">
 <g font-size="11">
  <text x="85" y="16" text-anchor="middle" font-weight="700" fill="#1d2330">inherits（I：強い）</text>
  <text x="255" y="16" text-anchor="middle" font-weight="700" fill="#1d2330">specializes（S：最弱）</text>
  <rect x="10" y="26" width="150" height="30" rx="6" fill="#f3f0ff" stroke="#7048e8"/><text x="85" y="45" text-anchor="middle" fill="#1d2330">クラス：color = 紫</text>
  <rect x="180" y="26" width="150" height="30" rx="6" fill="#f3f0ff" stroke="#7048e8"/><text x="255" y="45" text-anchor="middle" fill="#1d2330">クラス：color = 紫</text>
  <rect x="10" y="66" width="150" height="30" rx="6" fill="#fff" stroke="#adb5bd"/><text x="85" y="85" text-anchor="middle" fill="#1d2330">参照先アセット：青</text>
  <rect x="180" y="66" width="150" height="30" rx="6" fill="#fff" stroke="#adb5bd"/><text x="255" y="85" text-anchor="middle" fill="#1d2330">参照先アセット：青</text>
  <rect x="10" y="108" width="150" height="40" rx="8" fill="#f3f0ff" stroke="#7048e8" stroke-width="2"/><text x="85" y="132" text-anchor="middle" fill="#7048e8" font-weight="700">結果：紫（I &gt; R）</text>
  <rect x="180" y="108" width="150" height="40" rx="8" fill="#e7f5ff" stroke="#1c7ed6" stroke-width="2"/><text x="255" y="126" text-anchor="middle" fill="#1c7ed6" font-weight="700">結果：青</text><text x="255" y="141" text-anchor="middle" fill="#5b6475" font-size="10">紫は値がない所だけ</text>
 </g>
</svg>
<figcaption>図1　同じ構成でも、inherits は上書きし、specializes はフォールバックになる</figcaption>
</figure>

<h3>演習のポイント</h3>
<ul>
<li>specializes 版の cube.usd では、<code>_cube_asset</code> が <code>diffuseColor = (1,0,0)</code>（赤）を<b>持っている</b>（inherits 版は空だった）</li>
<li>specializes_simple.usd でフォールバックを赤→<b>マゼンタ</b>に変えると、<b>上のキューブだけ</b>マゼンタになる。下の2つは cube_pyramid.usd で青・緑のオピニオンを持っているので影響を受けない</li>
<li>unaffected_scenario.usd は inherits と同じく影響なし（変更は specializes_simple.usd の文脈だけ）</li>
<li>道路のデジタルツイン：道路片の最高速度の既定は 30、<b>脇道は 20</b>。クラス <code>_osm_street_data</code> に <code>osm:street:maxspeed = 30</code> を置き、道路メッシュに specializes を付け、脇道だけ 20 を書く</li>
<li>scenario_02 で既定を 40 にすると、本道は 40 になるが、<b>脇道は 20 のまま</b>（すでに「より特殊化（refine）」されているので、フォールバックのブロードキャストを無視する）</li>
</ul>
"""

ROADS = '''
from pxr import Usd, UsdGeom, Sdf

asset_stage = Usd.Stage.CreateNew("main_street.usda")
asset_stage.SetDefaultPrim(UsdGeom.Xform.Define(asset_stage, "/main_street").GetPrim())
for name in ["road_main_01", "road_main_02", "road_side_01", "road_side_02", "road_Barrier_01"]:
    UsdGeom.Mesh.Define(asset_stage, f"/main_street/{name}")
side_streets = ["road_side_01", "road_side_02"]

# Part 1：既定 30 を持つクラス
class_prim = asset_stage.CreateClassPrim("/_osm_street_data")
max_speed_attr = class_prim.CreateAttribute("osm:street:maxspeed", Sdf.ValueTypeNames.Int, custom=True)
max_speed_attr.Set(30)

# Part 2：道路メッシュに specializes、脇道だけ 20
for prim in asset_stage.Traverse():
    if prim.IsA(UsdGeom.Mesh) and prim.GetName().startswith("road_") and "Barrier" not in prim.GetName():
        prim.GetSpecializes().AddSpecialize(class_prim.GetPath())
    if prim.GetName() in side_streets:
        prim.GetAttribute("osm:street:maxspeed").Set(20)
asset_stage.Save()
'''

CH = dict(
    id="5-8", part=5, title="specializes（特殊化）", title_en="Specializes",
    domains=["comp", "model", "agg"],
    sources=[("What Is Specializes?", "creating-composition-arcs/inherits-specializes/what-is-specializes.html"), ("Exercise: Experimenting With Specializes", "creating-composition-arcs/inherits-specializes/experimenting-with-specializes.html")],
    learn=[
        "specializes＝スペックをフォールバックとしてブロードキャストするアーク（LIVERPS の S、最弱）",
        "ほかに書かれたオピニオンがないときだけ効く",
        "OOP の継承との対応（上書きしたものは更新を無視）",
        "inherits との違い",
        "演習：道路の最高速度の既定値と脇道",
    ],
    body=BODY,
    examples=[
        dict(title="演習 1：道路に specializes を付ける", run=True, py=ROADS + '''
for prim in asset_stage.Traverse():
    if prim.HasAttribute("osm:street:maxspeed"):
        print(prim.GetName(), prim.GetAttribute("osm:street:maxspeed").Get())
print("Barrier specializes:", asset_stage.GetPrimAtPath("/main_street/road_Barrier_01").HasAuthoredSpecializes())
''', usda_title="main_street.usda（抜粋）", usda='''
def Xform "main_street"
{
    def Mesh "road_main_01" (
        # クラスを最弱のフォールバックとして使う
        prepend specializes = </_osm_street_data>
    )
    {
    }
    def Mesh "road_side_01" (
        prepend specializes = </_osm_street_data>
    )
    {
        # 自分の値（より特殊化）
        custom int osm:street:maxspeed = 20
    }
}

class "_osm_street_data"
{
    # 既定値 30
    custom int osm:street:maxspeed = 30
}
'''),
        dict(title="演習 2：scenario_02 で既定を 40 に", run=True, py=ROADS + '''
scenario2 = Usd.Stage.CreateNew("scenario_02.usda")
scenario2.DefinePrim("/World/street").GetReferences().AddReference("./main_street.usda")

class_prim = scenario2.OverridePrim("/_osm_street_data")
attr = class_prim.CreateAttribute("osm:street:maxspeed", Sdf.ValueTypeNames.Int, custom=True)
attr.Set(40)
scenario2.Save()

for name in ["road_main_01", "road_side_01"]:
    print(name, scenario2.GetPrimAtPath(f"/World/street/{name}").GetAttribute("osm:street:maxspeed").Get())
'''),
        dict(title="補足：同じ構成で inherits と specializes を比べる", run=True, py='''
from pxr import Usd, Sdf

asset = Sdf.Layer.CreateNew("cube.usda")
asset.ImportFromString("""#usda 1.0
(
    defaultPrim = "Cube"
)
def "Cube" (
    prepend inherits = </_inh>
    prepend specializes = </_spec>
)
{
    custom string colorA = "blue"
    custom string colorB = "blue"
}
class "_inh"
{
    custom string colorA = "red"
}
class "_spec"
{
    custom string colorB = "red"
}
""")
asset.Save()

scene = Usd.Stage.CreateInMemory()
c = scene.DefinePrim("/World/Cube")
c.GetReferences().AddReference("./cube.usda")
scene.OverridePrim("/_inh").CreateAttribute("colorA", Sdf.ValueTypeNames.String).Set("magenta")
scene.OverridePrim("/_spec").CreateAttribute("colorB", Sdf.ValueTypeNames.String).Set("magenta")
print("inherits    colorA:", c.GetAttribute("colorA").Get())
print("specializes colorB:", c.GetAttribute("colorB").Get())
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>prim.GetSpecializes().AddSpecialize(path)</code></td><td>specializes を追加</td></tr>
<tr><td><code>prim.HasAuthoredSpecializes()</code></td><td>書かれているか（補足）</td></tr>
<tr><td><code>stage.CreateClassPrim(path)</code></td><td>ソースの class</td></tr>
<tr><td><code>stage.OverridePrim(classPath)</code></td><td>別文脈でフォールバックを変える</td></tr>
<tr><td><code>prim.IsA(UsdGeom.Mesh)</code></td><td>型の判定（演習で使用）</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="raw", title="🛣️ 最高速度のフォールバック", desc="クラスの既定値を変えると、本道と脇道の最高速度がどうなるかを見ます。",
             html="""<div class="small">_osm_street_data の maxspeed（このシーンでの上書き）</div><div class="chips" id="spV"><button type="button" data-v="30">30（アセットの既定）</button><button type="button" data-v="40">40</button><button type="button" data-v="50">50</button></div>
<div class="small">ソースのアーク</div><div class="chips" id="spK"><button type="button" data-v="s">specializes</button><button type="button" data-v="i">inherits だったら</button></div><div class="log" id="spX"></div>""",
             js="""{let v=40,k='s';const O=document.getElementById('spX');
const d=()=>{document.querySelectorAll('#spV button').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.v===v));document.querySelectorAll('#spK button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===k));
const side=k==='s'?20:(v===30?20:v);const why=k==='s'?'脇道は自分の 20 を持つので<b>フォールバックを無視</b>':(v===30?'シーンでクラスを上書きしていないので、アセット内の脇道の 20（ローカル）が inherits の 30 に勝つ':'シーンでのクラス上書き '+v+' は、参照の中に書かれた脇道の 20 より<b>強い</b>（inherits のブロードキャスト）');
O.innerHTML='本道 road_main：<b>'+v+'</b>（自分の値がないのでクラスの値）<br>脇道 road_side：<b>'+side+'</b><br><span class="small">'+why+'</span>'};
document.getElementById('spV').addEventListener('click',e=>{const b=e.target.closest('button');if(b){v=+b.dataset.v;d()}});document.getElementById('spK').addEventListener('click',e=>{const b=e.target.closest('button');if(b){k=b.dataset.v;d()}});d();}"""),
    ],
    cards=[
        ["Specialize", "specializes（特殊化）", "スペックをフォールバックとして届けるアーク。LIVERPS の S（最弱）。"],
        ["Fallback", "フォールバック", "ほかにオピニオンがないときだけ使われる値。"],
        ["Refine", "特殊化（refine）", "自分の値を持って、より具体的になること。"],
        ["OOP inheritance", "OOP の継承", "上書きしたメンバーはクラスの更新を無視する。"],
        ["osm:street:maxspeed", "osm:street:maxspeed", "演習で使うカスタム属性（名前空間つき）。"],
    ],
    traps=[
        ("S は最弱", "参照先にオピニオンがあれば、specializes のクラスは負ける（inherits なら勝つ）。"),
        ("値がないときだけ", "specializes はフォールバック。書かれた値はすべて優先される。"),
        ("文脈に限定", "inherits と同じく、ブロードキャストは書いた文脈だけ。"),
        ("inherits との使い分け", "強制的に上書きしたい→inherits、既定値として配りたい→specializes。"),
    ],
    quiz=[
        dict(d="Composition", en="When is a spec from a specializes source applied to the destination prim?", ja="specializes のソースのスペックが適用されるのはいつ？", o=[["Always, overriding all other opinions", "常に、ほかのすべてを上書きして"], ["Only when it is authored directly in the root layer", "ルートレイヤーに直接書かれたときだけ"], ["Only when no other opinion is authored for it", "ほかにオピニオンがないときだけ"], ["Only when the prim's payload is loaded", "プリムのペイロードがロードされたときだけ"]], a=2, x="as fallback values."),
        dict(d="Composition", en="Which composition arc is the weakest in LIVERPS?", ja="LIVERPS で最も弱いアークは？", o=[["Payloads", ""], ["Specializes", ""], ["References", ""], ["Inherits", ""]], a=1, x="S が最後。"),
        dict(d="Composition", en="An asset prim authors color = blue and specializes /_class. A scene overrides /_class color = magenta. What color is the prim?", ja="アセットのプリムが blue を持ち /_class を specializes。シーンで /_class を magenta に。結果は？", o=[["Blue", ""], ["Magenta", ""], ["Red", ""], ["Undefined", "未定義"]], a=0, x="補足の比較例。inherits なら magenta。"),
        dict(d="Composition", en="Same setup, but with inherits instead of specializes. What color?", ja="同じ構成で specializes の代わりに inherits なら？", o=[["Blue", "青"], ["Purple (a blend)", "紫（混ざる）"], ["None (an error)", "なし（エラー）"], ["Magenta", "マゼンタ"]], a=3, x="I は R より強いのでクラスの上書きが勝つ。"),
        dict(d="Data Modeling", en="In the roads exercise, scenario_02 overrides the class maxspeed to 40. Side roads authored 20. What are the results?", ja="道路演習で scenario_02 がクラスを 40 に。脇道は 20 を持つ。結果は？", o=[["All roads become 40", "すべての道路が 40"], ["Main roads 40, side roads 20", "本道 40、脇道 20"], ["Main roads 30, side roads 20", "本道 30、脇道 20"], ["All roads stay at 20", "すべての道路が 20 のまま"]], a=1, x="脇道はすでに refine されているのでフォールバックを無視。"),
        dict(d="Composition", en="How does specializes relate to OOP inheritance according to Learn OpenUSD?", ja="原典は specializes を OOP の継承とどう関係づける？", o=[["Overridden members ignore later class updates", "上書きしたメンバーは後のクラス更新を無視する"], ["It has no relation to OOP inheritance at all", "OOP の継承とはまったく関係ない"], ["It behaves only like multiple inheritance", "多重継承のようにだけふるまう"], ["Objects always reflect every later class change", "オブジェクトは後のクラス変更を常にすべて反映する"]], a=0, x="When and Why Do You Use Them?"),
        dict(d="Pipeline Development", en="Which call adds a specializes arc?", ja="specializes を追加する呼び出しは？", o=[["prim.GetInherits().AddSpecialize(path)", ""], ["prim.GetReferences().AddSpecialize(path)", ""], ["Sdf.Specializes(prim).AddSpecialize(path)", ""], ["prim.GetSpecializes().AddSpecialize(path)", ""]], a=3, x="UsdSpecializes。"),
        dict(d="Content Aggregation", en="You want to distribute a default value that individual assets may refine, without overriding assets that already set the value. Which arc?", ja="既に値を持つアセットは上書きせず、既定値を配りたい。使うアークは？", o=[["inherits", "inherits"], ["sublayers", "sublayers"], ["specializes", "specializes"], ["references", "references"]], a=2, x="フォールバックとして配る。"),
    ],
    summary=[
        "specializes＝フォールバックとしてブロードキャスト（LIVERPS の S、最弱）",
        "ほかにオピニオンがないスペックにだけ効く",
        "OOP の継承：上書きしたものは更新を無視、使っているものは反映",
        "inherits（I）は参照先の値も上書き、specializes（S）は上書きしない",
        "<code>GetSpecializes().AddSpecialize(classPath)</code>",
    ],
    new_terms="フォールバック（Fallback）／特殊化（Refine）",
    next="<p>第5部の8章目。次は <b>5-9 カプセル化とリファインメント（Encapsulation and Refinement）</b>です。</p>",
)
