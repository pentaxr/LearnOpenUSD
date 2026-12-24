"""7-2 データ抽出（What Is Data Extraction? + ジオメトリ／マテリアル抽出の演習）"""
import importlib.util
from pathlib import Path
_s = importlib.util.spec_from_file_location("_obj2usd", Path(__file__).with_name("_obj2usd.py"))
O = importlib.util.module_from_spec(_s); _s.loader.exec_module(O)

BODY = r"""
<h3>何をする段階か</h3>
<p>ほかの形式（OBJ、FBX、DCC 独自の形式など）のデータを USD にするとき、いきなり「スタジオの決まりどおりの完成形」に作り変えようとすると、変換のどこで何が起きたのか分からなくなります。そこで原典は、まず<b>元の形式に忠実に、できるだけそのまま USD に写す</b>段階（抽出）と、そのあとで用途に合わせて作り変える段階（変換、7-4）を分けることを勧めています。</p>
<p>流れは、①元ファイルを読む → ②元のデータの単位（メッシュ、マテリアル、グループなど）をほぼ1対1で USD のプリムにする → ③足りない情報（単位や上方向）だけを補う → ④usdchecker で確かめる、です。</p>

<h3>データ抽出の利点</h3>
<ul>
<li>出力された USD が、ソース形式で見ていたときと<b>同じように「見える」</b>。開発者にもエンドユーザーにも理解・デバッグしやすい（4原則の<b>読みやすさ</b>に直結）</li>
<li><b>ラウンドトリップ</b>（往復変換）が簡単になる</li>
<li>変換フェーズのすべての処理に<b>共通の土台</b>を与える</li>
</ul>

<h3>一時データ（Transient data）</h3>
<p>抽出フェーズの出力は、しばしば<b>一時データ</b>として扱われます。エクスポーターの作者は抽出結果をディスクに書かず、エンドユーザー向けに変換したものだけを出力することが多いのです。</p>
<div class="box tip"><span class="lbl">推奨</span>抽出したステージに<b>メモリ上でアクセスできる</b>ようにするか、<b>ディスクに書き出せる</b>オプションを用意しましょう。独自の変換ステップを書きたいサードパーティ開発者にとって価値があり、ないと変換を<b>リバースエンジニアリング</b>する羽目になります。</div>
<p>変換フェーズで役立つ一時データの例：</p>
<div class="scroll-x"><table>
<tr><th>例</th><th>一時データの形</th></tr>
<tr><td>テクスチャ・マテリアル変換（FBX → glTF など）</td><td>中間テクスチャマップ、シェーダー定義、色の値。捨てる、または反復のためにキャッシュ</td></tr>
<tr><td>メタデータ（CAD の BIM 情報、公差、設計メモ）</td><td>残す情報のフィルタ、JSON・XML・PDF・Excel などの<b>サイドカーファイル</b></td></tr>
<tr><td>LoD 変換</td><td>中間メッシュ表現や LoD 選択のメタデータ。USD や出力形式が LoD を標準で持たないので、変換で特定の LoD を選ぶ</td></tr>
</table></div>

<h3>概念的データマッピング（Conceptual data mapping）</h3>
<p>2つの形式の間で直接かつ忠実に抽出するには、データモデルをどう写すかの分析が欠かせません。共通点が多く簡単なこともあれば、USD のどの概念にも直接対応しない<b>スキーマのギャップ</b>が見つかることもあります。ギャップを見つけて新しいスキーマを提案することは、エコシステムを豊かにします。</p>
<div class="box note"><span class="lbl">構造体の表し方</span>ソースに構造体・レコードのようなまとまったデータ型があるとき、USD にはネイティブの struct 型がないので、<b>名前空間の接頭辞つき属性</b>（例 <code>osm:street:maxspeed</code>）でまとめるのが標準的なやり方です（4-5 参照）。</div>
<p><b>マッピング文書</b>を作る利点：抽出実装のデータ仕様になり、関係者が要件に参加できる／ソース形式・OpenUSD・公式実装の変化に合わせて更新する／コミュニティへのフィードバックやスキーマギャップの議論に使える／サードパーティがサポート範囲を理解し、独自の変換を作れる。USD と MaterialX の概念マッピングも例として公開されています。</p>

<h3>OBJ → USD のマッピング（演習で実装）</h3>
<div class="scroll-x"><table>
<tr><th>OBJ（Assimp）</th><th>OpenUSD</th></tr>
<tr><td>オブジェクト名 <code>o Cube</code></td><td><code>UsdGeom.Mesh</code>（名前は <code>Tf.MakeValidIdentifier</code> で整える）</td></tr>
<tr><td>頂点 <code>v</code></td><td><code>points</code>（OBJ は全体で1つの頂点リスト、USD はメッシュごと。Assimp がメッシュごとに分けてくれる）</td></tr>
<tr><td>面 <code>f</code>（面ごとのインデックス）</td><td><code>faceVertexIndices</code>（平らな1本）＋ <code>faceVertexCounts</code>（面ごとの頂点数）</td></tr>
<tr><td>法線 <code>vn</code></td><td><code>normals</code>（あれば）。<code>subdivisionScheme = none</code></td></tr>
<tr><td><code>newmtl Material.001</code></td><td><code>UsdShade.Material</code> <code>/Material_001</code> ＋ <code>UsdPreviewSurface</code></td></tr>
<tr><td><code>Kd / Ke / Ks</code></td><td><code>diffuseColor / emissiveColor / specularColor</code>（<code>useSpecularWorkflow = 1</code>）</td></tr>
<tr><td><code>Ns</code>（shininess）</td><td><code>roughness = 1 - sqrt(Ns / 1000)</code></td></tr>
<tr><td><code>usemtl</code></td><td><code>MaterialBindingAPI.Bind</code></td></tr>
</table></div>
<p>属性値の設定は2通り：<code>CreatePointsAttr(値)</code> のようにデフォルト値を渡す方法と、<code>CreateFaceVertexCountsAttr().Set(値)</code> の方法。<code>Set()</code> ならタイムサンプルも書けます。</p>
<p>usdview の結果：球は<b>スムーズな法線</b>、円錐は<b>ファセット</b>のまま。法線のアーティスティックな意図が保たれます。マテリアルを見るときは <b>Lights &gt; Enable Default Dome Light</b> を有効に。マテリアルの <code>outputs:surface</code> はシェーダーにつながっています（マテリアルグラフの出力をマテリアルへ「ロフト」）。</p>
"""

SETUP_GEOM = O.HEAD + O.transform() + O.MAIN

CH = dict(
    id="7-2", part=7, title="データ抽出", title_en="Data Extraction",
    domains=["dx", "model", "vis"],
    sources=[("Data Extraction", "data-exchange/data-extraction/index.html"), ("What Is Data Extraction?", "data-exchange/data-extraction/what-is-data-extraction.html"), ("Exercise: Extracting Geometry", "data-exchange/data-extraction/exercise-extracting-geometry.html"), ("Exercise: Extracting Materials", "data-exchange/data-extraction/exercise-extracting-materials.html")],
    learn=[
        "データ抽出の3つの利点",
        "一時データと、抽出結果へのアクセスを提供する理由",
        "概念的データマッピングとマッピング文書",
        "演習：OBJ のジオメトリとマテリアルを USD へ",
    ],
    body=BODY,
    examples=[
        dict(title="演習：ジオメトリを抽出する", run=True, files=O.FILES, setup=SETUP_GEOM,
             py=O.extract(geometry=True, materials=False, metadata=False) + O.run() + '''
for prim in stage.Traverse():
    m = UsdGeom.Mesh(prim)
    print(prim.GetName(), "points:", len(m.GetPointsAttr().Get()),
          "faces:", len(m.GetFaceVertexCountsAttr().Get()), "normals:", m.GetNormalsAttr().HasValue())
''', note="骨格（HEAD・transform・main）は 7-1 と同じなので省略しています。",
             usda_title="shapes.usda（Cube の抜粋）", usda='''
#usda 1.0

# OBJ の o Cube → Mesh（名前は有効な識別子に）
def Mesh "Cube"
{
    # 面ごとの頂点数
    int[] faceVertexCounts = [4, 4, 4, 4, 4, 4]
    # 平らなインデックス列
    int[] faceVertexIndices = [0, 1, 2, 3, ...]
    # 法線（OBJ の vn）
    normal3f[] normals = [...]
    point3f[] points = [(-1, -1, -1.48), ...]
    # ポリゴンとして扱う
    uniform token subdivisionScheme = "none"
}
'''),
        dict(title="演習：マテリアルを抽出してバインドする", run=True, files=O.FILES, setup=SETUP_GEOM,
             py=O.extract(geometry=True, materials=True, metadata=False) + O.run() + '''
for prim in stage.Traverse():
    if prim.IsA(UsdShade.Material):
        sh = UsdShade.Shader(prim.GetChild("Shader"))
        print(prim.GetName(), "diffuse", tuple(round(c, 3) for c in sh.GetInput("diffuseColor").Get()),
              "roughness", round(sh.GetInput("roughness").Get(), 3))
for name in ("Cube", "Sphere", "Cone"):
    mat = UsdShade.MaterialBindingAPI(stage.GetPrimAtPath("/" + name)).ComputeBoundMaterial()[0]
    print(name, "->", mat.GetPath())
''', usda_title="shapes.usda（マテリアルの抜粋）", usda='''
# Material.001 → Material_001（. を _ に）
def Material "Material_001"
{
    # マテリアルグラフの出力
    token outputs:surface.connect = </Material_001/Shader.outputs:surface>

    def Shader "Shader"
    {
        uniform token info:id = "UsdPreviewSurface"
        # OBJ の Kd
        color3f inputs:diffuseColor = (0.001, 0, 0.8)
        # 1 - sqrt(Ns / 1000)
        float inputs:roughness = 0.08
        # OBJ に合わせてスペキュラーワークフロー
        int inputs:useSpecularWorkflow = 1
    }
}
'''),
        dict(title="補足：Tf.MakeValidIdentifier の働き", run=True, py='''
from pxr import Tf
for name in ["Material.001", "my mesh", "3D-Body", "Cube"]:
    print(f"{name!r:16} -> {Tf.MakeValidIdentifier(name)!r}")
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>Tf.MakeValidIdentifier(name)</code></td><td>無効な文字を _ に置き換えてプリム名にする</td></tr>
<tr><td><code>UsdGeom.Mesh.Define</code></td><td>メッシュを定義</td></tr>
<tr><td><code>CreatePointsAttr / CreateFaceVertexCountsAttr / CreateFaceVertexIndicesAttr</code></td><td>形状</td></tr>
<tr><td><code>CreateSubdivisionSchemeAttr(UsdGeom.Tokens.none)</code></td><td>ポリゴンとして扱う</td></tr>
<tr><td><code>CreateNormalsAttr</code></td><td>法線（あれば）</td></tr>
<tr><td><code>UsdShade.Material / Shader.Define</code>、<code>CreateIdAttr("UsdPreviewSurface")</code></td><td>マテリアルグラフ</td></tr>
<tr><td><code>material.CreateSurfaceOutput().ConnectToSource(...)</code></td><td>出力をつなぐ</td></tr>
<tr><td><code>UsdShade.MaterialBindingAPI.Apply(prim).Bind(mat)</code></td><td>バインド</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="raw", title="🔢 面のインデックスを平らにする", desc="OBJ の面（面ごとのインデックス）を、USD の faceVertexCounts と faceVertexIndices に変換する様子を見ます。",
             html="""<div class="chips" id="fvM"><button type="button" data-v="0">四角2枚</button><button type="button" data-v="1">三角＋四角</button><button type="button" data-v="2">五角形1枚</button></div><pre class="code" id="fvT" style="margin-top:8px"></pre>""",
             js="""{const S=[[[0,1,2,3],[4,5,6,7]],[[0,1,2],[2,3,4,5]],[[0,1,2,3,4]]];const T=document.getElementById('fvT');
const d=i=>{document.querySelectorAll('#fvM button').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.v===i));const f=S[i];
T.textContent='OBJ faces (Assimp mesh.indices):\\n  '+JSON.stringify(f)+'\\n\\nUSD:\\n  faceVertexCounts  = '+JSON.stringify(f.map(x=>x.length))+'\\n  faceVertexIndices = '+JSON.stringify(f.flat())};
document.getElementById('fvM').addEventListener('click',e=>{const b=e.target.closest('button');if(b)d(+b.dataset.v)});d(0);}"""),
    ],
    cards=[
        ["Data extraction", "データ抽出", "ソースへの忠実さを保って USD に写すフェーズ。"],
        ["Transient data", "一時データ", "抽出結果など、最終出力に残らない中間データ。"],
        ["Round-tripping", "ラウンドトリップ", "往復変換。抽出が直接だと簡単になる。"],
        ["Conceptual data mapping", "概念的データマッピング", "2形式のデータモデルの対応を分析・文書化すること。"],
        ["Schema gap", "スキーマのギャップ", "USD のどの概念にも直接対応しないデータモデル。"],
        ["Sidecar file", "サイドカーファイル", "JSON などの付随ファイル。メタデータの一時データの形。"],
        ["faceVertexCounts / faceVertexIndices", "面頂点数／面頂点インデックス", "USD のメッシュの面の表し方。"],
    ],
    traps=[
        ("OBJ と USD の頂点リスト", "OBJ は全体で1つ、USD はメッシュごと（Assimp が分けてくれる）。"),
        ("面は平らに", "USD は平らなインデックス列＋面ごとの頂点数。"),
        ("SubD に注意", "OBJ は SubD を持たないので subdivisionScheme = none。既定は catmullClark。"),
        ("名前の無効文字", "Material.001 の . は無効。<code>Tf.MakeValidIdentifier</code> で _ に。"),
        ("struct はない", "まとまったデータは名前空間つき属性で表す。"),
        ("抽出結果も公開を", "メモリやディスクで抽出結果にアクセスできるようにすると、サードパーティが変換を作れる。"),
    ],
    quiz=[
        dict(d="Data Exchange", en="Which is a benefit of data extraction?", ja="データ抽出の利点は？", o=[["It always makes the output file smaller than the source", "出力ファイルが常にソースより小さくなる"], ["It removes the need for any transformation step", "変換の段階がまったく不要になる"], ["It hides the source structure from downstream users", "下流の利用者からソースの構造を隠せる"], ["Output mirrors the source, easing debugging and round trips", "出力がソースと同じ形で往復しやすい"]], a=3, x=""),
        dict(d="Data Exchange", en="Why should exporters optionally expose the extracted stage (in memory or on disk)?", ja="エクスポーターが抽出結果を（メモリやディスクで）公開すべき理由は？", o=[["usdchecker can only validate a stage written to disk", "usdchecker はディスク上のステージしか検証できない"], ["Others can write their own transforms on top", "他社がその上に独自の変換を書ける"], ["Exposing the stage makes rendering noticeably faster", "ステージを公開すると描画が目に見えて速くなる"], ["The USD specification requires every exporter to do it", "USD の仕様がすべてのエクスポーターに求めている"]], a=1, x=""),
        dict(d="Data Exchange", en="How does Learn OpenUSD recommend representing a struct-like grouped data type from a source format in USD?", ja="ソースの構造体のようなデータを USD で表す推奨方法は？", o=[["A native USD struct value type", "USD ネイティブの struct 値型"], ["A separate layer for each field", "フィールドごとの別レイヤー"], ["Namespace-prefixed attributes", "名前空間の接頭辞つき属性"], ["A variant set with one variant per field", "フィールドごとのバリアントを持つセット"]], a=2, x="USD にはネイティブの struct 型がない。"),
        dict(d="Data Exchange", en="An OBJ face list [[0,1,2,3],[4,5,6]] maps to which USD arrays?", ja="OBJ の面 [[0,1,2,3],[4,5,6]] は USD で？", o=[["faceVertexCounts=[4,3], faceVertexIndices=[0,1,2,3,4,5,6]", ""], ["faceVertexCounts=[2], faceVertexIndices=[[0,1,2,3],[4,5,6]]", ""], ["faceVertexCounts=[7], faceVertexIndices=[0..6]", ""], ["points=[[0,1,2,3],[4,5,6]]", ""]], a=0, x=""),
        dict(d="Data Exchange", en="Why does obj2usd set subdivisionScheme to none?", ja="obj2usd が subdivisionScheme を none にする理由は？", o=[["Meshes with no subdivision save to disk faster", "細分化なしのメッシュは保存が速いから"], ["usdchecker rejects meshes that use catmullClark", "usdchecker は catmullClark のメッシュを拒否するから"], ["OBJ has no SubD, so meshes stay polygonal", "OBJ に SubD はないので、ポリゴンのまま保つ"], ["Instancing only works on non-subdivided meshes", "インスタンス化は細分化なしのメッシュでしか働かないから"]], a=2, x=""),
        dict(d="Data Exchange", en="An OBJ material is named 'Material.001'. What prim name does Tf.MakeValidIdentifier produce?", ja="OBJ のマテリアル名 'Material.001' は Tf.MakeValidIdentifier で何になる？", o=[["Material_001", ""], ["Material001", ""], ["Material.001", ""], ["_Material_001", ""]], a=0, x="補足・実行確認済み。"),
        dict(d="Data Exchange", en="obj2usd maps OBJ shininess (Ns) to which UsdPreviewSurface input?", ja="obj2usd は OBJ の shininess（Ns）を UsdPreviewSurface のどの入力へ写す？", o=[["metallic = clamp(Ns / 1000, 0, 1)", ""], ["opacity = 1 - (Ns / 1000) ** 2", ""], ["clearcoatRoughness = Ns / 1000", ""], ["roughness = 1 - sqrt(Ns / 1000)", ""]], a=3, x=""),
        dict(d="Data Exchange", en="What is a schema gap?", ja="スキーマのギャップとは？", o=[["A sublayer that is missing from the stack", "スタックから欠けているサブレイヤー"], ["Source data with no direct counterpart in USD", "USD に対応物がない他形式のデータ"], ["An API schema that was never registered", "登録されていない API スキーマ"], ["A typo in a schema's registered name", "スキーマの登録名にある綴りの誤り"]], a=1, x="新しいスキーマの提案につながる。"),
        dict(d="Visualization", en="After extracting materials, the shapes look unshaded in usdview. What should you check first?", ja="マテリアル抽出後、usdview で陰影が見えない。まず確認すべきは？", o=[["File > Reload All Layers Now", "File > Reload All Layers Now"], ["Show > Abstract Prims Only (Class)", "Show > Abstract Prims Only (Class)"], ["View > Camera > Up Axis > Z-Up", "View > Camera > Up Axis > Z-Up"], ["Lights > Enable Default Dome Light", "Lights > Enable Default Dome Light"]], a=3, x="演習の attention。"),
        dict(d="Data Exchange", en="Which is an example of transient data that may be persisted for later transformation?", ja="後の変換のために保持されうる一時データの例は？", o=[["The final .usdz package sent to clients", "客先に送る最終の .usdz パッケージ"], ["Intermediate LoD meshes or LoD selection data", "中間の LoD メッシュや LoD 選択データ"], ["The session layer of the exporter's stage", "エクスポーターのステージのセッションレイヤー"], ["The defaultPrim metadata of the root layer", "ルートレイヤーの defaultPrim メタデータ"]], a=1, x=""),
    ],
    summary=[
        "抽出の利点：ソースと同じように見える、ラウンドトリップ容易、変換の共通の土台",
        "抽出結果は一時データになりがち。メモリかディスクでアクセスできるようにする",
        "概念的データマッピングで対応とスキーマのギャップを文書化",
        "OBJ：面を平らに（counts + indices）、法線、subdivisionScheme=none",
        "マテリアル：<code>Tf.MakeValidIdentifier</code>、UsdPreviewSurface、Bind",
    ],
    new_terms="一時データ（Transient data）／概念的データマッピング（Conceptual data mapping）／スキーマのギャップ（Schema gap）／サイドカーファイル（Sidecar file）",
    next="<p>第7部の2章目。次は <b>7-3 アセット検証（Asset Validation）</b>です。</p>",
)
