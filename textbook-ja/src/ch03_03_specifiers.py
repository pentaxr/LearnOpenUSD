"""3-3 指定子（Specifiers）"""

BODY = r"""
<h3>何に困っていたのか</h3>
<p>3-1 の例で、配置担当は箱の位置だけを自分のレイヤーに書きました。このとき配置担当のレイヤーには、「箱を<b>新しく作る</b>のではなく、どこかにある箱を<b>少し変えるだけ</b>」という意図を書いておく必要があります。そうしないと、モデル側から箱が消えたときに、位置しか持たない中身のない箱が勝手に描かれてしまいます。</p>
<p>逆に、「これは実際に置くものではなく、ほかのプリムに中身を配るための<b>設計図</b>」というプリムも必要です（inherits のもとになるクラスなど）。こちらは画面に描かれては困ります。</p>
<p>そこで USD は、プリムを書くたびに「作る（def）／上書きするだけ（over）／設計図（class）」のどれかを宣言させます。これが指定子です。</p>

<h3>指定子とは</h3>
<p>指定子（Specifier）は、プリムや<b>プリムスペック（prim spec）</b>を合成後のシーンで<b class="k">どう解釈してほしいか</b>という意図を伝えるものです。値は <code>def</code>・<code>over</code>・<code>class</code> の3つだけです。</p>
<div class="box note"><span class="lbl">用語：プリムスペック（補足）</span>1枚のレイヤーに書かれた、あるパスのプリムの記述のこと。合成後のプリムは、複数のレイヤーのプリムスペックを LIVERPS で組み合わせたものです。</div>

<table>
<tr><th>指定子</th><th>意味</th><th>usda</th></tr>
<tr><td><b>def</b><br><span class="en">define</span></td><td>このレイヤーでプリムを<b>定義</b>する。プリムが存在し、ステージ上で具体的に定義されていることを示す</td><td><code>def Cube "Box" { double size = 4 }</code></td></tr>
<tr><td><b>over</b><br><span class="en">override</span></td><td>ほかのレイヤーにすでにあるオピニオンへの<b>上書きだけ</b>を持つ。元のプリムには書き戻されない＝非破壊編集の要。<b>最も弱い指定子</b></td><td><code>over "Box" { double size = 10 }</code></td></tr>
<tr><td><b>class</b></td><td><b>設計図（blueprint）</b>であることを示す。ほかのプリムに合成されるためのオピニオンを抽象的に持つ</td><td><code>class "_box" { double size = 4 }</code></td></tr>
</table>

<h3>全体の流れ：3-1 の箱で指定子を見る</h3>
<ol>
<li>model.usda は <code>def Cube "Box"</code>：ここで箱が<b>作られる</b></li>
<li>layout.usda と light.usda は <code>over "Box"</code>：位置や色を<b>差し込むだけ</b>。箱があるかどうかには口を出さない</li>
<li>合成すると、over は「意見なし」として扱われ、def が残る。箱は定義されたプリムなので描かれ、位置と色は over の値になる</li>
<li>もし model.usda から箱を消すと、残るのは over だけ。箱は「定義されていない」扱いになり、描かれない（中身のない箱は出てこない）</li>
</ol>

<h3>なぜ over が最も弱いのか</h3>
<p>over の意味は「このプリムを作る・作らないについては何も言わない。中身だけ上書きしたい」です。存在についての意見を持たないので、<b>どこに書かれていても def や class を打ち消さない</b>ように作られています（ここは本書の説明）。def と class どうしがぶつかったときは、値と同じく強いレイヤーが勝ちます。この組み合わせは下の質疑応答コラムの表にまとめています。</p>

<h3>解決された指定子（resolved specifier）とトラバーサル</h3>
<p>合成が終わったときにどの指定子が勝つか＝<b>解決された指定子</b>が、ステージの走査（レンダリングなど）でそのプリムを訪れるかどうかを決めます。</p>
<figure class="diagram">
<svg viewBox="0 0 340 170" role="img" aria-label="解決された指定子とデフォルトの走査">
 <g font-size="11">
  <rect x="10" y="10" width="100" height="50" rx="8" fill="#ebfbee" stroke="#76b900" stroke-width="2"/><text x="60" y="32" text-anchor="middle" font-weight="700" fill="#1d2330">def</text><text x="60" y="50" text-anchor="middle" fill="#4e7a00">走査される ✓</text>
  <rect x="120" y="10" width="100" height="50" rx="8" fill="#f3f0ff" stroke="#7048e8"/><text x="170" y="32" text-anchor="middle" font-weight="700" fill="#1d2330">class</text><text x="170" y="50" text-anchor="middle" fill="#7048e8">走査されない（抽象）</text>
  <rect x="230" y="10" width="100" height="50" rx="8" fill="#fff4e6" stroke="#e8590c"/><text x="280" y="32" text-anchor="middle" font-weight="700" fill="#1d2330">over だけ</text><text x="280" y="50" text-anchor="middle" fill="#e8590c">未定義（補足）</text>
  <text x="170" y="90" text-anchor="middle" fill="#1d2330">over は最弱：ほかに def があれば def に、class があれば class に解決</text>
  <rect x="60" y="104" width="220" height="56" rx="8" fill="#f8f9fa" stroke="#adb5bd"/>
  <text x="170" y="124" text-anchor="middle" fill="#1d2330" font-family="monospace">weak.usda : def Cube "Box"</text>
  <text x="170" y="142" text-anchor="middle" fill="#1d2330" font-family="monospace">strong.usda: over "Box"</text>
  <text x="170" y="156" text-anchor="middle" fill="#4e7a00" font-size="10">→ 解決結果は def（over は def に解決）</text>
 </g>
</svg>
<figcaption>図1　デフォルトの走査は、定義された（def）・非抽象のプリムだけを訪れる</figcaption>
</figure>
<ul>
<li>デフォルトの走査は<b class="k">定義された（def）非抽象プリムだけ</b>を訪れる</li>
<li>抽象プリム＝<code>class</code> に解決されるプリム。ステージ上に存在し合成もされるが、デフォルトの走査（レンダリングなど）では<b>無視される</b></li>
<li><code>over</code> は最も弱い指定子で、最終的に <code>def</code> か <code>class</code> に解決される</li>
<li><code>class</code> は、リファレンス・ペイロード・inherits・specializes の<b>合成アークのターゲット</b>や、PointInstancer のリレーションシップのターゲットとして使われることを想定している</li>
</ul>
<div class="box note"><span class="lbl">補足（実行確認済み）</span>どのレイヤーにも def がなく over だけのプリムは「定義されていない（IsDefined = False）」ので、デフォルトの走査では訪れません。下の例で確かめます。</div>
"""

CH = dict(
    id="3-3", part=3, title="指定子", title_en="Specifiers (def / over / class)",
    domains=["comp", "model", "dbg"],
    sources=[("Specifiers", "composition-basics/specifiers.html")],
    learn=[
        "指定子（Specifier）の3種類：def・over・class",
        "解決された指定子が走査（レンダリング）を決める",
        "over は最も弱く、def か class に解決される",
        "class＝抽象的な設計図。合成アークのターゲット",
        "<code>GetSpecifier</code> / <code>SetSpecifier</code> / <code>OverridePrim</code> / <code>CreateClassPrim</code> / <code>GetPrimStack</code>",
    ],
    body=BODY,
    examples=[
        dict(title="例1：def と class をベースレイヤーに書く", run=True, py='''
from pxr import Usd, UsdGeom, Sdf, Gf

stage = Usd.Stage.CreateNew("specifiers_base.usda")
world = UsdGeom.Xform.Define(stage, "/World")
stage.SetDefaultPrim(world.GetPrim())
box = UsdGeom.Cube.Define(stage, "/World/Box")
box.GetSizeAttr().Set(2.0)

# class プリム：継承されるための色の設計図
cls = stage.CreateClassPrim("/World/_Look/_green")
UsdGeom.PrimvarsAPI(cls).CreatePrimvar(
    "displayColor", Sdf.ValueTypeNames.Color3fArray).Set([Gf.Vec3f(0.1, 0.8, 0.2)])

print("box:", box.GetPrim().GetSpecifier())
print("class:", cls.GetSpecifier())
stage.Save()
''', usda_title="specifiers_base.usda（抜粋）", usda='''
def Xform "World"
{
    # def：具体的に定義
    def Cube "Box"
    {
        double size = 2
    }

    # 親 _Look は自動で def（型なし）になる（補足・実行確認済み）
    def "_Look"
    {
        # class：設計図
        class "_green"
        {
            color3f[] primvars:displayColor = [(0.1, 0.8, 0.2)]
        }
    }
}
'''),
        dict(title="例2：over で非破壊に上書きし、class を継承する", run=True, files={"specifiers_base.usda": '#usda 1.0\n(\n    defaultPrim = "World"\n)\ndef Xform "World"\n{\n    def Cube "Box"\n    {\n        double size = 2\n    }\n    def "_Look"\n    {\n        class "_green"\n        {\n            color3f[] primvars:displayColor = [(0.1, 0.8, 0.2)]\n        }\n    }\n}\n'}, py='''
from pxr import Usd, UsdGeom, Sdf

stage = Usd.Stage.CreateNew("specifiers_over_base.usda")
# ベースを弱いサブレイヤーに（ルートのオピニオンが最強）
stage.GetRootLayer().subLayerPaths = ["specifiers_base.usda"]

# 同じプリムに over を書いてサイズを上書き
stage.OverridePrim("/World/Box")
box = UsdGeom.Cube.Get(stage, "/World/Box")
box.GetSizeAttr().Set(4.0)
# class を inherits で合成
box.GetPrim().GetInherits().AddInherit(Sdf.Path("/World/_Look/_green"))

# プリムスタック：強い順のプリムスペック
for spec in box.GetPrim().GetPrimStack():
    print(" - layer:", spec.layer.identifier.split("/")[-1], "specifier:", spec.specifier)
print("resolved:", box.GetPrim().GetSpecifier(), "size:", box.GetSizeAttr().Get())
print("color:", box.GetDisplayColorAttr().Get())
stage.Save()
''', usda_title="specifiers_over_base.usda", usda='''
#usda 1.0
(
    # 弱いベースレイヤー
    subLayers = [
        @specifiers_base.usda@
    ]
)

over "World"
{
    # 上書きだけを持つ（元ファイルは変わらない）
    over "Box" (
        prepend inherits = </World/_Look/_green>
    )
    {
        double size = 4
    }
}
'''),
        dict(title="補足：over だけのプリムと class は走査されない", run=True, py='''
from pxr import Usd

stage = Usd.Stage.CreateInMemory()
stage.DefinePrim("/A")          # def
stage.OverridePrim("/B")        # over だけ
stage.CreateClassPrim("/C")     # class

for p in ["/A", "/B", "/C"]:
    prim = stage.GetPrimAtPath(p)
    print(p, prim.GetSpecifier(), "defined:", prim.IsDefined(), "abstract:", prim.IsAbstract())
print("Traverse():", [str(p.GetPath()) for p in stage.Traverse()])
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>prim.GetSpecifier()</code> / <code>SetSpecifier(spec)</code></td><td>指定子の取得／設定（Sdf.SpecifierDef など）</td></tr>
<tr><td><code>stage.DefinePrim(path)</code></td><td>def で作る</td></tr>
<tr><td><code>stage.OverridePrim(path)</code></td><td>over で作る</td></tr>
<tr><td><code>stage.CreateClassPrim(path)</code></td><td>class で作る</td></tr>
<tr><td><code>prim.GetPrimStack()</code></td><td>寄与するプリムスペック（強い順）</td></tr>
<tr><td><code>prim.IsDefined()</code> / <code>IsAbstract()</code></td><td>定義済みか／抽象か（補足）</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="raw", title="🧮 解決された指定子シミュレーター", desc="強いレイヤーと弱いレイヤーの指定子を選ぶと、解決結果と走査されるかを表示します（補足：実行結果にもとづく）。",
             html="""<div class="small">強いレイヤーの指定子</div><div class="chips" id="spS"><button type="button" data-v="none">なし</button><button type="button" data-v="def">def</button><button type="button" data-v="over">over</button><button type="button" data-v="class">class</button></div>
<div class="small">弱いレイヤーの指定子</div><div class="chips" id="spW"><button type="button" data-v="none">なし</button><button type="button" data-v="def">def</button><button type="button" data-v="over">over</button><button type="button" data-v="class">class</button></div><div class="log" id="spO"></div>""",
             js="""{let s='over',w='def';const o=document.getElementById('spO');
const res=()=>{const L=[s,w].filter(x=>x!=='none');if(!L.length)return null;const nonOver=L.filter(x=>x!=='over');return nonOver.length?nonOver[0]:'over'};
const d=()=>{document.querySelectorAll('#spS button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===s));document.querySelectorAll('#spW button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===w));
const r=res();o.innerHTML=r===null?'プリムは存在しない':r==='def'?'解決結果 <b>def</b> → デフォルトの走査で<b>訪れる</b>（レンダリング対象）':r==='class'?'解決結果 <b>class</b> → 抽象プリム。ステージにはあるが<b>デフォルトの走査では無視</b>':'解決結果 <b>over</b>（どこにも def/class がない）→ 未定義。<b>走査されない</b>'};
document.getElementById('spS').addEventListener('click',e=>{const b=e.target.closest('button');if(b){s=b.dataset.v;d()}});document.getElementById('spW').addEventListener('click',e=>{const b=e.target.closest('button');if(b){w=b.dataset.v;d()}});d();}"""),
    ],
    cards=[
        ["Specifier", "指定子", "プリムの解釈の意図。def / over / class。"],
        ["def", "定義（define）", "プリムを具体的に定義する。"],
        ["over", "上書き（override）", "既存のオピニオンへの上書きだけ。最弱の指定子。"],
        ["class", "クラス", "抽象的な設計図。合成アークのターゲット。"],
        ["Prim spec", "プリムスペック", "1枚のレイヤー上の、あるパスのプリムの記述。"],
        ["Resolved specifier", "解決された指定子", "合成後に勝った指定子。走査対象を決める。"],
        ["Abstract prim", "抽象プリム", "class に解決されたプリム。デフォルト走査で無視。"],
        ["Prim stack", "プリムスタック", "あるプリムに寄与するプリムスペックの強い順リスト。"],
    ],
    traps=[
        ("over は最弱の指定子", "強いレイヤーが over、弱いレイヤーが def なら、解決結果は def。"),
        ("class は合成されるが走査されない", "class プリムもステージ上に存在し合成される。デフォルトの走査（レンダリング）で無視されるだけ。"),
        ("over は元に書き戻さない", "over の内容は元のプリムのレイヤーには書き戻されない（非破壊）。"),
        ("走査対象は def の非抽象プリム", "デフォルトの走査は defined かつ non-abstract のプリムだけを訪れる。"),
    ],
    quiz=[
        dict(d="Composition", en="A weak layer authors 'def Cube \"Box\"' and a stronger layer authors 'over \"Box\"'. What is the resolved specifier of /Box?", ja="弱いレイヤーに def Cube \"Box\"、強いレイヤーに over \"Box\"。解決された指定子は？", o=[["over", ""], ["class", ""], ["It is undefined", "未定義"], ["def", ""]], a=3, x="over は最弱の指定子で、def か class に解決されます。"),
        dict(d="Composition", en="Which prims are visited by default stage traversals?", ja="デフォルトのステージ走査で訪れるプリムは？", o=[["All prims including classes", "class も含むすべてのプリム"], ["Only prims that have an over authored", "over が書かれたプリムだけ"], ["Defined (def), non-abstract prims", "def で定義された非抽象のプリム"], ["Only prims in the root layer", "ルートレイヤーのプリム"]], a=2, x="原典：Default traversals will only visit defined (def), non-abstract prims."),
        dict(d="Data Modeling", en="What is the intended use of a class prim?", ja="class プリムの想定される使い方は？", o=[["As a blueprint that other prims inherit from", "ほかのプリムが継承する設計図として"], ["To render geometry directly in the viewport", "ビューポートに直接描画するため"], ["To hold only metadata and never any properties", "メタデータだけを持ち、プロパティは持たない"], ["To mark a prim as deleted from the stage", "ステージから削除した印にするため"]], a=0, x="class は抽象的な設計図。PointInstancer のリレーションシップのターゲットにもなる。"),
        dict(d="Composition", en="Which specifier holds overrides for opinions that already exist on another layer, without defining the prim?", ja="プリムを定義せずに、他レイヤーの既存オピニオンへの上書きだけを持つ指定子は？", o=[["def", ""], ["over", ""], ["class", ""], ["prepend", ""]], a=1, x="over＝override。"),
        dict(d="Debugging and Troubleshooting", en="A prim appears in the layer as 'over \"Lamp\"' but no layer defines Lamp. Rendering ignores it. Why?", ja="over \"Lamp\" だけがあり、どこにも定義がない。レンダリングで無視される。なぜ？", o=[["The layer is binary, so overs are not read", "バイナリなので over が読まれない"], ["Lamp is a reserved prim name in the UsdLux schema", "Lamp は UsdLux スキーマの予約名だから"], ["An over always composes as a class prim", "over は常に class として合成される"], ["It resolves to over only, so traversal skips it", "over だけに解決され、走査で飛ばされる"]], a=3, x="補足（実行確認済み）：IsDefined が False。"),
        dict(d="Pipeline Development", en="Which Python call creates a prim with the class specifier?", ja="class 指定子のプリムを作る Python 呼び出しは？", o=[["stage.DefinePrim(path)", ""], ["stage.OverridePrim(path)", ""], ["stage.CreateClassPrim(path)", ""], ["Sdf.Path(path).MakeClass()", ""]], a=2, x="DefinePrim は def、OverridePrim は over、CreateClassPrim は class。"),
        dict(d="Debugging and Troubleshooting", en="Which method lists the prim specs contributing to a prim, ordered strong to weak?", ja="プリムに寄与するプリムスペックを強い順に並べるメソッドは？", o=[["prim.GetPrimStack()", ""], ["prim.GetChildren()", ""], ["prim.GetSpecifier()", ""], ["stage.GetLayerStack()", ""]], a=0, x="原典 Example 2 の GetPrimStack。各スペックのレイヤーと指定子が分かります。"),
        dict(d="Composition", en="Is a prim that resolves to class present on the stage?", ja="class に解決されたプリムはステージ上に存在する？", o=[["No, classes are stripped out during composition", "いいえ、合成のときに取り除かれる"], ["Yes, but default traversals skip it", "はい、ただし既定の走査では飛ばす"], ["Only if it is defined in the root layer", "ルートレイヤーにあるときだけ"], ["Only after the stage has been flattened", "フラット化した後だけ"]], a=1, x="原典：Prims that resolve to class specifiers will also be present and composed on a stage."),
    ],
    summary=[
        "指定子＝def（定義）・over（上書き）・class（設計図）",
        "解決された指定子が走査を決める。デフォルト走査は def の非抽象プリムだけ",
        "over は最弱で def か class に解決。非破壊編集の要",
        "class はステージにあるが走査されない。合成アークのターゲット",
        "<code>DefinePrim</code> / <code>OverridePrim</code> / <code>CreateClassPrim</code> / <code>GetPrimStack</code>",
    ],
    new_terms="プリムスペック（Prim spec）／解決された指定子（Resolved specifier）／抽象プリム（Abstract prim）／プリムスタック（Prim stack）",
    next="<p>第3部の3章目。次は <b>3-4 リファレンスの基本（Referencing Basics）</b>です。</p>",
)
