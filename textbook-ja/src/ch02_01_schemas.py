"""2-1 スキーマ（Schemas）"""

BODY = r"""
<div class="box note"><span class="lbl">第2部のねらい</span>プリムは、スキーマがなければただの空の入れ物です。適切なスキーマがあると、ライト・変換・ジオメトリなど、<b>ほかのアプリも理解できるもの</b>になります。第2部では、こうした標準の部品（スキーマ）を使ってシーンの基本要素を作ります。</div>

<h3>何に困っていたのか</h3>
<p>アプリごとに「球」や「ライト」のデータの持ち方が違うと、Maya で作った球を別のアプリで開いたとき、半径がどの名前のどの数字なのか分かりません。昔はファイルを渡すたびに、アプリ間で対応表を作って変換していました（補足：一般的な問題）。</p>
<p>スキーマは、「球なら <code>radius</code> という double の属性を持つ」のように、<b>種類ごとのデータの形を全員で決めておく</b>ものです。プリムに型 <code>Sphere</code> を付ければ、どのアプリも同じ名前で半径を読めます。さらに、型とは別に「物理の性質」「マテリアルの割り当て」のような機能を後から足す仕組み（API スキーマ）もあります。Unity でいえば、型は GameObject の種類、API スキーマは後から付けるコンポーネントに近いものです（たとえは補足）。</p>

<h3>スキーマとは</h3>
<p>スキーマ（Schema）は、プリムに<b class="k">意味</b>を与えます。「この要素は何か？ どんな能力を持つか？」です。スキーマは、3D や 3D 以外の概念を OpenUSD で記述・交換するための<b>データモデル</b>と、任意の <b>API</b> を定義します。</p>
<p>スキーマは、シーン要素の振る舞いを決めるアトリビュートやリレーションシップを書いたり読んだりするための<b class="k">設計図（blueprint）</b>です。各プリムは、自分が何であるかを示す型付きスキーマのプロパティと<b>フォールバック値</b>を暗黙に持っています。たとえば Sphere スキーマでは <code>double radius = 1</code> と定義されているので、すべての Sphere は既定で半径 1 の倍精度浮動小数点数を持ちます。</p>

<h3>スキーマは「データモデル」であって「実装」ではない</h3>
<ul>
<li>スキーマは主に、データの解釈ルールを文書化した<b>データモデル</b>。振る舞いの実装を含むとは限らない（例：<code>UsdPhysics</code> スキーマに物理エンジンは付いてこない）</li>
<li>開発者がスキーマ API に振る舞いを入れることもできるが、必須ではない</li>
<li>配布しやすい<b>コードレススキーマ（codeless schema）</b>の流れがあり、スキーマはより軽く、データモデリングに集中していく傾向</li>
<li>実際の振る舞いは、ランタイムのほかのサブシステムが担える</li>
</ul>

<h3>2種類のスキーマ：IsA と API</h3>
<figure class="diagram">
<svg viewBox="0 0 340 196" role="img" aria-label="IsA スキーマは1つだけ、API スキーマはいくつでも">
 <g font-size="11">
  <rect x="100" y="8" width="140" height="44" rx="8" fill="#ebfbee" stroke="#76b900" stroke-width="2"/>
  <text x="170" y="27" text-anchor="middle" font-weight="700" fill="#1d2330">プリム /World/Cube</text>
  <text x="170" y="43" text-anchor="middle" fill="#5b6475" font-family="monospace">typeName = "Cube"</text>
  <rect x="10" y="80" width="140" height="104" rx="8" fill="#e7f5ff" stroke="#1c7ed6"/>
  <text x="80" y="98" text-anchor="middle" font-weight="700" fill="#1d2330">IsA スキーマ</text>
  <text x="80" y="114" text-anchor="middle" fill="#1d2330">「何であるか」</text>
  <text x="80" y="132" text-anchor="middle" fill="#1c7ed6" font-family="monospace">Cube</text>
  <text x="80" y="152" text-anchor="middle" fill="#5b6475">1プリムに1つだけ</text>
  <text x="80" y="170" text-anchor="middle" fill="#5b6475">typeName で指定</text>
  <rect x="190" y="80" width="140" height="104" rx="8" fill="#fff4e6" stroke="#e8590c"/>
  <text x="260" y="98" text-anchor="middle" font-weight="700" fill="#1d2330">API スキーマ</text>
  <text x="260" y="114" text-anchor="middle" fill="#1d2330">「何ができるか」</text>
  <text x="260" y="132" text-anchor="middle" fill="#e8590c" font-family="monospace" font-size="9.5">RigidBodyAPI</text>
  <text x="260" y="146" text-anchor="middle" fill="#e8590c" font-family="monospace" font-size="9.5">CollectionAPI:lights</text>
  <text x="260" y="170" text-anchor="middle" fill="#5b6475">apiSchemas に追加</text>
  <path d="M140 52 L90 80 M200 52 L250 80" stroke="#76b900" stroke-width="2"/>
 </g>
</svg>
<figcaption>図1　IsA は「is a（〜である）」、API は「has（〜を持つ）」</figcaption>
</figure>

<h3>IsA スキーマ（Typed / Prim schema）</h3>
<ul>
<li>プリムが<b class="k">何であるか</b>を示す。別名 Typed schema、Prim schema</li>
<li><b class="k">1つのプリムが従える IsA スキーマは1つだけ</b></li>
<li>プリムの <code>typeName</code> メタデータで割り当てる</li>
<li>すべての型付きスキーマの基底クラス <code>UsdTyped</code> から派生する（だから typed と呼ばれる）</li>
</ul>
<table>
<tr><th>種類</th><th>特徴</th><th>例</th></tr>
<tr><td><b>具象（concrete）</b></td><td>シーンにプリムとして実体化できる。スキーマ定義に name と <b>typeName</b> の両方がある</td><td><code>UsdGeomMesh</code>、<code>UsdGeomScope</code></td></tr>
<tr><td><b>抽象（abstract / non-concrete）</b></td><td>name はあるが typeName がない。関連する具象スキーマの<b>基底クラス</b>になる</td><td><code>UsdGeomPointBased</code>（Mesh や BasisCurves の基底）</td></tr>
</table>

<h3>API スキーマ</h3>
<ul>
<li>IsA スキーマに似ているが <b class="k">typeName を指定しない</b> → 非具象（non-concrete）</li>
<li>クラス名は一般に <b>「API」で終わる</b>（例：<code>UsdShadeConnectableAPI</code>）</li>
<li>API スキーマのプロパティは、スキーマの基本名でキャメルケースの名前空間がつく。例：<code>UsdPhysics.RigidBodyAPI.CreateVelocityAttr()</code> → <code>physics:velocity</code></li>
<li>分類：<b>非適用（non-applied）／適用（applied）</b>、適用の中に<b>単一適用（single-apply）／複数適用（multiple-apply）</b>。複数適用は、同じプリムに<b>インスタンス名を変えて何度も</b>適用できる</li>
<li>typeName は変えず、<code>apiSchemas</code> メタデータで<b>リスト編集（list-edit）</b>される。<code>HasAPI</code> で問い合わせる</li>
<li>すでに型のあるプリムに付けて、振る舞いを決めるプロパティを追加する</li>
</ul>

<h3>よく出る組み込みスキーマ</h3>
<table>
<tr><th>スキーマ</th><th>種類</th><th>中身</th></tr>
<tr><td><code>UsdGeomSphere</code></td><td>IsA</td><td>UsdGeom：メッシュ・カメラ・カーブなどのジオメトリ、変換、可視性など</td></tr>
<tr><td><code>UsdLuxDiskLight</code></td><td>IsA</td><td>UsdLux：光源。DiskLight 自身の属性（radius）＋ <b>LightAPI</b> 由来の属性（intensity）で光を定義</td></tr>
<tr><td><code>UsdPhysicsRigidBodyAPI</code></td><td>API</td><td>任意の <code>UsdGeomXformable</code> に剛体シミュレーション用の物理プロパティを追加</td></tr>
</table>
"""

CH = dict(
    id="2-1", part=2, title="スキーマ", title_en="Schemas",
    domains=["model", "cust", "pipe"],
    sources=[("Scene Description Blueprints", "scene-description-blueprints/index.html"), ("Schemas", "scene-description-blueprints/schemas.html")],
    learn=[
        "スキーマ（Schema）＝プリムに意味を与える設計図（データモデル＋任意の API）",
        "IsA スキーマ（Typed）と API スキーマの違い",
        "具象（concrete）と抽象（abstract）、<code>UsdTyped</code>",
        "API スキーマの分類：applied / non-applied、single-apply / multiple-apply",
        "<code>typeName</code>・<code>apiSchemas</code>・<code>IsA</code>・<code>HasAPI</code>・<code>Usd.SchemaRegistry</code>",
    ],
    body=BODY,
    examples=[
        dict(title="例1：IsA スキーマ（UsdGeom.Sphere と UsdLux.DiskLight）", run=True, py='''
from pxr import Usd, UsdGeom, UsdLux

stage = Usd.Stage.CreateInMemory()
# UsdGeom の IsA スキーマ
sphere = UsdGeom.Sphere.Define(stage, "/World/Sphere")
sphere.GetRadiusAttr().Set(10)

# UsdLux の IsA スキーマ
disk = UsdLux.DiskLight.Define(stage, "/World/Lights/DiskLight")
# DiskLight 自身が定義する属性名
print(disk.GetSchemaAttributeNames())
# radius は DiskLight、intensity は LightAPI 由来
disk.GetRadiusAttr().Set(0.4)
disk.GetIntensityAttr().Set(1000)
print(stage.GetRootLayer().ExportToString())
''', usda_title="出力（抜粋）", usda='''
def Xform "Lights"
{
    # typeName = DiskLight（IsA スキーマ）
    def DiskLight "DiskLight"
    {
        # UsdLux の属性は inputs: 名前空間つき
        float inputs:intensity = 1000
        float inputs:radius = 0.4
    }
}
''', note="UsdLux の属性は <code>inputs:</code> で始まる名前で保存されます（補足・実行確認済み）。"),
        dict(title="例2：API スキーマを適用する（RigidBodyAPI と複数適用）", run=True, py='''
from pxr import Usd, UsdGeom, UsdPhysics, Gf

stage = Usd.Stage.CreateInMemory()
cube = UsdGeom.Cube.Define(stage, "/World/Cube")
prim = cube.GetPrim()

# 単一適用の API スキーマ
rb = UsdPhysics.RigidBodyAPI.Apply(prim)
rb.CreateVelocityAttr(Gf.Vec3f(5, 0, 0))

# 複数適用の API スキーマ（インスタンス名を変えて2回）
Usd.CollectionAPI.Apply(prim, "lights")
Usd.CollectionAPI.Apply(prim, "shadow")

print("typeName:", prim.GetTypeName())
print("IsA Gprim:", prim.IsA(UsdGeom.Gprim))
print("HasAPI RigidBody:", prim.HasAPI(UsdPhysics.RigidBodyAPI))
print("applied:", prim.GetAppliedSchemas())
print(stage.GetRootLayer().ExportToString())
''', usda_title="出力", usda='''
def Cube "Cube" (
    # API スキーマは apiSchemas にリスト編集で追加
    prepend apiSchemas = ["PhysicsRigidBodyAPI", "CollectionAPI:lights", "CollectionAPI:shadow"]
)
{
    # RigidBodyAPI の属性は physics: 名前空間
    vector3f physics:velocity = (5, 0, 0)
}
''', note="typeName は Cube のまま変わりません。API スキーマは「足す」もの、IsA は「決める」ものです。"),
        dict(title="例3：スキーマレジストリで調べる", run=True, py='''
from pxr import Usd, UsdGeom

info = Usd.SchemaRegistry.FindSchemaInfo(UsdGeom.Sphere)
print("identifier:", info.identifier, "kind:", info.kind)
print("typeName:", Usd.SchemaRegistry.GetSchemaTypeName(UsdGeom.Sphere))
# 具象か抽象か
print("Mesh concrete?", Usd.SchemaRegistry.IsConcrete(UsdGeom.Mesh))
print("PointBased concrete?", Usd.SchemaRegistry.IsConcrete(UsdGeom.PointBased))
''', note="<code>IsConcrete</code> は原典外の補足 API です。"),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>UsdGeom.Sphere.Define(stage, path)</code></td><td>IsA スキーマでプリムを定義（typeName を設定）</td></tr>
<tr><td><code>UsdPhysics.RigidBodyAPI.Apply(prim)</code></td><td>API スキーマを適用（apiSchemas に追加）</td></tr>
<tr><td><code>Usd.CollectionAPI.Apply(prim, "name")</code></td><td>複数適用 API スキーマ（インスタンス名つき）</td></tr>
<tr><td><code>prim.IsA(UsdGeom.Xformable)</code></td><td>IsA スキーマ（継承も含む）の判定</td></tr>
<tr><td><code>prim.HasAPI(UsdPhysics.RigidBodyAPI)</code></td><td>API スキーマの判定</td></tr>
<tr><td><code>Usd.SchemaRegistry.FindSchemaInfo()</code> / <code>GetSchemaTypeName()</code></td><td>登録済みスキーマの情報／typeName</td></tr>
<tr><td><code>schema.GetSchemaAttributeNames()</code></td><td>スキーマが定義する属性名</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="choice", title="🧬 IsA？ それとも API？",
             prompt="スキーマ名をタップすると分類が出ます。",
             options=[
                 dict(label="UsdGeomMesh", html="<b>IsA・具象</b>：typeName <code>Mesh</code>。プリムとして実体化できる。"),
                 dict(label="UsdGeomPointBased", html="<b>IsA・抽象</b>：typeName なし。Mesh や BasisCurves の基底クラス。"),
                 dict(label="UsdPhysicsRigidBodyAPI", html="<b>API・単一適用</b>：apiSchemas に <code>PhysicsRigidBodyAPI</code>。"),
                 dict(label="UsdCollectionAPI", html="<b>API・複数適用</b>：<code>CollectionAPI:lights</code> のようにインスタンス名をつけて何度でも。"),
                 dict(label="UsdShadeConnectableAPI", html="<b>API・非適用（補足）</b>：apiSchemas に書かず、既存プリムを包んで接続の操作を提供する。"),
                 dict(label="UsdGeomScope", html="<b>IsA・具象</b>：変換を持たないグループ。"),
                 dict(label="UsdTyped", html="<b>すべての IsA スキーマの基底クラス</b>。"),
             ]),
        dict(kind="sorter", title="🌳 継承の順に並べる（基底 → 派生）", desc="Mesh の継承チェーン（補足）を上から基底順に。",
             top="基底（一般的）", bottom="派生（具体的）",
             items=[["UsdTyped", "全 IsA の基底"], ["UsdGeomImageable", "表示できるもの"], ["UsdGeomXformable", "変換を持てる"], ["UsdGeomGprim", "ジオメトリの基本"], ["UsdGeomPointBased", "点を持つ（抽象）"], ["UsdGeomMesh", "具象"]]),
    ],
    cards=[
        ["Schema", "スキーマ", "プリムに意味を与える設計図。データモデル＋任意の API。"],
        ["IsA Schema", "IsA スキーマ", "プリムが何であるか。Typed / Prim schema。1つだけ。"],
        ["API Schema", "API スキーマ", "プリムが何をできるか。apiSchemas で追加。"],
        ["typeName", "型名", "IsA スキーマを割り当てるメタデータ。"],
        ["apiSchemas", "apiSchemas", "適用された API スキーマを並べるメタデータ（リスト編集）。"],
        ["Concrete / Abstract", "具象／抽象", "実体化できる（typeName あり）／基底クラス（typeName なし）。"],
        ["Multiple-apply", "複数適用", "インスタンス名を変えて同じプリムに何度も適用できる API スキーマ。"],
        ["Codeless schema", "コードレススキーマ", "C++/Python コードなしで配布できる、データモデル中心のスキーマ。"],
    ],
    traps=[
        ("IsA は1つだけ", "1つのプリムに IsA スキーマは1つだけ。API スキーマはいくつでも。"),
        ("API スキーマは typeName を変えない", "API スキーマは apiSchemas メタデータにリスト編集で追加され、typeName は変わらない。"),
        ("スキーマ≠実装", "UsdPhysics スキーマに物理エンジンは含まれない。スキーマは主にデータモデル。"),
        ("抽象スキーマは実体化できない", "UsdGeomPointBased などは基底クラス。typeName を持たない。"),
        ("API スキーマの属性名", "RigidBodyAPI の velocity は <code>physics:velocity</code> のように名前空間がつく。"),
    ],
    quiz=[
        dict(d="Data Modeling", en="How many IsA schemas can a single prim subscribe to at one time?", ja="1つのプリムが同時に従える IsA スキーマの数は？", o=[["Up to two", "2つまで"], ["Unlimited", "無制限"], ["None; IsA schemas are applied to layers", "0（レイヤーに適用）"], ["Exactly one", "1つ"]], a=3, x="IsA は「何であるか」なので1つだけ。"),
        dict(d="Customizing USD", en="Which statement about API schemas is correct?", ja="API スキーマについて正しいのは？", o=[["They are listed in apiSchemas; query with HasAPI", "apiSchemas に記録され、HasAPI で調べる"], ["They set the prim's typeName when applied", "適用するとプリムの typeName を設定する"], ["They can be applied only to typeless prims", "型なしプリムにだけ適用できる"], ["They must always ship with a C++ runtime implementation", "必ず C++ のランタイム実装を伴う"]], a=0, x="API スキーマは typeName を変えず、apiSchemas にリスト編集で追加されます。"),
        dict(d="Customizing USD", en="You need to apply the same API schema to a prim several times with different instance names. What kind of API schema is required?", ja="同じ API スキーマをインスタンス名を変えて何度も適用したい。必要な種類は？", o=[["Single-apply", "単一適用"], ["Non-applied API", "非適用 API"], ["Multiple-apply", "複数適用"], ["Abstract IsA", "抽象 IsA"]], a=2, x="例：CollectionAPI:lights、CollectionAPI:shadow。"),
        dict(d="Data Modeling", en="Why can't you define a prim of type PointBased?", ja="PointBased 型のプリムを定義できないのはなぜ？", o=[["It is an API schema, so it can only be applied", "API スキーマなので適用しかできない"], ["It is an abstract IsA schema with no typeName", "typeName のない抽象 IsA だから"], ["It was deprecated and removed from UsdGeom", "廃止されて UsdGeom から消えたから"], ["It requires a physics plugin to be loaded", "物理プラグインの読み込みが必要だから"]], a=1, x="UsdGeomPointBased は Mesh や BasisCurves の基底。"),
        dict(d="Customizing USD", en="Applying UsdPhysics.RigidBodyAPI and calling CreateVelocityAttr() creates an attribute with which name?", ja="RigidBodyAPI の CreateVelocityAttr() で作られる属性名は？", o=[["velocity", ""], ["RigidBodyAPI:velocity", ""], ["physics:velocity", ""], ["rigidBody.velocity", ""]], a=2, x="API スキーマのプロパティはスキーマの基本名で名前空間がつきます。"),
        dict(d="Data Modeling", en="Which base class do all IsA (typed) schemas derive from?", ja="すべての IsA（typed）スキーマの基底クラスは？", o=[["UsdSchemaBase only", ""], ["UsdAPISchemaBase", ""], ["SdfLayer", ""], ["UsdTyped", ""]], a=3, x="UsdTyped（だから typed schema と呼ばれる）。UsdAPISchemaBase は API スキーマ側の基底（補足）。"),
    ],
    summary=[
        "スキーマ＝プリムに意味を与える設計図（データモデル中心、実装は任意）",
        "IsA（Typed）：何であるか。typeName で1つだけ。基底は UsdTyped",
        "IsA は具象（typeName あり）と抽象（基底クラス）",
        "API：何ができるか。apiSchemas に追加、HasAPI で確認。single / multiple-apply",
        "例：UsdGeomSphere・UsdLuxDiskLight（IsA）、UsdPhysicsRigidBodyAPI（API）",
    ],
    new_terms="IsA スキーマ（IsA Schema）／API スキーマ（API Schema）／具象・抽象（Concrete / Abstract）／単一適用・複数適用（Single / Multiple-apply）／コードレススキーマ（Codeless schema）",
    next="<p>第2部の1章目。次は <b>2-2 スコープ（Scope）</b>で、変換を持たないグループ用プリムを学びます。</p>",
)
