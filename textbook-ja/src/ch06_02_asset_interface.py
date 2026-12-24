"""6-2 アセットインターフェースとカプセル化（Asset Interface pt1-3 + 3つの演習）"""

BODY = r"""
<h3>何に困っていたのか</h3>
<p>アセットを使う人が、そのアセットの中の構造（どのファイルにどのプリムがあるか）を知っていないと参照できないとしたら、アセットの中身を整理し直すたびに、使っている全シーンが壊れます。家電の中の配線を知らなくてもコンセントに挿せば使えるように、アセットにも<b>外から使うための決まった口</b>が要ります。</p>
<p>アセットインターフェースは、その口です。利用者は「このファイル（ルートレイヤー）の、この入口のプリム（エントリーポイント）」だけを参照し、中の作りは作者が自由に変えられます。</p>

<h3>アセットインターフェース（Asset Interface）</h3>
<p>ステージとして開かれる、または参照でシーンに加えられるアセットには、土台となる<b>ルートレイヤー</b>があります。これを<b class="k">アセットインターフェースレイヤー</b>と呼び、アセットとやり取りする主な手段になります。さらに、メンテナーが「下流が上書きしてよい安定したもの」と定めた子孫プリム（マテリアル、サブコンポーネントなど）も<b>インターフェースの一部</b>です。</p>

<h3>エントリーポイント（Entry point）</h3>
<ul>
<li>多くのアセットは1つ以上の<b>エントリーポイントのプリム</b>を中心に組まれ、「どのプリムを参照の対象にすべきか」を示す</li>
<li>1つのエントリーポイントは、ルートレイヤーの <code>defaultPrim</code> メタデータで指定するのが一般的。合成エンジンは参照時にこれを尊重する</li>
<li>分野ごとの別の指定方法もある（例：<code>renderSettingsPrimPath</code>）</li>
<li><b>ライブラリアセット</b>（関連マテリアルのパレットなど）は1つのエントリーポイントを持たないこともある。各マテリアルを個別に参照する。数が多ければ <b>Scope</b> でまとめる</li>
<li>エントリーポイントが単なる<b>慣習</b>のこともある。<code>World</code> に特別な役割はなく、シーンをルート名前空間の外に置くための合意された親にすぎない</li>
</ul>

<h3>カプセル化（Encapsulation）</h3>
<p>アセットに含めたいものは<b>すべてエントリーポイントの子孫</b>にする。<b>リレーションシップのターゲット</b>も含みます。外にあるものは参照で持ち込まれません。</p>

<figure class="diagram">
<svg viewBox="0 0 340 150" role="img" aria-label="カプセル化の失敗と成功">
 <g font-size="10.5" font-family="monospace">
  <text x="80" y="14" text-anchor="middle" font-family="sans-serif" font-weight="700" fill="#c92a2a">✗ 外にある</text>
  <rect x="6" y="22" width="150" height="70" rx="8" fill="#fff" stroke="#c92a2a" stroke-dasharray="4 3"/>
  <text x="16" y="40" fill="#1d2330">World  ← defaultPrim</text>
  <text x="26" y="58" fill="#1d2330">└ roof</text>
  <text x="16" y="112" fill="#c92a2a">roof_mat（外）</text>
  <path d="M70 62 C 90 80, 80 95, 60 104" stroke="#c92a2a" fill="none" stroke-dasharray="3 3"/>
  <text x="80" y="136" text-anchor="middle" font-family="sans-serif" fill="#5b6475">参照で屋根が白くなる＋警告</text>
  <text x="255" y="14" text-anchor="middle" font-family="sans-serif" font-weight="700" fill="#2f9e44">✓ 内にある</text>
  <rect x="180" y="22" width="154" height="90" rx="8" fill="#fff" stroke="#2f9e44"/>
  <text x="190" y="40" fill="#1d2330">World  ← defaultPrim</text>
  <text x="200" y="58" fill="#1d2330">├ Geometry</text>
  <text x="210" y="76" fill="#1d2330">└ roof</text>
  <text x="200" y="94" fill="#1d2330">└ Looks/roof_mat</text>
  <text x="255" y="136" text-anchor="middle" font-family="sans-serif" fill="#5b6475">マテリアルも一緒に来る</text>
 </g>
</svg>
<figcaption>図1　リレーションシップのターゲットもエントリーポイントの下に</figcaption>
</figure>

<h3>階層の分割（Partitioning）</h3>
<p>見つけやすさのため、アセットの階層を分割するのが一般的です。共同作業者間の<b>名前の衝突</b>や、あいまいな意味（Sphere がマテリアルの子だったら何を意味する？）を防ぎます。</p>
<ul>
<li>組織用のプリムには<b>Scope</b> が一般に最適。Xform のような変換の意味を持たないから</li>
<li>actors と environments を分割用の Scope の下にまとめると、ルートの Scope を<b>非アクティブ化するだけで一括で外せる</b></li>
<li><b>命名規則</b>：一貫性で読みやすく</li>
<li><b>アクセスの意味（Access Semantics）</b>：プリムのどのフィールドも上書きできてしまうので、安定した編集のための規約を決める。シングル／ダブルアンダースコアで「上書きしないで」「内部用」を示すなど</li>
<li><b>埋め込まれた文脈（Embedded Context）</b>：アセットに文脈を埋め込み、「参照で取り込むもの」だと示す</li>
</ul>

<h3>演習の流れ（原典 exercise_01〜03）</h3>
<ol>
<li><b>Your First Asset</b>：export.usd ではメッシュとマテリアルに共通の祖先がない（ツリーの「root」は<b>擬似ルート（pseudo-root）</b>で、定義されたプリムではない）。<code>World</code> を作って <code>Usd.NamespaceEditor</code> で全ルートプリムを付け替える → 参照すれば全部来る</li>
<li><b>Encapsulating Your Asset</b>：屋根のマテリアルが World の外にあると、参照先では屋根が白くなり「refers to a path outside the scope of the reference … Ignoring」の警告。マテリアルを World の下へ付け替えて解決</li>
<li><b>Organizing Prim Hierarchy</b>：メッシュを <code>Geometry</code>、マテリアルを <code>Looks</code> の Scope へ。モデラーとサーフェーサーの<b>担当範囲（jurisdiction）</b>も明確になる</li>
</ol>
<div class="box tip"><span class="lbl">NamespaceEditor の利点</span><b>リレーションシップのターゲット（マテリアルバインディングなど）も自動で更新</b>してくれます。</div>
"""

EXPORT = '''
from pxr import Usd, UsdGeom, UsdShade

# export.usd の再現：ルートにメッシュとマテリアルが並ぶ
stage = Usd.Stage.CreateNew("lrg_bldgF.usda")
for n in ("walls", "roof"):
    mesh = UsdGeom.Mesh.Define(stage, f"/{n}")
    mat = UsdShade.Material.Define(stage, f"/{n}_mat")
    UsdShade.MaterialBindingAPI.Apply(mesh.GetPrim()).Bind(mat)
'''

CH = dict(
    id="6-2", part=6, title="アセットインターフェースとカプセル化", title_en="Asset Interface and Encapsulation",
    domains=["agg", "pipe", "dbg"],
    sources=[("What Is an Asset Interface?", "asset-structure/asset-structure-principles/asset-interface-pt1.html"), ("Exercise: Your First Asset", "asset-structure/asset-structure-principles/your-first-asset.html"), ("What Is an Asset Interface? (Part 2)", "asset-structure/asset-structure-principles/asset-interface-pt2.html"), ("Exercise: Encapsulating Your Asset", "asset-structure/asset-structure-principles/encapsulating-your-asset.html"), ("What Is an Asset Interface? (Part 3)", "asset-structure/asset-structure-principles/asset-interface-pt3.html"), ("Exercise: Organizing Prim Hierarchy", "asset-structure/asset-structure-principles/organizing-prim-hierarchy.html")],
    learn=[
        "アセットインターフェースレイヤーと、インターフェースに含まれる安定したプリム",
        "エントリーポイント（defaultPrim）、ライブラリアセット、慣習としての World",
        "カプセル化：リレーションシップのターゲットもエントリーポイントの下へ",
        "Scope による階層の分割と、アクセスの意味・埋め込まれた文脈",
        "<code>Usd.NamespaceEditor</code> で付け替える",
    ],
    body=BODY,
    examples=[
        dict(title="演習 1：エントリーポイントを作る（NamespaceEditor）", run=True, py=EXPORT + '''
root_prims = list(stage.GetPseudoRoot().GetChildren())
print("root prims:", [p.GetName() for p in root_prims])

world_prim = UsdGeom.Xform.Define(stage, "/World").GetPrim()
stage.SetDefaultPrim(world_prim)

# Move all root prims under new entry point prim.
editor = Usd.NamespaceEditor(stage)
for prim in root_prims:
    editor.ReparentPrim(prim, world_prim)
    # NamespaceEditor はリレーションシップのターゲットも更新する
    editor.ApplyEdits()

print("World:", [p.GetName() for p in world_prim.GetChildren()])
roof = UsdShade.MaterialBindingAPI(stage.GetPrimAtPath("/World/roof"))
print("roof binding:", roof.GetDirectBindingRel().GetTargets())
''', usda_title="lrg_bldgF.usda（付け替え後）", usda='''
#usda 1.0
(
    # エントリーポイント
    defaultPrim = "World"
)

def Xform "World"
{
    def Mesh "roof" (
        prepend apiSchemas = ["MaterialBindingAPI"]
    )
    {
        # ターゲットも /World の下に更新済み
        rel material:binding = </World/roof_mat>
    }
    # マテリアルも同じエントリーポイントの下
    def Material "roof_mat" { }
}
'''),
        dict(title="演習 2：カプセル化されていないと何が起きるか", run=True, py='''
from pxr import Usd, UsdGeom, UsdShade

asset = Usd.Stage.CreateNew("bad_bldg.usda")
asset.SetDefaultPrim(UsdGeom.Xform.Define(asset, "/World").GetPrim())
mesh = UsdGeom.Mesh.Define(asset, "/World/roof")
mat = UsdShade.Material.Define(asset, "/roof_mat")      # World の外！
UsdShade.MaterialBindingAPI.Apply(mesh.GetPrim()).Bind(mat)
asset.Save()

scene = Usd.Stage.CreateInMemory()
scene.DefinePrim("/World/lrg_bldgF_01").GetReferences().AddReference("./bad_bldg.usda")
api = UsdShade.MaterialBindingAPI(scene.GetPrimAtPath("/World/lrg_bldgF_01/roof"))
print("targets:", api.GetDirectBindingRel().GetTargets())   # 警告が出て空
print("bound material:", api.ComputeBoundMaterial()[0].GetPath() or "(none) -> 白い屋根")
'''),
        dict(title="演習 3：Geometry と Looks に整理する", run=True, py=EXPORT + '''
world_prim = UsdGeom.Xform.Define(stage, "/World").GetPrim()
stage.SetDefaultPrim(world_prim)
editor = Usd.NamespaceEditor(stage)
for prim in [p for p in stage.GetPseudoRoot().GetChildren() if p != world_prim]:
    editor.ReparentPrim(prim, world_prim)
    editor.ApplyEdits()

geom_scope = UsdGeom.Scope.Define(stage, "/World/Geometry").GetPrim()
looks_scope = UsdGeom.Scope.Define(stage, "/World/Looks").GetPrim()
default_prim_children = [p for p in world_prim.GetChildren() if p not in (geom_scope, looks_scope)]
for prim in default_prim_children:
    if prim.IsA(UsdGeom.Mesh):
        editor.ReparentPrim(prim, geom_scope)
        editor.ApplyEdits()
    elif prim.IsA(UsdShade.Material):
        editor.ReparentPrim(prim, looks_scope)
        editor.ApplyEdits()

for p in stage.Traverse():
    print(p.GetPath())
print("roof binding:", UsdShade.MaterialBindingAPI(stage.GetPrimAtPath("/World/Geometry/roof")).GetDirectBindingRel().GetTargets())
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>stage.GetPseudoRoot().GetChildren()</code></td><td>ルート直下のプリム</td></tr>
<tr><td><code>stage.SetDefaultPrim(prim)</code></td><td>エントリーポイントを指定</td></tr>
<tr><td><code>Usd.NamespaceEditor(stage)</code></td><td>名前空間の編集（付け替え・改名）</td></tr>
<tr><td><code>editor.ReparentPrim(prim, newParent)</code></td><td>親を変える（予約）</td></tr>
<tr><td><code>editor.ApplyEdits()</code></td><td>予約した編集を適用。ターゲットも更新</td></tr>
<tr><td><code>UsdGeom.Scope.Define</code></td><td>組織用のプリム（変換を持たない）</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="tree", title="🌳 整理後の lrg_bldgF", hint="タップで開閉。各プリムの役割を確認しましょう。",
             tree=[dict(n="World", t="Xform", b="defaultPrim", i="エントリーポイント。参照時にこの下がすべて来る", c=[
                 dict(n="Geometry", t="Scope", b="モデラー", i="メッシュの置き場。Scope は変換の意味を持たない", c=[dict(n="walls", t="Mesh", i="material:binding → /World/Looks/walls_mat"), dict(n="roof", t="Mesh", i="material:binding → /World/Looks/roof_mat")]),
                 dict(n="Looks", t="Scope", b="サーフェーサー", i="マテリアルの置き場。リレーションシップのターゲットもカプセル化される", c=[dict(n="walls_mat", t="Material", i="インターフェースの一部（下流が上書きしてよい）"), dict(n="roof_mat", t="Material", i="インターフェースの一部")]),
             ])]),
    ],
    cards=[
        ["Asset interface layer", "アセットインターフェースレイヤー", "アセットの土台となるルートレイヤー。主なやり取りの窓口。"],
        ["Entry point", "エントリーポイント", "参照の対象となるプリム。通常 defaultPrim。"],
        ["Library asset", "ライブラリアセット", "複数のエントリーポイントを持つ（マテリアルのパレットなど）。"],
        ["Encapsulation", "カプセル化", "アセットに含めるものをすべてエントリーポイントの下に置く。"],
        ["Pseudo-root", "擬似ルート", "ツリーの「root」。定義されたプリムではない。"],
        ["Usd.NamespaceEditor", "NamespaceEditor", "付け替え・改名を行い、ターゲットも更新する。"],
        ["Partitioning", "分割", "Scope で Geometry / Looks などに分けること。"],
    ],
    traps=[
        ("リレーションシップも対象", "マテリアルバインディングのターゲットが外にあると、参照先で無視され警告。"),
        ("World は特別ではない", "慣習で使う親。defaultPrim でなくても考えすぎない。"),
        ("Scope と Xform", "組織用には変換の意味を持たない Scope が一般に最適。"),
        ("root は pseudo-root", "usdview のツリーの root は定義されたプリムではないので参照できない。"),
        ("一括で外す", "actors/environments を Scope にまとめれば、非アクティブ化で一括除外できる。"),
    ],
    quiz=[
        dict(d="Content Aggregation", en="What is an asset interface layer?", ja="アセットインターフェースレイヤーとは？", o=[["The root layer used as the main way to interact with the asset", "アセットとやり取りする主な手段となるルートレイヤー"], ["The session layer that holds temporary edits to the asset", "アセットへの一時的な編集を持つセッションレイヤー"], ["A layer that contains only the asset's material prims", "アセットのマテリアルだけを含むレイヤー"], ["Any sublayer that the asset's root layer includes", "ルートレイヤーが含む任意のサブレイヤー"]], a=0, x=""),
        dict(d="Content Aggregation", en="How is a single asset entry point typically specified?", ja="1つのエントリーポイントは通常どう指定する？", o=[["With kind = \"entry\" on the top prim", "トップのプリムに kind = \"entry\""], ["By naming the top prim exactly Root", "トップのプリム名を Root にする"], ["With the root layer's defaultPrim metadata", "ルートレイヤーの defaultPrim メタデータ"], ["With a custom entryPoint attribute on the root", "ルートに書いたカスタム属性 entryPoint"]], a=2, x=""),
        dict(d="Debugging and Troubleshooting", en="After referencing a building, its roof renders white with a warning that a relationship target refers to a path outside the scope of the reference. What is the cause?", ja="参照した建物の屋根が白く、ターゲットが参照の範囲外という警告。原因は？", o=[["The roof's payload is currently unloaded", "屋根のペイロードがアンロードされている"], ["The wrong color variant is selected", "別の色のバリアントが選ばれている"], ["The layer holding the material is muted", "マテリアルを持つレイヤーがミュートされている"], ["The material is outside the entry point", "マテリアルがエントリーポイントの外にある"]], a=3, x="Encapsulating Your Asset。"),
        dict(d="Pipeline Development", en="Which API reparents prims while updating relationship targets such as material bindings?", ja="マテリアルバインディング等のターゲットも更新しながら付け替える API は？", o=[["Sdf.CopySpec", ""], ["Usd.NamespaceEditor", ""], ["Usd.EditContext", ""], ["UsdUtils.FlattenLayerStack", ""]], a=1, x="ReparentPrim + ApplyEdits。"),
        dict(d="Content Aggregation", en="Why are Scope prims generally best for organizational primitives?", ja="組織用に Scope が一般に最適なのはなぜ？", o=[["They render faster than other prim types", "ほかのプリム型より速く描画されるから"], ["References require a Scope as their target", "リファレンスは Scope をターゲットに要求するから"], ["They carry no extra semantics like transforms", "変換などの余分な意味を持たないから"], ["They are the only prims that can hold payloads", "ペイロードを持てる唯一のプリムだから"]], a=2, x=""),
        dict(d="Content Aggregation", en="A material library has many materials, each referenced individually. How should entry points be organized?", ja="個別に参照される多数のマテリアルのライブラリ。エントリーポイントの整理は？", o=[["Make each a separate stage", "別ステージに"], ["Use one defaultPrim only", "defaultPrim 1つ"], ["Put them in variants", "バリアントに"], ["Group them with Scope prims", "Scope でまとめる"]], a=3, x="Part 2。"),
        dict(d="Content Aggregation", en="In usdview, the 'root' item at the top of the tree view represents what?", ja="usdview ツリーの一番上の「root」は？", o=[["The stage's pseudo-root, not a defined prim", "ステージの疑似ルート（定義されたプリムではない）"], ["The layer's default prim, shown as root", "root と表示されたレイヤーのデフォルトプリム"], ["The /World prim, renamed for display", "表示用に改名された /World プリム"], ["The session layer of the stage that is open now", "今開いているステージのセッションレイヤー"]], a=0, x="Your First Asset。"),
        dict(d="Pipeline Development", en="Grouping actors and environments under partitioning scopes allows what?", ja="actors と environments を分割用 Scope にまとめると何ができる？", o=[["Automatic instancing of every grouped actor", "まとめたアクターが自動でインスタンス化される"], ["Deactivating all actors via their root scope", "ルートの Scope で全アクターを一度に除外できる"], ["Faster saving of each layer file to disk", "各レイヤーファイルのディスク保存が速くなる"], ["Nothing beyond a tidier hierarchy view", "階層が見やすくなる以外は何もない"]], a=1, x="Part 3。"),
    ],
    summary=[
        "アセットインターフェースレイヤー＝ルートレイヤー＋安定した子孫プリム",
        "エントリーポイントは通常 defaultPrim。ライブラリは Scope でまとめる",
        "カプセル化：リレーションシップのターゲットもエントリーポイントの下へ",
        "Scope で Geometry / Looks などに分割、命名・アクセスの意味・埋め込まれた文脈",
        "<code>Usd.NamespaceEditor</code> の ReparentPrim + ApplyEdits はターゲットも更新",
    ],
    new_terms="アセットインターフェース（Asset interface）／エントリーポイント（Entry point）／ライブラリアセット（Library asset）／擬似ルート（Pseudo-root）",
    next="<p>第6部の2章目。次は <b>6-3 ワークストリーム（Workstreams）</b>です。</p>",
)
