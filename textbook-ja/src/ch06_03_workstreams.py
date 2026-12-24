"""6-3 ワークストリーム（Workstreams）＋演習"""

BODY = r"""
<h3>何に困っていたのか</h3>
<p>1つのアセットでも、形を作るモデラー、質感を付けるサーフェシング担当、動きを付けるリガーなど、何人もの手が入ります。全員が1つのファイルを触ると、順番待ちや上書き事故が起きます（3-1 と同じ問題）。そこで、アセットの中身も<b>担当（ワークストリーム）ごとのレイヤーに分け</b>、アセットのルートで重ねます。各担当は自分のレイヤーだけを書けばよく、同時に作業できます。</p>

<h3>ワークストリームをレイヤーで表す</h3>
<p>組織が作る製品が1つのファイルだけでできていることはまれで、作業は論理的で保守しやすい単位に分けられます。同じように、<b>アセットもワークストリーム（workstream）をレイヤーに分けて表す</b>べきです。</p>

<h3>ユーザーワークストリーム（User workstreams）</h3>
<ul>
<li>単純なアセットは<b>1レイヤー</b>で表せる。単純さのためにそこから始めるのも良い</li>
<li>異なるツール・人・部署が、最終的なシーングラフの異なるプリム（ジオメトリとマテリアルなど）を担当するなら、<b>複数レイヤーに分ける</b>と有益</li>
<li>並行化は<b>性能面</b>でも得：一人がジオメトリ、別の人がマテリアルを反復でき、ストレージと公開時間を減らせる</li>
<li>一人で両方担当していても、<b>ツールが違えば</b>アプリごとにレイヤーを分けると、それぞれを別の成果物として追跡できる</li>
<li>理想は、各ワークストリームが<b>自分の固有の寄与だけを疎に（sparsely）</b>書き、他のワークストリームの作業を無駄に上書きしないこと</li>
</ul>

<figure class="diagram">
<svg viewBox="0 0 340 150" role="img" aria-label="ワークストリームのレイヤースタック">
 <g font-size="11">
  <rect x="80" y="6" width="180" height="32" rx="8" fill="#e7f5ff" stroke="#1c7ed6" stroke-width="2"/><text x="170" y="27" text-anchor="middle" font-weight="700" fill="#1d2330">lrg_bldgF.usd（インターフェース）</text>
  <rect x="20" y="62" width="140" height="42" rx="8" fill="#fff4e6" stroke="#e8590c"/><text x="90" y="80" text-anchor="middle" fill="#1d2330">contents/shading.usd</text><text x="90" y="96" text-anchor="middle" fill="#5b6475" font-size="10">サーフェーサー（強い）</text>
  <rect x="180" y="62" width="140" height="42" rx="8" fill="#f8f9fa" stroke="#adb5bd"/><text x="250" y="80" text-anchor="middle" fill="#1d2330">contents/geometry.usd</text><text x="250" y="96" text-anchor="middle" fill="#5b6475" font-size="10">モデラー</text>
  <path d="M140 38 L90 62 M200 38 L250 62" stroke="#adb5bd"/>
  <text x="170" y="130" text-anchor="middle" fill="#1d2330">subLayers = [ shading（先頭に挿入）, geometry ]</text>
 </g>
</svg>
<figcaption>図1　モデリングとサーフェシングを別レイヤーに。互いをブロックしない</figcaption>
</figure>

<h3>計算ワークストリーム（Computational workstreams）</h3>
<ul>
<li>アセットは<b>計算</b>でも分けられる。例：合成データのシミュレーションを複数のプロセスやマシンに分割し、結果を<b>レイヤースタックでつなぎ直す</b></li>
<li>計算ワークストリームは<b>動的</b>で、評価のたびに同じとは限らない（ワークロードを動的に複数プロセスへ分割したスタックなど）</li>
<li><b>ハイブリッド</b>もある：ユーザーが手で作った初期状態の上に、合成された動きを重ねるレイヤーなど</li>
</ul>

<div class="box warn"><span class="lbl">レイヤースタックはシンプルに</span>レイヤースタックは<b>アセットのバージョン管理システムの代わりではありません</b>。時間とともに手続き的に増え続けるような形でワークストリームを表すのは避けましょう。レイヤーを1枚解決・オープンするごとにコストがかかります。</div>

<h3>演習のポイント（exercise_04）</h3>
<ul>
<li>lrg_bldgF.usd は最初マテリアルなし（モデラーが DCC から geometry.usd を書き出した状態）</li>
<li><code>export_sparse_materials.py</code> がサーフェーシング DCC からの<b>疎なエクスポート</b>を模倣：マテリアルとバインディングだけを <code>contents/shading.usd</code> に書き、サブレイヤーの<b>先頭に挿入</b>（ジオメトリより強くするため）</li>
<li>書き込みは <code>Usd.EditContext(stage, shading_layer)</code> の中で行う（4-7 のエディットターゲット）</li>
<li>屋根の diffuseColor を (0,0,1) にして再実行 → 屋根が<b>緑から青</b>に。モデラーとサーフェーサーが互いをブロックせず独立に反復できる</li>
</ul>
"""

SETUP = '''
from pxr import Sdf, Usd, UsdGeom, UsdShade

# モデラーの成果物：contents/geometry.usda（原典では既存）
geo = Usd.Stage.CreateNew("contents/geometry.usda")
mesh = UsdGeom.Mesh.Define(geo, "/World/Geometry/large_buildingF")
for s in ("door", "window", "roof"):
    UsdGeom.Subset.Define(geo, mesh.GetPath().AppendChild(s))
geo.Save()

# アセットのインターフェースレイヤー
asset = Sdf.Layer.CreateNew("lrg_bldgF.usda")
asset.defaultPrim = "World"
asset.subLayerPaths.append("./contents/geometry.usda")
asset.Save()

def export_sparse_materials(material_data):
    stage = Usd.Stage.Open("lrg_bldgF.usda")
    shading_layer_path = "./contents/shading.usda"
    if shading_layer_path in stage.GetRootLayer().subLayerPaths:
        shading_layer = Sdf.Layer.FindOrOpen("contents/shading.usda")
    else:
        shading_layer = Sdf.Layer.CreateNew("contents/shading.usda")
        # ジオメトリより強くしたいので先頭に挿入
        stage.GetRootLayer().subLayerPaths.insert(0, shading_layer_path)
    with Usd.EditContext(stage, shading_layer):
        looks = UsdGeom.Scope.Define(stage, stage.GetDefaultPrim().GetPath().AppendChild("Looks"))
        for name, props in material_data["materials"].items():
            mtl = UsdShade.Material.Define(stage, looks.GetPath().AppendChild(name))
            shader = UsdShade.Shader.Define(stage, mtl.GetPath().AppendChild("Shader"))
            shader.CreateIdAttr("UsdPreviewSurface")
            shader.CreateInput("diffuseColor", Sdf.ValueTypeNames.Color3f).Set(props["diffuseColor"])
            mtl.CreateSurfaceOutput().ConnectToSource(shader.ConnectableAPI(), "surface")
            props["mtl_prim"] = mtl
        for prim in stage.Traverse():
            if prim.IsA(UsdGeom.Mesh) and prim.GetName() in material_data["assignments"]:
                for subset_name, mtl_name in material_data["assignments"][prim.GetName()]["subsets"].items():
                    api = UsdShade.MaterialBindingAPI.Apply(prim.GetChild(subset_name))
                    api.Bind(material_data["materials"][mtl_name]["mtl_prim"])
    stage.Save()
    return stage

def roof_color(stage):
    roof = stage.GetPrimAtPath("/World/Geometry/large_buildingF/roof")
    mtl = UsdShade.MaterialBindingAPI(roof).ComputeBoundMaterial()[0]
    return UsdShade.Shader(mtl.GetPrim().GetChild("Shader")).GetInput("diffuseColor").Get()
'''

DATA = '''
material_data = {
    "materials": {
        "door":   {"diffuseColor": (0.39, 0.4, 0.45)},
        "window": {"diffuseColor": (0.74, 0.89, 1.0)},
        "roof":   {"diffuseColor": (0.34, 0.74, 0.6)},   # 緑
    },
    "assignments": {
        "large_buildingF": {"subsets": {"door": "door", "window": "window", "roof": "roof"}},
    },
}
'''

CH = dict(
    id="6-3", part=6, title="ワークストリーム", title_en="Workstreams",
    domains=["pipe", "agg", "comp"],
    sources=[("Workstreams", "asset-structure/workstreams/index.html"), ("Modeling Workstreams With Layer Stacks", "asset-structure/workstreams/modeling-workstreams.html"), ("Exercise: Adding User Workstreams", "asset-structure/workstreams/adding-user-workstreams.html")],
    learn=[
        "ワークストリームをレイヤー（レイヤースタック）で表す理由と利点",
        "ユーザー／計算／ハイブリッドのワークストリーム",
        "疎に書く（sparse）こと、レイヤースタックをシンプルに保つこと",
        "演習：サーフェーシングを shading レイヤーとして足す",
    ],
    body=BODY,
    examples=[
        dict(title="演習：疎なマテリアル書き出しを shading レイヤーへ", run=True, py=SETUP + DATA + '''
stage = export_sparse_materials(material_data)
print("subLayers:", stage.GetRootLayer().subLayerPaths)
print("roof:", roof_color(stage))
# geometry レイヤーは一切変わらない（疎な書き出し）
print("geometry has Looks?", bool(Sdf.Layer.FindOrOpen("contents/geometry.usda").GetPrimAtPath("/World/Looks")))
''', usda_title="contents/shading.usda（抜粋）", usda='''
#usda 1.0
# サーフェーサーの寄与だけ（疎）
over "World"
{
    over "Geometry"
    {
        over "large_buildingF"
        {
            # 既存のサブセットにバインドだけ追加
            over "roof" (
                prepend apiSchemas = ["MaterialBindingAPI"]
            )
            {
                rel material:binding = </World/Looks/roof>
            }
        }
    }
    def Scope "Looks"
    {
        # マテリアルの定義はこのレイヤーだけ
        def Material "roof" { }
    }
}
'''),
        dict(title="演習：屋根の色を変えて再エクスポート", run=True, py=SETUP + DATA + '''
stage = export_sparse_materials(material_data)
print("before:", roof_color(stage))
material_data["materials"]["roof"]["diffuseColor"] = (0.0, 0.0, 1.0)   # 青に
stage = export_sparse_materials(material_data)
print("after: ", roof_color(stage))
print("subLayers:", stage.GetRootLayer().subLayerPaths)    # 重複して追加されない
'''),
        dict(title="補足：計算ワークストリームをレイヤースタックでつなぐ", run=True, py='''
from pxr import Sdf, Usd, UsdGeom

# 4つのプロセスがそれぞれ担当分のプリムだけを書く想定
paths = []
for worker in range(4):
    layer = Sdf.Layer.CreateNew(f"sim_part_{worker}.usda")
    st = Usd.Stage.Open(layer)
    for i in range(worker * 3, worker * 3 + 3):
        UsdGeom.Xform.Define(st, f"/World/Robot_{i:02d}").AddTranslateOp().Set((i, 0, 0))
    layer.Save()
    paths.append(layer.identifier)

root = Sdf.Layer.CreateNew("sim_result.usda")
root.subLayerPaths = paths            # 結果をレイヤースタックで束ねる
root.Save()
stage = Usd.Stage.Open(root)
print(len(list(stage.Traverse())) - 1, "robots composed from", len(paths), "layers")
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>layer.subLayerPaths.insert(0, path)</code></td><td>最も強いサブレイヤーとして追加</td></tr>
<tr><td><code>Sdf.Layer.FindOrOpen(path)</code></td><td>既存レイヤーを再利用</td></tr>
<tr><td><code>Usd.EditContext(stage, layer)</code></td><td>with 内の書き込み先を切り替える</td></tr>
<tr><td><code>UsdShade.MaterialBindingAPI.Apply(prim).Bind(mtl)</code></td><td>バインドだけを疎に書く</td></tr>
<tr><td><code>UsdGeom.Subset</code></td><td>メッシュの面の部分集合（マテリアルの割り当て単位）</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="layers", title="🧱 ワークストリームの重なり", desc="レイヤーの ON/OFF で、屋根のマテリアルがどのワークストリームから来ているかを見ます。",
             root="lrg_bldgF.usd（インターフェース）", rootFile="lrg_bldgF.usd", base={"/World": "Xform"},
             order=["/World/Geometry", "/World/Looks"],
             layers=[
                 dict(file="contents/shading.usd（サーフェーサー）", prims={"/World/Looks": "Scope", "/World/Looks/roof": "Material"},
                      vals={"/World/Geometry/large_buildingF/roof": {"material:binding": "/World/Looks/roof"}, "/World/Looks/roof": {"diffuseColor": "blue"}}),
                 dict(file="contents/geometry.usd（モデラー）", prims={"/World/Geometry": "Scope", "/World/Geometry/large_buildingF": "Mesh", "/World/Geometry/large_buildingF/roof": "GeomSubset"}),
             ],
             note="shading を OFF にするとマテリアルのない状態（モデラーだけ）。geometry を OFF にすると、バインド先のメッシュがないので over は何も作らない。"),
    ],
    cards=[
        ["Workstream", "ワークストリーム", "部署・ツール・プロセスごとの作業の流れ。レイヤーで表す。"],
        ["User workstream", "ユーザーワークストリーム", "人やツールごとの作業（モデリング、サーフェシングなど）。"],
        ["Computational workstream", "計算ワークストリーム", "プロセスやマシンに分割した計算結果。動的なことも。"],
        ["Hybrid workstream", "ハイブリッド", "手作業の初期状態＋合成された動きなど。"],
        ["Sparse authoring", "疎な書き込み", "自分の寄与だけを書き、他を上書きしない。"],
        ["GeomSubset", "ジオメトリサブセット", "メッシュの面の部分集合。マテリアルの割り当てに使う。"],
    ],
    traps=[
        ("バージョン管理の代わりではない", "レイヤースタックをバージョン履歴として増やし続けない。1枚ごとに解決・オープンのコスト。"),
        ("shading を強く", "マテリアルのレイヤーはジオメトリより強くしたいので先頭に insert(0)。"),
        ("1人でもツールが違えば分ける", "アプリごとに分けると別成果物として追跡できる。"),
        ("疎に書く", "他のワークストリームの値を不必要に上書きしない。"),
    ],
    quiz=[
        dict(d="Pipeline Development", en="Why split an asset's geometry and materials into separate layers?", ja="ジオメトリとマテリアルを別レイヤーに分ける理由は？", o=[["So different artists and tools can iterate in parallel", "異なる人やツールが並行して反復できるように"], ["Because USD requires one layer per prim type", "USD はプリム型ごとに1レイヤーを求めるから"], ["Because instancing only works on split layers", "分けたレイヤーでしかインスタンス化できないから"], ["To avoid having to compose the asset at all later", "後でアセットを合成しなくて済むようにするため"]], a=0, x=""),
        dict(d="Pipeline Development", en="What should each workstream ideally author?", ja="各ワークストリームは理想的に何を書くべき？", o=[["A complete copy of the asset to edit", "編集用にアセット全体のコピー"], ["Everything, overwriting the other teams", "すべて（他チームを上書き）"], ["Only metadata, and never any of its properties", "メタデータだけ（プロパティは一切書かない）"], ["Only its own unique contributions, sparsely", "自分固有の寄与だけを疎に"]], a=3, x=""),
        dict(d="Pipeline Development", en="What does Learn OpenUSD warn against regarding layer stacks?", ja="原典はレイヤースタックについて何を戒めている？", o=[["Using more than two sublayers in any single asset", "1つのアセットで3枚以上のサブレイヤーを使うこと"], ["Using them as versioning or growing them by script", "バージョン管理の代わりや、スクリプトで増やし続けること"], ["Putting the asset's materials into a sublayer", "アセットのマテリアルをサブレイヤーに置くこと"], ["Saving sublayers in the binary .usdc format", "サブレイヤーをバイナリの .usdc で保存すること"]], a=1, x="各レイヤーに解決・オープンのコスト。"),
        dict(d="Pipeline Development", en="A synthetic data simulation is partitioned across multiple machines. How can the results be stitched together?", ja="合成データのシミュレーションを複数マシンに分割。結果をどうつなぐ？", o=[["With variant sets", "バリアントセット"], ["With relocates", "relocates"], ["With a layer stack", "レイヤースタックで"], ["With specializes", "specializes"]], a=2, x="計算ワークストリーム。"),
        dict(d="Composition", en="The exercise inserts shading.usd at index 0 of subLayerPaths. Why?", ja="演習で shading.usd を subLayerPaths の先頭に挿入するのはなぜ？", o=[["To make it stronger than the geometry layer", "ジオメトリのレイヤーより強くするため"], ["To make it weaker than the geometry layer", "ジオメトリのレイヤーより弱くするため"], ["Because materials must always be at index 0", "マテリアルは常に 0 番に置く決まりだから"], ["So that it is loaded lazily on demand", "必要なときに遅れて読み込ませるため"]], a=0, x="先頭が最強。"),
        dict(d="Pipeline Development", en="Which construct directs writes to the shading layer while using stage-level APIs?", ja="ステージの API を使いつつ shading レイヤーに書き込ませるのは？", o=[["stage.SetEditTarget(shading_layer.identifier)", ""], ["Sdf.CopySpec(shading_layer, stage.GetRootLayer())", ""], ["stage.MuteLayer(shading_layer.identifier)", ""], ["Usd.EditContext(stage, shading_layer)", ""]], a=3, x="エディットターゲット。"),
        dict(d="Pipeline Development", en="A single artist uses different DCC tools for geometry and materials. Is splitting into layers still useful?", ja="1人が別々のツールでジオメトリとマテリアルを作る。分ける価値は？", o=[["No, only multi-person teams gain anything", "いいえ。複数人のチームでしか意味がない"], ["Only when the asset also uses payloads for its data", "アセットがデータにペイロードも使うときだけ"], ["Yes, each workstream can be tracked separately", "はい。作業ごとに別々に追跡できる"], ["Only for assets that contain animation", "アニメーションを含むアセットだけ"]], a=2, x=""),
        dict(d="Pipeline Development", en="Which is an example of a hybrid workstream?", ja="ハイブリッドなワークストリームの例は？", o=[["A single layer holding only modeled geometry", "モデリングしたジオメトリだけの1枚のレイヤー"], ["Generated motion over a hand-made start state", "手作業の初期状態に生成した動きを重ねる"], ["A layer that is muted during review sessions", "レビュー中にミュートされるレイヤー"], ["The session layer of an artist's open stage", "アーティストが開いたステージのセッションレイヤー"]], a=1, x=""),
    ],
    summary=[
        "アセットもワークストリームごとにレイヤーへ分ける（単純なら1枚から）",
        "ユーザー／計算／ハイブリッドのワークストリーム",
        "各ワークストリームは自分の寄与だけを疎に書く",
        "レイヤースタックはシンプルに。バージョン管理の代わりではない",
        "演習：<code>EditContext</code> で shading レイヤーに書き、<code>insert(0)</code> で強くする",
    ],
    new_terms="ワークストリーム（Workstream）／計算ワークストリーム（Computational workstream）／疎な書き込み（Sparse authoring）",
    next="<p>第6部の3章目。次は <b>6-4 アセットのパラメーター化（Asset Parameterization）</b>です。</p>",
)
