"""6-6 モデル階層（Model Hierarchy）＋演習4つ"""

BODY = r"""
<h3>モデル階層とは（4-10 の復習と発展）</h3>
<p>合成によって、OpenUSD は複雑な階層を組み立てられます。映画のショットや工場ラインのシミュレーションほどの複雑さになると、1つのシーングラフはアルゴリズムにも人にも辿りにくくなります。<b class="k">モデル階層（Model hierarchy）</b>（＝ <b>kind</b> メタデータ）は、その上に<b>別の、より高いレベルの見方</b>を与えます。</p>
<div class="box tip"><span class="lbl">要点</span>モデル階層は、<b>コンポーネントモデルの境界でトラバースを刈り込む（prune）</b>ために設計されています。コンポーネントの祖先（正しくグループ化されていれば）はすべてモデル階層の一部で、子孫は含まれません。モデル階層がないと、トラバースはシーン内の全プリムを通り、高くつきます。</div>

<h3>コンポーネント（Component）</h3>
<ul>
<li>おおよそ<b>消費者向けの製品</b>に当たる。ペンも家も、規模は違えど論理的なコンポーネント</li>
<li>コンポーネントの<b>祖先はすべて group か、その下位の kind（assembly など）</b>でなければならない。コンポーネントの発見を合成時に効率よく行うため</li>
<li>コンポーネントはモデル階層の「葉」＝刈り込み点なので、<b>子孫に別のコンポーネントを持てない</b></li>
<li>モデル階層の外にある重要なプリムには <b>subcomponent</b> の注釈を使う。subcomponent は subcomponent を含める</li>
</ul>

<h3>アセンブリ（Assembly）</h3>
<ul>
<li><b>集約アセット</b>に対応する重要なグループ。家がコンポーネントなら、街区や都市はアセンブリ</li>
<li>間に整理用の group（木・街灯・建物を分けるなど）を挟んでよい</li>
<li>アセンブリは、アセンブリ・group・コンポーネントを含められる</li>
</ul>

<figure class="diagram">
<svg viewBox="0 0 340 170" role="img" aria-label="正しいモデル階層">
 <g font-size="10.5" font-family="monospace">
  <text x="10" y="18" fill="#1c7ed6">World           assembly</text>
  <text x="22" y="38" fill="#7048e8">├ North         group</text>
  <text x="34" y="58" fill="#2f9e44">│ ├ lrg_bldgF_01 component</text>
  <text x="34" y="78" fill="#2f9e44">│ └ lrg_bldgF_02 component</text>
  <text x="22" y="98" fill="#7048e8">└ South         group</text>
  <text x="34" y="118" fill="#2f9e44">  └ lrg_bldgF_01 component</text>
  <text x="46" y="138" fill="#868e96">    └ Geometry …（モデル階層の外）</text>
  <line x1="6" y1="126" x2="334" y2="126" stroke="#e8590c" stroke-dasharray="5 4"/>
  <text x="330" y="160" text-anchor="end" font-family="sans-serif" fill="#e8590c">ここでトラバースを刈り込む</text>
 </g>
</svg>
<figcaption>図1　演習で作る有効なモデル階層</figcaption>
</figure>

<h3>モデル階層を作るときの4つの観点</h3>
<div class="scroll-x"><table>
<tr><th>観点</th><th>内容</th></tr>
<tr><td><b>Operational</b>（運用できる）</td><td>コンポーネントやアセンブリは他の文脈で参照しやすく、下流が必要とする依存（マテリアルバインディング、スケルトンなど）を<b>すべて含む</b>。定義はサイトやパイプラインで異なる（ジオメトリだけのコンポーネントを下流のアセンブリでシェーディングする、など）</td></tr>
<tr><td><b>Shallow</b>（浅い）</td><td>kind はモデル階層の全メンバーについて合成中に読まれる。浅いほどコストが小さい。深いと小さいが測定可能なオーバーヘッドがあり、刈り込みの恩恵も逃す。<b>gprim に component が付いている</b>のは「深い」サイン</td></tr>
<tr><td><b>Consistent</b>（一貫）</td><td>アセットは component / subcomponent / assembly のどれかを一貫して表す。コンポーネントは完全にパッケージされ描画可能（Geometry と Materials のスコープ）と期待されることが多い。コンポーネントを他のコンポーネントに参照して subcomponent に付け替えると、マテリアルが Geometry の下に入るなど辿りにくくなる → <b>完全なコンポーネントと「パーツ」の複数バリエーションで公開</b>する手も</td></tr>
<tr><td><b>Extensible</b>（拡張できる）</td><td><code>Kind</code> ライブラリは plugin info で拡張できる（例：「location」と「world」のアセンブリ）。ただしモデル階層のルールは厳格で合成エンジンの中核。社内の分類を混ぜると複雑化し、plugin info がないクライアントは解釈できず<b>無効なモデル階層</b>になりうる → 分類は<b>カスタムプロパティ・ユーザープロパティ・スキーマ</b>で表し、Kind にはめったに出さない。拡張するなら <code>c_</code>（component）、<code>a_</code>（assembly）の接頭辞を（API スキーマ名の末尾が API なのと同じ発想）</td></tr>
</table></div>
<div class="box note"><span class="lbl">まとめのヒント</span>モデル階層はコンポーネント境界（刈り込み点）を軸に組む／全プリム階層より浅く／文脈を越えて一貫／kind は最小限、分類はカスタムプロパティかスキーマで。</div>

<h3>演習の流れ（exercise_09〜12）</h3>
<ol>
<li><b>Components</b>：<code>Usd.ModelAPI(default_prim).SetKind(Kind.Tokens.component)</code> で lrg_bldgF をコンポーネントに</li>
<li><b>Assemblies</b>：city_blockA の World を assembly にし、lrg_bldgF を6回参照して配置</li>
<li><b>Groups</b>：North / South の Xform を group にして、各3棟ずつ参照。見た目は同じだが構造が変わる</li>
<li><b>Variation Workstream</b>：アセンブリの文脈で、サーフェーサーが各コンポーネントの accentColor と exteriorType をランダムに選び、city_blockA の <code>contents/shading.usd</code> サブレイヤーに<b>疎な上書き</b>として書く</li>
</ol>
"""

BLDG = '''
import random
from pxr import Usd, UsdGeom, Sdf, Kind

# lrg_bldgF（6-5 までで作ったアセットの簡易版）
bldg = Usd.Stage.CreateNew("lrg_bldgF/lrg_bldgF.usda")
default_prim = UsdGeom.Xform.Define(bldg, "/World").GetPrim()
bldg.SetDefaultPrim(default_prim)
UsdGeom.Mesh.Define(bldg, "/World/Geometry/large_buildingF")
UsdGeom.PrimvarsAPI(default_prim).CreatePrimvar("accentColor", Sdf.ValueTypeNames.Float3).Set((1, 0, 0))
vs = default_prim.GetVariantSets().AddVariantSet("exteriorType")
for v in ("stucco", "brick"):
    vs.AddVariant(v)
vs.SetVariantSelection("stucco")
# exercise_09：コンポーネントにする
Usd.ModelAPI(default_prim).SetKind(Kind.Tokens.component)
bldg.Save()
'''

CITY = '''
# exercise_11：assembly + group + component
stage = Usd.Stage.CreateNew("city_blockA.usda")
world_prim = UsdGeom.Xform.Define(stage, "/World").GetPrim()
stage.SetDefaultPrim(world_prim)
Usd.ModelAPI(world_prim).SetKind(Kind.Tokens.assembly)
for side_i, side in enumerate(("North", "South")):
    side_xform = UsdGeom.Xform.Define(stage, world_prim.GetPath().AppendChild(side))
    Usd.ModelAPI(side_xform).SetKind(Kind.Tokens.group)
    for x in range(1, 4):
        ref_path = side_xform.GetPath().AppendChild(f"lrg_bldgF_{x:02}")
        ref_target_prim = UsdGeom.Xform.Define(stage, ref_path).GetPrim()
        ref_target_prim.GetReferences().AddReference("./lrg_bldgF/lrg_bldgF.usda")
        UsdGeom.XformCommonAPI(ref_target_prim).SetTranslate((x * 30, 0, side_i * 60))
stage.Save()
'''

CH = dict(
    id="6-6", part=6, title="モデル階層", title_en="Model Hierarchy",
    domains=["agg", "model", "pipe"],
    sources=[("Model Hierarchy", "asset-structure/model-hierarchy/index.html"), ("What Are Model Kinds?", "asset-structure/model-hierarchy/what-are-model-kinds.html"), ("Exercise: Components", "asset-structure/model-hierarchy/exercise-components.html"), ("Exercise: Assemblies", "asset-structure/model-hierarchy/exercise-assemblies.html"), ("Model Hierarchy Considerations", "asset-structure/model-hierarchy/model-hierarchy-considerations.html"), ("Exercise: Groups", "asset-structure/model-hierarchy/exercise-groups.html"), ("Exercise: Variation Workstream", "asset-structure/model-hierarchy/exercise-variation-workstream.html")],
    learn=[
        "モデル階層はコンポーネント境界でトラバースを刈り込むためのもの",
        "component / assembly / group / subcomponent のルール",
        "4つの観点：Operational / Shallow / Consistent / Extensible",
        "演習：component → assembly → group → アセンブリ文脈のバリエーション",
    ],
    body=BODY,
    examples=[
        dict(title="演習：component・assembly・group で街区を組む", run=True, py=BLDG + CITY + '''
# モデル階層だけをトラバース（コンポーネントの下は刈り込まれる）
for prim in stage.Traverse(Usd.PrimIsModel):
    print(f"{str(prim.GetPath()):28s} {Usd.ModelAPI(prim).GetKind()}")
print("all prims:", len(list(stage.Traverse())), "/ model prims:", len(list(stage.Traverse(Usd.PrimIsModel))))
''', usda_title="city_blockA.usda（抜粋）", usda='''
#usda 1.0
(
    defaultPrim = "World"
)

def Xform "World" (
    # 集約アセット
    kind = "assembly"
)
{
    def Xform "North" (
        # 整理用の中間グループ
        kind = "group"
    )
    {
        def Xform "lrg_bldgF_01" (
            # 参照先の World が kind = "component"
            prepend references = @./lrg_bldgF/lrg_bldgF.usda@
        )
        {
        }
    }
}
'''),
        dict(title="演習：アセンブリの文脈でバリエーションを付ける（shading サブレイヤー）", run=True, py=BLDG + CITY + '''
shading = Sdf.Layer.CreateNew("contents/shading.usda")
stage.GetRootLayer().subLayerPaths.insert(0, "./contents/shading.usda")

random.seed(3)
accent_choices = [(1, 0, 0), (0, 0.4, 1), (1, 0.8, 0)]
with Usd.EditContext(stage, shading):
    for prim in stage.Traverse():
        if prim.IsComponent() and prim.GetVariantSets().HasVariantSet("exteriorType"):
            accent_primvar = UsdGeom.PrimvarsAPI(prim).GetPrimvar("accentColor")
            accent_primvar.Set(random.choice(accent_choices))
            vset = prim.GetVariantSet("exteriorType")
            vset.SetVariantSelection(random.choice(vset.GetVariantNames()))
stage.Save()

for prim in stage.Traverse(Usd.PrimIsModel):
    if prim.IsComponent():
        print(prim.GetPath(), prim.GetVariantSet("exteriorType").GetVariantSelection(),
              UsdGeom.PrimvarsAPI(prim).GetPrimvar("accentColor").Get())
print(shading.ExportToString()[:420])
'''),
        dict(title="補足：コンポーネントの中のコンポーネントは無効", run=True, py='''
from pxr import Usd, Kind

stage = Usd.Stage.CreateInMemory()
for path, kind in (("/City", "assembly"), ("/City/House", "component"), ("/City/House/Door", "component")):
    Usd.ModelAPI(stage.DefinePrim(path)).SetKind(kind)
door = stage.GetPrimAtPath("/City/House/Door")
print("Door kind:", Usd.ModelAPI(door).GetKind(), "| IsModel:", door.IsModel(), "| IsComponent:", door.IsComponent())
print("-> 使うなら subcomponent:", Kind.Tokens.subcomponent)
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>Usd.ModelAPI(prim).SetKind(Kind.Tokens.component)</code></td><td>kind を設定（assembly / group / subcomponent も）</td></tr>
<tr><td><code>Usd.ModelAPI(prim).GetKind()</code></td><td>kind を取得</td></tr>
<tr><td><code>stage.Traverse(Usd.PrimIsModel)</code></td><td>モデル階層だけをトラバース（刈り込み）</td></tr>
<tr><td><code>prim.IsModel()</code> / <code>IsComponent()</code> / <code>IsGroup()</code></td><td>モデル階層での判定</td></tr>
<tr><td><code>Kind.Registry.IsA(kind, Kind.Tokens.group)</code></td><td>kind の継承関係（補足）</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="raw", title="✅ このモデル階層は有効？", desc="例を選んで、有効か無効かと理由を確かめます。",
             html="""<div class="chips" id="mhM"><button type="button" data-v="0">例A</button><button type="button" data-v="1">例B</button><button type="button" data-v="2">例C</button><button type="button" data-v="3">例D</button></div><pre class="code" id="mhT" style="margin-top:8px"></pre><div class="log" id="mhO"></div>""",
             js="""{const E=[['World       assembly\\n├ North     group\\n│ └ bldg_01 component\\n└ South     group\\n  └ bldg_02 component','⭕ 有効：コンポーネントの祖先がすべて group 系（assembly は group の下位 kind）'],
['World       assembly\\n├ Trees     (kind なし)\\n│ └ tree_01 component','❌ 無効：コンポーネントの祖先 Trees に kind がない → tree_01 はモデル階層から外れる'],
['House       component\\n└ Door      component','❌ 無効：コンポーネントは子孫にコンポーネントを持てない → Door は subcomponent に'],
['World       assembly\\n└ Robot     component\\n  └ Body    Mesh (component)','❌ 深い：gprim に component が付いているのは「深い」モデル階層のサイン（しかもコンポーネント内コンポーネント）']];
const T=document.getElementById('mhT'),O=document.getElementById('mhO');const d=i=>{document.querySelectorAll('#mhM button').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.v===i));T.textContent=E[i][0];O.innerHTML=E[i][1]};
document.getElementById('mhM').addEventListener('click',e=>{const b=e.target.closest('button');if(b)d(+b.dataset.v)});d(0);}"""),
    ],
    cards=[
        ["Model hierarchy", "モデル階層", "kind メタデータによる、シーングラフの高レベルな見方。"],
        ["Pruning", "刈り込み", "コンポーネント境界でトラバースを止めること。"],
        ["Component", "コンポーネント", "消費者向け製品に相当する葉。子孫にコンポーネント不可。"],
        ["Assembly", "アセンブリ", "集約アセット。assembly / group / component を含める。"],
        ["Group", "グループ", "整理用の中間 kind。コンポーネントの祖先は group 系。"],
        ["Subcomponent", "サブコンポーネント", "モデル階層外の重要プリムの注釈。"],
        ["Kind plugin extension", "kind の拡張", "plugin info で拡張。c_ / a_ 接頭辞の規約。"],
    ],
    traps=[
        ("祖先は全部 group 系", "1つでも kind のない祖先があると、その下のコンポーネントはモデル階層から外れる。"),
        ("コンポーネントの入れ子不可", "内側は subcomponent。"),
        ("gprim に component", "「深い」モデル階層のサイン。"),
        ("kind は最小限", "社内の分類はカスタムプロパティやスキーマで。Kind ライブラリにはめったに出さない。"),
        ("拡張の命名", "component の拡張は c_、assembly の拡張は a_。"),
    ],
    quiz=[
        dict(d="Content Aggregation", en="What is model hierarchy primarily designed for?", ja="モデル階層は主に何のために設計されている？", o=[["Pruning traversal at component boundaries", "コンポーネントの境界で走査を刈り込む"], ["Storing the materials used by each asset", "アセットごとに使うマテリアルを保存する"], ["Ordering sublayers by importance", "サブレイヤーを重要度順に並べる"], ["Defining the units of each model", "モデルごとの単位を決める"]], a=0, x=""),
        dict(d="Content Aggregation", en="What must all ancestors of a component model have?", ja="コンポーネントの祖先はすべて何を持つ必要がある？", o=[["Kind component, matching the model itself", "モデル自身と同じ component"], ["Kind group, or a subkind of it like assembly", "group か assembly など"], ["No kind at all, so they stay neutral", "kind なし（中立のまま残す）"], ["A payload arc on every ancestor", "すべての祖先にペイロードを置く"]], a=1, x=""),
        dict(d="Data Modeling", en="A House component contains a Door that should be important for kind-based workflows. What kind should Door use?", ja="House コンポーネント内の Door を kind ベースのワークフローで扱いたい。Door の kind は？", o=[["component", "component"], ["assembly", "assembly"], ["group", "group"], ["subcomponent", "subcomponent"]], a=3, x="コンポーネントの入れ子は不可。"),
        dict(d="Content Aggregation", en="Which can an assembly model contain?", ja="アセンブリが含められるのは？", o=[["Only component models, nothing else", "コンポーネントのモデルだけ"], ["Only group models, and nothing else below", "グループのモデルだけで、ほかは持たない"], ["Other assemblies, groups and components", "アセンブリ・グループ・部品"], ["Nothing; assemblies must be leaves", "何もない（アセンブリは末端）"]], a=2, x=""),
        dict(d="Pipeline Development", en="What is a sign that a model hierarchy is too deep?", ja="モデル階層が深すぎるサインは？", o=[["A gprim tagged as a component", "gprim に component が付いている"], ["An assembly at the stage root", "ステージのルートに assembly がある"], ["Groups placed under assemblies", "assembly の下に group がある"], ["Subcomponents inside a component", "component の中に subcomponent がある"]], a=0, x="Shallowness。"),
        dict(d="Customizing USD", en="How should a pipeline describe its internal taxonomies according to Learn OpenUSD?", ja="社内の分類を表す方法として原典が勧めるのは？", o=[["Extend Kind with one new kind per category", "分類ごとに新しい kind を足して拡張する"], ["Encode the taxonomy only in the prim names", "分類をプリムの名前だけで表す"], ["Express each category as a variant set", "分類ごとにバリアントセットで表す"], ["As properties or schemas, rarely as Kind", "プロパティやスキーマで表す（Kind は稀）"]], a=3, x="Extensibility。"),
        dict(d="Customizing USD", en="When extending core kinds, which naming convention does Learn OpenUSD suggest?", ja="コアの kind を拡張するときの命名規約は？", o=[["Suffix every new kind name with API", "新しい kind 名の末尾に API を付ける"], ["Prefix with c_ for component, a_ for assembly", "component は c_、assembly は a_"], ["Write every new kind name in uppercase", "新しい kind 名をすべて大文字にする"], ["Prefix every new kind name with kind: always", "新しい kind 名の頭に必ず kind: を付ける"]], a=1, x=""),
        dict(d="Pipeline Development", en="Which call traverses only the model hierarchy?", ja="モデル階層だけをトラバースする呼び出しは？", o=[["stage.TraverseAll()", ""], ["stage.Traverse(Usd.PrimIsAbstract)", ""], ["stage.Traverse(Usd.PrimIsModel)", ""], ["stage.GetPrototypes()", ""]], a=2, x="補足・実行確認済み。"),
        dict(d="Pipeline Development", en="In the variation workstream exercise, where are the surfacing artist's random choices authored?", ja="バリエーション演習で、サーフェーサーのランダムな選択はどこに書かれる？", o=[["Directly inside each lrg_bldgF asset file", "各 lrg_bldgF アセットのファイルに直接"], ["As sparse overrides in the shading sublayer", "shading サブレイヤーに疎な上書きとして"], ["In the session layer of the artist's stage", "アーティストのステージのセッションレイヤー"], ["In a new payload added to every building asset", "全ビルのアセットに足した新しいペイロード"]], a=1, x=""),
    ],
    summary=[
        "モデル階層（kind）はコンポーネント境界でトラバースを刈り込むための高レベルな見方",
        "コンポーネントの祖先は group 系、コンポーネントの入れ子は不可（subcomponent を使う）",
        "アセンブリは集約アセット。間に group を挟んで整理できる",
        "4観点：Operational / Shallow / Consistent / Extensible",
        "kind は最小限、分類はカスタムプロパティかスキーマで。拡張は c_ / a_",
    ],
    new_terms="刈り込み（Pruning）／集約アセット（Aggregate asset）",
    next="<p>第6部（アセット構造）はここまで。次は第7部 <b>7-1 データ交換とは</b>です。外部フォーマットとの変換と、コンバーターの設計を学びます。</p>",
)
