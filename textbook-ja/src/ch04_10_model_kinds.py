"""4-10 モデルの種類（Model Kinds）"""

BODY = r"""
<h3>何のためにあるのか</h3>
<p>何十万ものプリムがあるシーンで「椅子や机などのアセット単位だけを一覧したい」とき、全プリムをたどって中身から判断するのは大変です。kind は、プリムに「これはアセット1つ分（component）」「これはアセットの集まり（assembly / group）」という<b>札</b>を付けておくメタデータです。札が付いていれば、ツールはアセットの境目で探索を止め、目的のものだけを素早く拾えます。</p>

<h3>モデルの種類（kind）とは</h3>
<p>モデルの種類（Model Kinds）は、プリムが<b>モデル階層（Model Hierarchy）</b>の中でどんな役割を持つかを分類する<b class="k">プリムのメタデータ</b>です。Kind レジストリのトークンで、スキーマの型とは<b>独立</b>しています。<code>UsdGeomScope</code> や <code>UsdGeomXform</code> のような別のプリム型ではなく、ツールやパイプラインが頼れるメタデータです。</p>
<p>kind を書いておくと、<code>IsModel</code>・<code>IsGroup</code>・<code>IsComponent</code>・<code>IsSubComponent</code> などでモデルだけを対象にでき、<code>UsdPrimIsModel</code> の述語でモデルだけを走査できます。目安：<b>group と assembly はモデルを整理し、component は葉のモデル、subcomponent は内部の重要なノードの印</b>。</p>

<h3>kind の継承構造</h3>
<figure class="diagram">
<svg viewBox="0 0 340 160" role="img" aria-label="kind の継承">
 <g font-size="12" text-anchor="middle">
  <rect x="95" y="8" width="110" height="28" rx="8" fill="#f8f9fa" stroke="#868e96" stroke-dasharray="4 3"/><text x="150" y="27" fill="#495057">model（抽象）</text>
  <path d="M120 36 V60 M180 36 V60" stroke="#adb5bd"/>
  <rect x="60" y="60" width="110" height="28" rx="8" fill="#ebfbee" stroke="#76b900" stroke-width="2"/><text x="115" y="79" fill="#1d2330" font-weight="700">component</text>
  <rect x="180" y="60" width="90" height="28" rx="8" fill="#e7f5ff" stroke="#1c7ed6" stroke-width="2"/><text x="225" y="79" fill="#1d2330" font-weight="700">group</text>
  <path d="M225 88 V110" stroke="#adb5bd"/>
  <rect x="175" y="110" width="100" height="28" rx="8" fill="#e7f5ff" stroke="#1c7ed6"/><text x="225" y="129" fill="#1d2330" font-weight="700">assembly</text>
  <rect x="10" y="118" width="120" height="28" rx="8" fill="#fff4e6" stroke="#e8590c"/><text x="70" y="137" fill="#1d2330" font-weight="700">subcomponent</text>
  <text x="70" y="156" fill="#e8590c" font-size="10">model を継承しない例外</text>
 </g>
</svg>
<figcaption>図1　group・assembly・component は model を継承する＝モデルの種類</figcaption>
</figure>
<ul>
<li><b>model</b> は抽象的な kind で、プリムに<b>付けてはいけない</b></li>
<li>kind は拡張して独自の分類を足せるが、<b>移植性が下がる</b>（利用者がその意味を知る必要がある）</li>
</ul>

<h3>それぞれの役割</h3>
<table>
<tr><th>kind</th><th>役割</th><th>例</th></tr>
<tr><td><b>component</b></td><td>再利用できる、自己完結した、参照可能なアセット。<b>中に component を含められない</b></td><td>ペン、家</td></tr>
<tr><td><b>subcomponent</b></td><td>component の内部で重要なプリムの印。<b>モデルの種類ではない</b></td><td>家のドア</td></tr>
<tr><td><b>group</b></td><td>関連するモデルを論理的にまとめる整理の単位</td><td>街路樹、街灯のまとまり</td></tr>
<tr><td><b>assembly</b></td><td>group のサブ kind。部品やアセットを組み合わせた大きな実体</td><td>街区、都市</td></tr>
</table>
<p>component の<b>親はすべて group か assembly</b> でなければなりません。group・assembly・component（とそれを継承する独自 kind）のプリムが<b>モデル階層</b>を作ります。正しくまとめられていれば、component の祖先はモデル階層に含まれ、子孫は含まれないので、<b>走査の剪定</b>に使えます。</p>
<div class="box note"><span class="lbl">補足（実行確認済み）</span>親に group がないまま component を付けると、<code>IsModel()</code> も <code>IsComponent()</code> も <b>False</b> になりました。モデル階層は途切れずにつながっている必要があります。</div>
"""

CH = dict(
    id="4-10", part=4, title="モデルの種類", title_en="Model Kinds",
    domains=["agg", "model", "pipe"],
    sources=[("Model Kinds", "beyond-basics/model-kinds.html")],
    learn=[
        "kind＝モデル階層での役割を表すプリムのメタデータ（型ではない）",
        "model（抽象）← component / group ← assembly、subcomponent は例外",
        "component は component を含めない。親は group か assembly",
        "モデル階層で走査を剪定できる",
        "<code>Usd.ModelAPI</code> / <code>SetKind</code> / <code>IsModel</code> / <code>Usd.PrimIsModel</code>",
    ],
    body=BODY,
    examples=[
        dict(title="例1：kind を使ったモデルだけの走査", run=True, py='''
from pxr import Usd, UsdGeom, Kind, Gf

stage = Usd.Stage.CreateNew("model_kinds_component.usda")
world = UsdGeom.Xform.Define(stage, "/World")
stage.SetDefaultPrim(world.GetPrim())
# /World を group に（子がモデルになれるように）
Usd.ModelAPI(world.GetPrim()).SetKind(Kind.Tokens.group)

# モデルでない枝：目印のコーン（kind なし）
markers = UsdGeom.Scope.Define(stage, "/World/Markers")
for name, pos in {"PointA": (-3, 0, -3), "PointB": (3, 0, 3)}.items():
    cone = UsdGeom.Cone.Define(stage, f"/World/Markers/{name}")
    UsdGeom.XformCommonAPI(cone).SetTranslate(Gf.Vec3d(*pos))

# モデルの枝：component
comp = UsdGeom.Xform.Define(stage, "/World/Component")
Usd.ModelAPI(comp.GetPrim()).SetKind(Kind.Tokens.component)
UsdGeom.Cube.Define(stage, "/World/Component/Body")

# モデルだけを走査して component を持ち上げる
for prim in Usd.PrimRange(stage.GetPseudoRoot(), predicate=Usd.PrimIsModel):
    if prim.IsComponent():
        UsdGeom.XformCommonAPI(prim).SetTranslate((0.0, 2.0, 0.0))

print("models:", [str(p.GetPath()) for p in Usd.PrimRange(stage.GetPseudoRoot(), predicate=Usd.PrimIsModel)])
print("kind of /World/Component:", Usd.ModelAPI(comp.GetPrim()).GetKind())
stage.Save()
''', usda_title="model_kinds_component.usda（抜粋）", usda='''
def Xform "World" (
    # 整理のための group
    kind = "group"
)
{
    # kind なし＝モデル階層の外
    def Scope "Markers"
    {
    }

    def Xform "Component" (
        # 葉のモデル
        kind = "component"
    )
    {
        # component の中はモデル階層の外
        def Cube "Body"
        {
        }
    }
}
'''),
        dict(title="補足：親が group でないと component もモデルにならない", run=True, py='''
from pxr import Usd, Kind

stage = Usd.Stage.CreateInMemory()
w = stage.DefinePrim("/W")
c = stage.DefinePrim("/W/C")
Usd.ModelAPI(c).SetKind(Kind.Tokens.component)
print("parent has no kind -> IsModel:", c.IsModel(), "IsComponent:", c.IsComponent())

Usd.ModelAPI(w).SetKind(Kind.Tokens.group)
print("parent is group    -> IsModel:", c.IsModel(), "IsComponent:", c.IsComponent())

sub = stage.DefinePrim("/W/C/Door")
Usd.ModelAPI(sub).SetKind(Kind.Tokens.subcomponent)
print("subcomponent IsModel:", sub.IsModel(), "IsSubComponent:", sub.IsSubComponent())
print("assembly IsA group:", Kind.Registry.IsA(Kind.Tokens.assembly, Kind.Tokens.group))
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>Usd.ModelAPI(prim).SetKind(Kind.Tokens.component)</code></td><td>kind を設定</td></tr>
<tr><td><code>Usd.ModelAPI(prim).GetKind()</code></td><td>kind を取得</td></tr>
<tr><td><code>prim.IsModel()</code> / <code>IsGroup()</code> / <code>IsComponent()</code> / <code>IsSubComponent()</code></td><td>役割の判定</td></tr>
<tr><td><code>Usd.PrimRange(root, predicate=Usd.PrimIsModel)</code></td><td>モデルだけを走査</td></tr>
<tr><td><code>Kind.Registry.IsA(a, b)</code></td><td>kind の継承関係（補足）</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="tree", title="🏙️ モデル階層を開いてみる", desc="街の例。group・assembly が component（家）をまとめ、家の中は subcomponent とふつうのプリムです。",
             tree=[dict(n="City", t="assembly", b="モデル階層", c=[
                 dict(n="Neighborhood_A", t="assembly", b="モデル階層", c=[
                     dict(n="Trees", t="group", b="モデル階層", c=[dict(n="Tree_01", t="component", b="モデル階層", c=[dict(n="Geom", t="Mesh", b="階層外")])]),
                     dict(n="House_01", t="component", b="モデル階層", c=[dict(n="Door", t="subcomponent", b="モデルではない", c=[dict(n="Knob", t="Mesh", b="階層外")]), dict(n="Walls", t="Mesh", b="階層外")]),
                 ]),
                 dict(n="StreetLights", t="group", b="モデル階層", c=[dict(n="Light_01", t="component", b="モデル階層", closed=True, c=[dict(n="Bulb", t="Sphere", b="階層外")])]),
             ])],
             hint="component より下（Geom・Walls・Knob）はモデル階層の外。Usd.PrimIsModel の走査はそこで止まります。"),
    ],
    cards=[
        ["Kind", "kind（種類）", "モデル階層での役割を示すプリムのメタデータ。"],
        ["Model Hierarchy", "モデル階層", "group・assembly・component がつながった上位構造。"],
        ["component", "コンポーネント", "自己完結した参照可能な葉のモデル。"],
        ["subcomponent", "サブコンポーネント", "component 内の重要なプリム。モデルではない。"],
        ["group", "グループ", "モデルを論理的にまとめる。"],
        ["assembly", "アセンブリ", "group のサブ kind。大きな組み合わせ。"],
        ["model", "model（抽象 kind）", "基底の抽象 kind。プリムに付けない。"],
        ["UsdPrimIsModel", "Usd.PrimIsModel", "モデルだけを走査する述語。"],
    ],
    traps=[
        ("kind は型ではない", "Scope / Xform のようなスキーマ型とは独立したメタデータ。"),
        ("model は付けない", "model は抽象 kind。"),
        ("subcomponent はモデルではない", "model を継承しない例外。IsModel は False。"),
        ("component の入れ子は禁止", "component の子孫に component は置けない→subcomponent を使う。"),
        ("親は group / assembly", "途切れるとモデル階層が成立しない（IsModel が False）。"),
        ("assembly ⊂ group", "assembly は group のサブ kind。IsGroup は assembly でも True（補足）。"),
    ],
    quiz=[
        dict(d="Content Aggregation", en="Which kind should NOT be assigned to any prim?", ja="どのプリムにも付けるべきでない kind は？", o=[["component", ""], ["model", ""], ["group", ""], ["subcomponent", ""]], a=1, x="model is an abstract kind."),
        dict(d="Content Aggregation", en="Which kind does NOT inherit from 'model'?", ja="model を継承しない kind は？", o=[["assembly (a group of models)", "assembly（モデルのまとまり）"], ["group (a grouping of models)", "group（モデルの分類）"], ["component (a leaf model)", "component（末端のモデル）"], ["subcomponent (part of a model)", "subcomponent（モデルの部分）"]], a=3, x="Subcomponent is the outlier."),
        dict(d="Data Modeling", en="A component asset needs to mark an important interior prim (like a door). Which kind should be used?", ja="component 内の重要なプリム（ドア）に付ける kind は？", o=[["component (a leaf model)", "component（末端のモデル）"], ["group (a grouping of models)", "group（モデルの分類）"], ["subcomponent (part of a model)", "subcomponent（モデルの部分）"], ["assembly (a group of models)", "assembly（モデルのまとまり）"]], a=2, x="A component cannot contain other component models as descendants."),
        dict(d="Content Aggregation", en="What kinds must all ancestors of a component model have?", ja="component の祖先が持つべき kind は？", o=[["group or assembly", "group か assembly"], ["component, like the model itself", "component（モデル自身と同じ）"], ["subcomponent at every level", "すべての階層で subcomponent"], ["No kind; ancestors are not checked", "kind なし（祖先は見ない）"]], a=0, x="all parents of a component model must have their kind metadata set to group or assembly."),
        dict(d="Pipeline Development", en="Which traversal visits only model prims?", ja="モデルのプリムだけを走査するのは？", o=[["stage.Traverse(Usd.TraverseInstanceProxies())", ""], ["Usd.PrimRange(stage.GetPseudoRoot(), predicate=Usd.PrimIsModel)", ""], ["stage.TraverseAll() filtered by prim.GetTypeName()", ""], ["stage.GetPseudoRoot().GetFilteredChildren(Usd.PrimIsActive)", ""]], a=1, x="UsdPrimIsModel 述語。"),
        dict(d="Debugging and Troubleshooting", en="A prim has kind = component but IsModel() returns False. What is the likely cause?", ja="kind=component なのに IsModel() が False。原因は？", o=[["The prim is an Xform, which cannot be a model", "Xform なのでモデルになれない"], ["kind must be authored in two layers to count", "kind は2つのレイヤーに書かないと数えられない"], ["Its parent is not a group or assembly", "親が group や assembly ではない"], ["Components are never treated as models", "component はモデルとして扱われない"]], a=2, x="補足（実行確認済み）。"),
        dict(d="Data Modeling", en="Which statement about kinds is correct?", ja="kind について正しいものは？", o=[["Kind is prim metadata, separate from schema type", "スキーマ型とは別のプリムのメタデータ"], ["Kind is a prim schema type, like Xform", "Xform のようなプリムのスキーマ型"], ["Kind is a token attribute authored on the prim", "プリムに書かれた token アトリビュート"], ["Kind is metadata on the layer, not prims", "プリムでなくレイヤーのメタデータ"]], a=0, x="Kind is not another prim type."),
        dict(d="Content Aggregation", en="What is the cost of extending kinds with a custom taxonomy?", ja="独自の kind 分類を追加するコストは？", o=[["Slower rendering in Hydra", "Hydra での描画が遅くなる"], ["Composition arcs are disabled", "合成アークが無効になる"], ["There is no cost at all", "コストはまったくない"], ["Reduced content portability", "コンテンツの移植性が下がる"]], a=3, x="Consumers need to know what your custom taxonomies mean."),
    ],
    summary=[
        "kind＝モデル階層での役割を示すメタデータ（型とは独立）",
        "model（抽象）← component / group ← assembly。subcomponent は例外",
        "component は葉。中に component を置かず、親は group / assembly",
        "モデル階層で走査を剪定（Usd.PrimIsModel）",
        "<code>Usd.ModelAPI(prim).SetKind(Kind.Tokens.component)</code>",
    ],
    new_terms="kind（Kind）／モデル階層（Model Hierarchy）／コンポーネント（Component）／アセンブリ（Assembly）",
    next="<p>第4部の10章目。次は <b>4-11 ステージの走査（Stage Traversal）</b>です。</p>",
)
