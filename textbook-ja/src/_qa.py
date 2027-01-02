"""質疑応答コラム（Q&A Column）

学習者が質疑応答で聞いた「分かりづらかったところ」を、関係する章の本文末に
コラムとして載せる。原典にない説明なので、ページ上では「補足」と明記される。

各項目: dict(ch=章ID, q=質問, a=一言の答え, body=[HTML 文字列 または (lang, 見出し, コード)])
lang は "py" / "usda" / "out" / "none"。新しい質問はこのリストの末尾に足す。
"""

QA = [
# ---------------------------------------------------------------- 1-6 パス
dict(ch="1-6", asked="2026-12-14",
 q="Sdf.Path を作って AppendChild しただけで、/World には何が定義される？パスだけ？",
 a="パスを作っただけでは何も起きない。<code>DefinePrim</code> などを呼んだときに、その住所にプリムが作られる。",
 body=[
  "<p>パスは「住所」、プリムはその住所に建つ「家」です。<code>Sdf.Path</code> と <code>AppendChild</code> は文字列の計算と同じで、ステージを一切見ません。そのため、プリムがまだなくても <code>GetParentPath()</code> は答えを返します。</p>",
  ("py", "Python", '''world = Sdf.Path("/World")              # 住所を作るだけ
geometry = world.AppendChild("Geometry")  # /World/Geometry（まだ何もない）
stage.DefinePrim(world)                  # ここで /World にプリムができる
stage.DefinePrim(geometry)               # 型なしのプリム
UsdGeom.Sphere.Define(stage, geometry.AppendChild("Sphere"))  # Sphere 型'''),
  ("usda", "結果のレイヤー（実行確認済み）", '''def "World"                  # 型なし（DefinePrim は型を指定しない）
{
    def "Geometry"           # 型なし
    {
        def Sphere "Sphere"  # Sphere 型
        {
        }
    }
}'''),
  "<p><code>def Xform \"World\"</code> にしたいときは <code>UsdGeom.Xform.Define(stage, world)</code> を使います。</p>",
  "<p class=\"small\"><b>ひっかけ：</b>「Sdf.Path を作ればプリムができる」は誤り。プリムを作るのは <code>Define</code> 系の関数です。</p>",
 ]),
# ---------------------------------------------------------------- 1-8 モジュール
dict(ch="1-8", asked="2026-12-14",
 q="Sdf ってなに？Usd とどう違うの？",
 a="Scene Description Foundation の略。合成する前の、1枚のレイヤーの中身をそのまま読み書きする層。",
 body=[
  "<ul><li><code>Usd</code>（Usd.Stage, Usd.Prim）：複数のレイヤーを合成した<b>結果</b>を見る</li><li><code>Sdf</code>：合成する<b>前</b>の、1枚のレイヤーの中身を見る</li></ul>",
  "<p>Unity にたとえると、Usd は「シーンに置かれて最終的にこう見える」側、Sdf は「元のアセットファイルの中身」側です。</p>",
  "<table><tr><th>よく出る API</th><th>役割</th></tr><tr><td><code>Sdf.Layer</code></td><td>レイヤー（.usda ファイル）そのもの</td></tr><tr><td><code>Sdf.Path</code></td><td><code>/World/Cube.size</code> のようなパス</td></tr><tr><td><code>Sdf.PrimSpec</code> など</td><td>レイヤーの中のプリムスペック・プロパティスペック</td></tr><tr><td><code>Sdf.ValueTypeNames</code></td><td><code>Float</code> や <code>Token</code> などの型名</td></tr><tr><td><code>Sdf.ChangeBlock</code></td><td>大量の編集をまとめて速くする</td></tr></table>",
  "<p class=\"small\"><b>ひっかけ：</b>「ある値がどのレイヤーに書かれているか」「どのレイヤーを直接編集するか」は Sdf 側の話。「最終的にどの値になるか」は Usd 側の話。</p>",
 ]),
# ---------------------------------------------------------------- 1-9 メタデータ
dict(ch="1-9", asked="2026-12-14",
 q="メタデータの「辞書型」がよく分からない",
 a="値が Python の dict（キーと値の組の入れ物）になっているメタデータのこと。代表は customData と assetInfo。",
 body=[
  "<p>ふつうのメタデータは値が1つだけ（<code>kind = \"component\"</code>）。辞書型は中にキーと値の組をいくつでも持て、入れ子にもできます。</p>",
  ("usda", "usda", '''customData = {                 # 箱（辞書）
    string author = "yuki"     # キー author → 値
    bool reviewed = 1          # キー reviewed → 値
    dictionary studio = {      # 辞書の中に辞書
        string dept = "fx"
    }
}'''),
  ("py", "Python", '''prim.SetCustomDataByKey("author", "yuki")     # 1キーだけ書く
prim.SetCustomDataByKey("studio:dept", "fx")  # : で入れ子に
print(prim.GetCustomData())                   # dict が返る'''),
  "<p><b>試験で大事なのは合成のされ方です。</b>ふつうのメタデータは一番強いレイヤーの値が丸ごと勝ちます。辞書型は<b>キーごと</b>に合成されます。弱いレイヤーに <code>name</code>、強いレイヤーに <code>version</code> があれば、結果は両方のキーを持ちます。</p>",
  "<p class=\"small\"><b>ひっかけ：</b><code>SetCustomData(dict)</code> / <code>SetAssetInfo(dict)</code> は、そのレイヤーの辞書を<b>丸ごと置き換え</b>る。1キーだけ変えるなら <code>...ByKey</code>。</p>",
 ]),
# ---------------------------------------------------------------- 2-1 スキーマ
dict(ch="2-1", asked="2026-12-15",
 q="IsA スキーマの「具象」と「抽象」のイメージが湧かない",
 a="C# の普通のクラスと抽象クラスの関係とほぼ同じ。具象は def の型名にでき、抽象は共通部分をまとめた親クラス。",
 body=[
  "<ul><li><b>具象（Concrete）</b>：<code>def Sphere \"Ball\"</code> のようにそのままプリムの型になれる。例：Sphere, Cube, Mesh, Xform, Scope, Camera, DiskLight。<code>UsdGeom.Sphere.Define</code> がある</li><li><b>抽象（Abstract）</b>：それ自体は型にしない「親クラス」。例：Imageable, Xformable, Boundable, Gprim。<code>Define</code> がない（<code>UsdGeom.Gprim.Define</code> は存在しないことを確認済み）</li></ul>",
  ("none", "継承のツリー", '''Imageable       (抽象) visibility, purpose
 ├ Scope       (具象)
 └ Xformable   (抽象) xformOpOrder
    ├ Xform    (具象)
    └ Boundable (抽象) extent
       └ Gprim (抽象) displayColor など
          ├ Sphere (具象) radius
          ├ Cube   (具象) size
          └ Mesh   (具象) points, faceVertexIndices…'''),
  "<p>Unity なら、<code>Renderer</code>（抽象）は直接付けられず <code>MeshRenderer</code>（具象）を付ける関係に近いです。抽象スキーマは「まとめて扱う」ときに使います。<code>prim.IsA(UsdGeom.Gprim)</code> は Sphere でも Cube でも True です。</p>",
  "<p class=\"small\"><b>ひっかけ：</b>3-3 の「抽象プリム」は <code>class</code> 指定子のプリムのことで、IsA スキーマの抽象・具象とは別の話。</p>",
 ]),
dict(ch="2-1", asked="2026-12-15",
 q="複数適用 API スキーマの「複数」とは何が複数なの？",
 a="同じ API スキーマを1つのプリムに適用する回数。インスタンス名を変えれば何回でも付けられる。",
 body=[
  "<ul><li><b>単一適用</b>：1プリムに1回だけ。例：MaterialBindingAPI, LightAPI</li><li><b>複数適用</b>：名前を変えて何個でも。代表例は CollectionAPI</li></ul>",
  ("py", "Python", '''prim = stage.DefinePrim("/World", "Xform")
Usd.CollectionAPI.Apply(prim, "chairs")  # 1つ目
Usd.CollectionAPI.Apply(prim, "lights")  # 2つ目'''),
  ("usda", "usda（実行確認済み）", '''def Xform "World" (
    # API名:インスタンス名 で並ぶ
    prepend apiSchemas = ["CollectionAPI:chairs", "CollectionAPI:lights"]
)'''),
  "<p>アトリビュートも <code>collection:chairs:includes</code> と <code>collection:lights:includes</code> のように名前で分かれるので、ぶつかりません。DiskLight の <code>CollectionAPI:lightLink</code> と <code>CollectionAPI:shadowLink</code> もこれです。Unity で同じコンポーネントを1つの GameObject に2つ付けるイメージです。</p>",
  "<p class=\"small\"><b>ひっかけ：</b>複数適用の <code>Apply</code> にはインスタンス名が必須。</p>",
 ]),
dict(ch="2-1", asked="2026-12-15",
 q="DiskLight の GetSchemaAttributeNames() に intensity が入っていないのはなぜ？",
 a="この関数は IsA スキーマ（型）の系統が定義する名前だけを返す。intensity は適用 API スキーマの LightAPI 由来なので入らない。",
 body=[
  ("out", "実行結果（実行確認済み）", '''disk.GetSchemaAttributeNames()
→ ['visibility', 'purpose', 'xformOpOrder', 'extent', 'inputs:radius']'''),
  "<p>visibility と purpose は Imageable、xformOpOrder は Xformable、extent は Boundable、inputs:radius は DiskLight 自身から来ています。DiskLight の型には LightAPI が最初から組み込みで適用されていて、<code>disk.GetIntensityAttr()</code> はそこへ届くための便利な関数です。</p>",
  ("py", "全部のアトリビュートを見たいとき", '''prim = disk.GetPrim()
prim.GetAppliedSchemas()             # ['LightAPI', 'CollectionAPI:lightLink', ...]
[a.GetName() for a in prim.GetAttributes()]   # inputs:intensity なども入る'''),
  "<p class=\"small\"><b>ひっかけ：</b>「GetSchemaAttributeNames は適用 API スキーマの属性も返す」は誤り。API 側は <code>UsdLux.LightAPI.GetSchemaAttributeNames()</code> で見る。</p>",
 ]),
# ---------------------------------------------------------------- 2-2 Scope
dict(ch="2-2", asked="2026-12-15",
 q="Scope は IsA スキーマの具象クラス？",
 a="はい、具象です。ただし Imageable を直接継承し、Xformable を継承していないので、トランスフォームを持てない。",
 body=[
  "<p><code>def Scope \"Looks\"</code> と書け、<code>UsdGeom.Scope.Define</code> もあります（<code>Usd.SchemaRegistry.IsConcrete</code> が True になることを確認済み）。持つ属性は visibility と purpose だけで、xformOpOrder はありません。</p>",
  "<ul><li>Scope：動かせない、ただの整理用フォルダ（<code>/World/Looks</code> や <code>/World/Lights</code>）</li><li>Xform：トランスフォームを持てるグループ</li></ul>",
  "<p class=\"small\"><b>ひっかけ：</b>「Scope にトランスフォームを設定して子をまとめて動かす」は誤り。動かしたいグループは Xform にする。</p>",
 ]),
# ---------------------------------------------------------------- 2-3 Xform
dict(ch="2-3", asked="2026-12-15",
 q="Xform を「変換」と訳すのはどう？移動・回転・スケールの総称だよね？",
 a="その理解で合っている。Xform は transform の略で、移動・回転・スケールをまとめた呼び名。",
 body=[
  "<p>USD ではほかに <code>orient</code>（クォータニオン回転）や <code>transform</code>（4x4 行列そのもの）も xformOp として使えます。「変換」は数学の座標変換の意味なので誤りではありませんが、CG の現場や Unity では「トランスフォーム」のほうが通じやすいです。試験は英語なので、<code>xformOp</code>・<code>xformOpOrder</code>・<code>transform</code> を英語のまま覚えましょう。</p>",
 ]),
# ---------------------------------------------------------------- 2-5 ライト
dict(ch="2-5", asked="2026-12-15",
 q="MeshLightAPI を付けるとメッシュが光る？光源として設定される？光るだけならシェーダーでいいのでは？",
 a="光源として設定される。そのメッシュ全体がエリアライトとして周りを照らし、影を落とす。",
 body=[
  "<ul><li><b>発光シェーダー（emissive）</b>：面が明るく見えるだけで、レンダラーにとっては光源ではない。パストレーサーでは間接光で少し照らすがノイズが出やすく、ラスタライザではまったく照らさない</li><li><b>MeshLightAPI</b>：光源として登録されるので、直接光としてきれいに計算される。強さや色は <code>inputs:intensity</code>・<code>inputs:color</code>、ライトリンクの対象にもなる</li></ul>",
  "<p>「見た目が光っていればよい」ならシェーダー、「その形で部屋を照らしたい」なら MeshLightAPI。実際は両方を付けて見た目と照明をそろえることが多いです（一般的なレンダラーの挙動）。</p>",
 ]),
dict(ch="2-5", asked="2026-12-15",
 q="ライトの IES プロファイルはどうやって設定する？",
 a="UsdLux.ShapingAPI をライトに適用し、inputs:shaping:ies:file に IES ファイルのパスを入れる。",
 body=[
  ("py", "Python", '''light = UsdLux.SphereLight.Define(stage, "/Spot")
shaping = UsdLux.ShapingAPI.Apply(light.GetPrim())
shaping.CreateShapingIesFileAttr(Sdf.AssetPath("./lights/downlight.ies"))  # IESファイル
shaping.CreateShapingIesAngleScaleAttr(0.0)  # 配光の広がりの拡大縮小
shaping.CreateShapingIesNormalizeAttr(True)  # 明るさは変えず形だけ使う'''),
  ("usda", "usda", '''def SphereLight "Spot" (
    prepend apiSchemas = ["ShapingAPI"]   # 配光 API を適用
)
{
    asset inputs:shaping:ies:file = @./lights/downlight.ies@  # IESファイル
    bool inputs:shaping:ies:normalize = 1                     # 形だけ使う
}'''),
  "<p>同じ ShapingAPI で、スポットライトの円錐（<code>inputs:shaping:cone:angle</code>・<code>cone:softness</code>）や中心への集中（<code>inputs:shaping:focus</code>）も設定できます。対応するかはレンダラーによります。</p>",
 ]),
dict(ch="2-5", asked="2026-12-15",
 q="平行光とエリアライトが区別されるのは、無限遠かどうか、という理解？",
 a="ほぼ合っている。「無限遠にあるか、空間内の位置と大きさを持つか」で区別すると正確。",
 body=[
  "<ul><li><b>DistantLight</b>：無限に遠い光源。光線はすべて平行で距離による減衰がなく、効くのは向き（回転）だけ。太陽に使い、<code>inputs:angle</code> で見かけの大きさ（影のぼけ）を決める</li><li><b>エリアライト</b>（Rect / Disk / Sphere / Cylinder）：位置と面積を持ち、距離の2乗で弱まる。近いほど影が柔らかい</li></ul>",
  "<p>試験向けには分類も押さえておきます。位置と範囲を持つライトは <b>BoundableLightBase</b>、無限遠扱いの DistantLight と DomeLight は <b>NonboundableLightBase</b> です。</p>",
 ]),
# ---------------------------------------------------------------- 2-6 マテリアル
dict(ch="2-6", asked="2026-12-16",
 q="info:id、inputs:、outputs: の説明が何を言っているのか分からない",
 a="関数の「呼び出し」をデータで書いていると考える。info:id が使う関数、inputs: が引数、outputs: が戻り値。",
 body=[
  "<p>Shader プリム自体は中身のコードを持たない「空のノード」です。<code>info:id</code> に名前を入れて「レンダラーが知っている UsdPreviewSurface を使って」と指定します。Unity の Shader Graph なら「Sample Texture 2D ノード」のようなノード名にあたります。</p>",
  ("usda", "usda（実行確認済み）", '''def Material "Red"
{
    # マテリアルの表面＝シェーダーの出力につなぐ
    token outputs:surface.connect = </Looks/Red/Surface.outputs:surface>

    def Shader "Surface"
    {
        uniform token info:id = "UsdPreviewSurface"  # 使う関数（実装）
        color3f inputs:diffuseColor = (1, 0, 0)     # 引数：ベースカラー
        float inputs:roughness = 0.4                # 引数：ラフネス
        token outputs:surface                       # 戻り値：表面の結果
    }
}'''),
  "<p><b>UsdPreviewSurface</b> は Pixar が仕様を公開している小さな PBR シェーダーで、どのアプリも同じ仕様で実装するので見た目がほぼそろいます。</p>",
  "<p class=\"small\"><b>ひっかけ：</b><code>inputs:</code> / <code>outputs:</code> は単なる名前の付け方ではなく、<code>.connect</code> でつないでノードグラフを作るための名前空間。<code>info:id</code> は <code>uniform</code>（時間で変えられない）。</p>",
 ]),
dict(ch="2-6", asked="2026-12-16",
 q="info:id には他にどんな値が入り得る？",
 a="そのノードが何のノードかを示す名前が入る。USD 標準のものと、レンダラーや規格ごとのものがある。",
 body=[
  "<ul><li><b>USD 標準</b>：<code>UsdPreviewSurface</code>（PBR 表面）、<code>UsdUVTexture</code>（画像テクスチャ）、<code>UsdPrimvarReader_float2</code> など（ほかに _float / _float3 / _int / _string など）、<code>UsdTransform2d</code>（UV の移動・回転・拡大）</li><li><b>規格・レンダラーごと</b>：MaterialX の <code>ND_standard_surface_surfaceshader</code>、RenderMan の <code>PxrSurface</code> など</li></ul>",
  "<p>典型的な組み合わせは、<code>UsdPrimvarReader_float2</code> で UV を読み、<code>UsdUVTexture</code> で画像を引き、その色を <code>UsdPreviewSurface</code> の <code>diffuseColor</code> につなぐ3ノード構成です。どれも同じ Shader プリムで、info:id だけが違います。レンダラーは id を <b>Sdr（Shader Definition Registry）</b>で引いて入力・出力を調べます。</p>",
 ]),
dict(ch="2-6", asked="2026-12-16",
 q="CreateIdAttr の「Id」は何？この2行を文章にすると？",
 a="作る属性 info:id の API 名が id なので CreateIdAttr。2行で「UsdPreviewSurface として動くシェーダーノードを1つ作る」。",
 body=[
  ("py", "Python", '''surf = UsdShade.Shader.Define(stage, "/World/Looks/PrimvarColor/PreviewSurface")
surf.CreateIdAttr("UsdPreviewSurface")'''),
  "<p>1行目は「そのパスに型が Shader のプリムを定義し、扱うオブジェクトを surf に入れる」。2行目は「そのシェーダーに info:id 属性を作り、値を UsdPreviewSurface にする」です。</p>",
  "<p>スキーマクラスには、属性ごとに <code>Create&lt;属性名&gt;Attr()</code> と <code>Get&lt;属性名&gt;Attr()</code> が自動で作られます。<code>radius</code> → <code>GetRadiusAttr</code>、<code>inputs:intensity</code> → <code>CreateIntensityAttr</code> のように、名前を見ればどの属性か分かります。</p>",
 ]),
# ---------------------------------------------------------------- 3-1 レイヤー
dict(ch="3-1", asked="2026-12-17",
 q="Light のレイヤーが一番強く、Box が弱かったのは LIVRPS と関係ある？",
 a="関係はあるが別の段階の話。これはサブレイヤーの並び順で決まる強さで、LIVRPS の L（Local）の中での順番。",
 body=[
  "<p><code>subLayers</code> のリストは<b>前に書いたものほど強い</b>ので、Light が勝ちました。この積み重ね全体が LIVRPS の L にあたります。まずレイヤースタックの中で上下が決まり、そのあとで references などのアークで来た意見と LIVRPS で比べます。</p>",
  "<p class=\"small\"><b>試験：</b>「サブレイヤーの順番による強さ」と「アークの種類による強さ（LIVRPS）」を区別できるかがよく狙われる。</p>",
 ]),
# ---------------------------------------------------------------- 3-2 強さの順序
dict(ch="3-2", asked="2026-12-17",
 q="composition arc の「arc」ってなに？",
 a="グラフ理論の「矢印つきの辺」。あるプリムから別のレイヤーやプリムへ「ここの中身も取り込んで」と伸ばす矢印のこと。",
 body=[
  "<p><code>references = @chair.usd@&lt;/Chair&gt;</code> と書くと、今のプリムから chair.usd の /Chair へ1本の矢印が張られます。USD はこの矢印をたどって1つのシーンを組み立てます。組み立て結果を Prim Index（グラフ）と呼び、その辺なので arc です。Local は厳密には矢印ではなく「その場の意見」です。Unity なら、Prefab の参照や Nested Prefab の「つながり」1本1本にあたります。</p>",
 ]),
dict(ch="3-2", asked="2026-12-20",
 q="LIVERPS で、それぞれどんなデータにどんな編集をして、どう衝突しているのかイメージが湧かない",
 a="どのアークも「別の場所に書いた意見を、このプリムに持ってくる道」。同じ属性に複数の道から値が届いたら、LIVERPS の前にある道が勝つ。",
 body=[
  "<p>1脚の椅子 <code>/World/Chair</code> の <code>displayColor</code> を、6つの道から同時に指定した例です。</p>",
  "<table><tr><th>アーク</th><th>どこから何を持ってくるか</th><th>色</th></tr><tr><td>L ローカル</td><td>ショットのファイルに直接書いた値（サブレイヤー含む）</td><td>赤</td></tr><tr><td>I inherits</td><td>同じステージの <code>class \"_class_Chair\"</code>。全部の椅子を一括で変える用</td><td>オレンジ</td></tr><tr><td>V バリアント</td><td>選ばれた <code>paint = \"green\"</code> の中の値</td><td>緑</td></tr><tr><td>R リファレンス</td><td>別ファイル chair.usda（アセット本体）</td><td>グレー</td></tr><tr><td>P ペイロード</td><td>別ファイル chair_geo.usda（後から読める重いデータ）</td><td>白</td></tr><tr><td>S specializes</td><td><code>class \"_base_Wood\"</code>。何もなければこの色、というデフォルト</td><td>茶</td></tr></table>",
  ("out", "attr.GetPropertyStack() の結果（実行確認済み）", '''shot.usda       /World/Chair               (1,0,0)    赤  L
shot.usda       /_class_Chair              (1,0.5,0)  橙  I
shot.usda       /World/Chair{paint=green}  (0,1,0)    緑  V
chair.usda      /Chair                     (0.5,…)    灰  R
chair_geo.usda  /Chair                     (1,1,1)    白  P
shot.usda       /_base_Wood                (0.4,0.2,0) 茶 S
→ 最終的な色 = 赤'''),
  "<p>赤の行を消せば橙が勝ち、橙も消せば緑が勝ちます。負けた値は消えずに下に隠れているだけです。</p>",
  "<ul><li><b>L が最強</b>：今このファイルで作業している人の意見が一番偉い</li><li><b>I</b>：「全部の椅子をまとめて変えたい」はアセットより強くないと意味がない</li><li><b>V</b>：アセットの中の選択肢。外からの指示（L, I）が優先</li><li><b>R / P</b>：アセット本体。使う側に上書きされる前提</li><li><b>S が最弱</b>：ほかに何もなければこれ、というデフォルト</li></ul>",
  "<p><b>E リロケート</b>だけは値を持ってくる道ではなく、参照してきた子プリムの場所を移す・名前を変えるアークです（5-10）。Unity なら R がプレハブ本体、L がシーン上の Override、V がプレハブバリアントの選択にあたります。</p>",
 ]),
# ---------------------------------------------------------------- 3-3 指定子
dict(ch="3-3", asked="2026-12-22",
 q="そもそも「強い」「弱い」とは？",
 a="意見がぶつかったときに優先される側が「強い」、負ける側が「弱い」。値の大きさとは関係ない優先順位のこと。",
 body=[
  "<p>Photoshop のレイヤーと同じで、上にあるほど強く、上の色が見えます。下の色は消えたのではなく隠れているだけで、上を外せばまた見えます。</p>",
  ("none", "強さを決めるもの①：レイヤースタックの中の順番", '''session レイヤー        ← 一番強い
ルートレイヤー（今開いたファイル）
  subLayers = [
    @shot_fx.usda@,      ← リストの前ほど強い
    @shot_anim.usda@,
    @shot_base.usda@     ← 弱い
  ]'''),
  "<p>②どのアークで来たか（LIVERPS、3-2）。リファレンス先に書いた値は、ローカルのどのレイヤーの値よりも弱くなります。この仕組みで、アセット担当が作った椅子（弱い側）をショット担当がファイルを書き換えずに上書き（強い側）できます。これが非破壊編集です。</p>",
 ]),
dict(ch="3-3", asked="2026-12-22",
 q="指定子の、強いレイヤーと弱いレイヤーの話がよく分からない",
 a="指定子は値と少し違うルールで決まる。over は「意見なし」扱いで、def か class を書いたレイヤーのうち一番強いものが勝つ。",
 body=[
  ("none", "弱い層と強い層に書いた結果（実行確認済み）", '''弱い層   強い層   → 結果    走査される？
def     over    → def     ○
over    def     → def     ○
class   over    → class   ×（抽象）
def     class   → class   ×（抽象）
class   def     → def     ○
over    over    → over    ×（未定義）'''),
  "<ul><li>上の2行：over はどちらの層にあっても def に負ける</li><li>4〜5行目：def と class どうしなら、普通に強い層が勝つ</li><li>最後：どこにも def / class がなければ over のまま。<code>IsDefined() = False</code> なので走査やレンダリングでは無視される</li></ul>",
  "<p><b>値は別</b>で、属性ごとに普通の強弱で決まります。弱い層 <code>over \"Box\" { size = 10, note = \"weak\" }</code>、強い層 <code>def Cube \"Box\" { size = 2 }</code> なら、結果は def Cube で size = 2（強い側）、note = \"weak\"（弱い側にしかない）です。逆に強い層が over で size = 10 なら size は 10。勝つ理由は「def だから」ではなく「強い層だから」です。</p>",
  "<p class=\"small\"><b>ひっかけ：</b>「強い層の over が def を打ち消して未定義になる」は誤り。「over だけのプリムはステージに存在しない」も誤りで、<code>GetPrimAtPath</code> では取れる（定義されていないので走査されないだけ）。</p>",
 ]),
dict(ch="3-3", asked="2026-12-22",
 q="弱い層が def、強い層が class だと class になるのはどういうこと？どんなときに使う？",
 a="def と class がぶつかったら強い層が勝つだけ。その結果、実体だった Box が設計図（抽象プリム）になり、画面から消える。",
 body=[
  "<p>わざとこう書くことはほとんどなく（補足）、試験ではトラブルの原因を見抜く問題として出やすいです。</p>",
  "<ul><li>「ある椅子だけ表示されない」→ どこかの強い層に同じパスの <code>class</code> が書かれていた</li><li>逆に <code>class \"_class_Chair\"</code> のつもりが、強い層で <code>def</code> と書かれて設計図が描画されてしまう</li></ul>",
  ("usda", "プリムを消したいときの正しいやり方", '''over "Box" (
    active = false     # 非アクティブ＝子も含めて走査から外れる
)
{
}'''),
  "<p class=\"small\"><b>プリムが表示されない原因の候補：</b>class に解決されている、<code>active = false</code>、over だけで def がない、<code>visibility = \"invisible\"</code>。</p>",
 ]),
# ---------------------------------------------------------------- 3-5 デフォルトプリム
dict(ch="3-5", asked="2026-12-22",
 q="stage.SetDefaultPrim(prim) と assert はどう使い分ける？",
 a="使い分けるものではなくセット。SetDefaultPrim が設定する USD の API、assert は設定できたかを確かめる Python の命令。",
 body=[
  ("py", "Python", '''stage.SetDefaultPrim(hello_prim)             # ① 設定する
assert stage.GetDefaultPrim() == hello_prim  # ② 確かめる'''),
  "<p><b>① SetDefaultPrim</b>：ルートレイヤーに <code>defaultPrim</code> メタデータを書きます。ほかのファイルがパスを省略してこのファイルをリファレンスすると、このプリムが読み込まれます。</p>",
  ("usda", "書かれる内容", '''#usda 1.0
(
    defaultPrim = "hello"   # ← これが書かれる
)'''),
  "<p><b>② assert 条件</b>：Python 自体の命令で、USD とは関係ありません。条件が True でなければ <code>AssertionError</code> で止まります。何も書き込まないので、省いても結果は同じです。Unity の C# の <code>Debug.Assert(...)</code> と同じ役です。</p>",
  "<p class=\"small\"><b>試験：</b>assert は出ない。出るのは <code>SetDefaultPrim</code> / <code>GetDefaultPrim</code> と、「defaultPrim のないファイルをパス省略でリファレンスすると、警告が出て何も読み込まれない」点。</p>",
 ]),
# ---------------------------------------------------------------- 4-1 プリムバー
dict(ch="4-1", asked="2026-12-16",
 q="primvar とは？UsdPrimvarReader を使ったスクリプトは何をしている？",
 a="primvar はジオメトリの面や頂点に値を貼り付けるための、補間を持つ特別な属性。スクリプトは「マテリアルは1つでも、色はジオメトリ側の primvar で変えられる」例。",
 body=[
  "<p>名前は <code>primvars:</code> で始まり（<code>primvars:displayColor</code>、UV の <code>primvars:st</code>）、interpolation が constant（全体で1つ）・uniform（面ごと）・vertex / varying（頂点ごと）・faceVarying（面の角ごと）のどれかです。親の constant な primvar は子に継承されます。</p>",
  "<ol><li>Material と、その中に UsdPreviewSurface を作る</li><li><code>UsdPrimvarReader_float3</code> を作り、<code>varname</code> に <code>displayColor</code>（<code>primvars:</code> は付けない）、見つからないときの <code>fallback</code> に白を入れる</li><li>reader の <code>result</code> → PreviewSurface の <code>diffuseColor</code>、PreviewSurface の <code>surface</code> → Material の出力、とつなぐ</li><li>Box_0 に赤、Box_1 に緑の displayColor を付け、Box_2 には付けない。3つとも同じマテリアルをバインド</li><li><code>FindPrimvarWithInheritance</code> で、レンダラーが使う色を手で再現して表示</li></ol>",
  ("out", "出力", '''Box_0 -> (0.8, 0.1, 0.1)   赤
Box_1 -> (0.1, 0.6, 0.2)   緑
Box_2 -> (1, 1, 1)         fallback の白'''),
  "<p class=\"small\"><b>ひっかけ：</b>varname に <code>primvars:</code> を付けない／primvar が無ければ fallback／constant primvar は子に継承。</p>",
 ]),
dict(ch="4-1", asked="2026-12-16",
 q="Unity や UE でマテリアルインスタンスを作ってオブジェクトごとに diffuse を変えるのと同じイメージ？",
 a="やりたいことは同じ。ただ仕組みが近いのは、Unity の MaterialPropertyBlock や UE の Custom Primitive Data。",
 body=[
  "<p>primvar も「値はジオメトリ側が持ち、マテリアルはそれを読むだけ」です。マテリアルは1つのままなので、バッチやインスタンシングも崩れません。さらに頂点や面ごとにも値を持てます。</p>",
  "<p>UE のマテリアルインスタンスのように「派生マテリアルで一部の入力だけ変える」方法は、USD ではベースの Material を <b>specializes</b>（または inherits）して <code>inputs:diffuseColor</code> を上書きするか、Material の <code>inputs:</code> を外に出して参照先で上書きします。目安は、見た目のバリエーションをアセットとして管理するなら派生 Material、個体ごとの細かい違いなら primvar です（Unity / UE との対応は一般論）。</p>",
 ]),
# ---------------------------------------------------------------- 4-2 値の解決
dict(ch="4-2", asked="2026-12-24",
 q="値の解決の章が何を言っているのか分からない。「値」とは何？（Blender や Unity で例えると？）",
 a="「値」は、ある時刻にアトリビュートを読んだときに返ってくる最終的な数値や色のこと。値の解決は、あちこちに書かれた候補から、その1つを決める作業。",
 body=[
  "<p>Unity なら、Inspector に表示される Transform の Position や Material の色の数字が「値」です。Blender なら、プロパティパネルに出ている Location や Radius の数字です。USD では <code>size</code> や <code>displayColor</code> などのアトリビュートが持つ数字が値で、<code>attr.Get()</code> で読みます。</p>",
  "<p>ややこしいのは、USD ではその数字が<b>1か所に1つだけ書かれているとは限らない</b>ことです。同じ <code>size</code> に、次のような候補が同時に存在できます。</p>",
  "<table><tr><th>候補</th><th>Blender / Unity でいうと（補足のたとえ）</th></tr><tr><td>時間サンプル（Time Samples）</td><td>キーフレーム（Blender のキー、Unity の Animation Clip のキー）</td></tr><tr><td>スプライン（Spline）</td><td>F-Curve や AnimationCurve の曲線そのもの</td></tr><tr><td>default 値</td><td>アニメーションのない、ふつうに入力した数字</td></tr><tr><td>バリュークリップ（Value Clips）</td><td>外部のキャッシュファイルから読むアニメ（Alembic キャッシュのようなもの）</td></tr><tr><td>スキーマのフォールバック値</td><td>何も設定していないときの初期値（Cube を追加した直後のサイズ）</td></tr></table>",
  "<p>さらに、これらは複数のレイヤーやリファレンス先にも書かれています。Blender で「キーフレームがあれば手入力した数字は無視され、キーの間は補間された数字が表示される」のと同じ判断を、USD は読むたびに行います。これが値の解決です。</p>",
  "<ol><li><b>合成</b>（3-2 の LIVERPS など）が、どのレイヤー・どのアークの意見が強いかの順番を作る</li><li><b>値の解決</b>が、その順番と「時間サンプル → スプライン → default → クリップ → フォールバック」の決まりで、聞かれた時刻の数字を1つ決める</li></ol>",
  ("py", "Python（実行確認済み）", '''cube = UsdGeom.Cube.Define(stage, "/Box")
attr = cube.GetSizeAttr()
attr.Get()        # 2.0 ← 何も書いていないのでスキーマのフォールバック値
attr.Set(3.0)     # default 値（手入力した数字）を書く
attr.Set(1.0, 1)  # フレーム1のキー
attr.Set(5.0, 24) # フレーム24のキー

attr.Get()        # 3.0  ← 時刻を指定しないと default を読む（キーは読まない）
attr.Get(1)       # 1.0  ← キーがあるのでキーの値
attr.Get(12)      # 2.913… ← キーの間は補間
attr.Get(-5)      # 1.0  ← 最初のキーより前は最初の値のまま'''),
  "<p>Unity にたとえると、合成は「どのプレハブのどの Override が効いているか」を決める作業、値の解決は「その上で、今のフレームで Inspector に出る数字はいくつか」を決める作業です。合成の結果はステージを開くときに作られて保存されますが、値の解決は読むたびに計算されます。</p>",
  "<p class=\"small\"><b>ひっかけ：</b>キーを打ったのに <code>attr.Get()</code> がキーの値を返さないのは、時刻なしの Get() が default を読むから。アニメーションの値は <code>Get(time)</code> か <code>Usd.TimeCode.EarliestTime()</code> で読む。</p>",
 ]),
dict(ch="4-2", asked="2026-12-24",
 q="値の解決で、キャッシュされるか否かはなぜ重要なの？",
 a="同じ値を何度も読むときの速さに効くから。合成の結果はキャッシュされるが、値の解決はされず、Get() のたびに候補を探し直す。",
 body=[
  "<p>原典によると、ステージを開くと USD は合成の結果をプリム単位のインデックスとして作っておきます。一方、プロパティの最終値は前もって計算しません。値は時刻ごとに変わり、全部を覚えるとメモリが膨らむので、そのほうがシステム全体が速く、メモリも少なく済むからです。</p>",
  "<p>そのかわり、<code>attr.Get(t)</code> を呼ぶたびに「どのレイヤーのどの候補（時間サンプル、default など）が効くか」を探す手間がかかります。1回なら気になりませんが、全フレーム × 大量のプリムで読むと効いてきます。Unity で <code>Update()</code> の中で毎フレーム <code>GetComponent()</code> せず、<code>Start()</code> で取っておくのと同じ発想です（たとえは補足）。</p>",
  "<p>同じ属性を何度も読むときは、原典のヒントどおり <code>Usd.AttributeQuery</code> で自分でキャッシュします。覚えておくのは値そのものではなく<b>値の出どころ</b>です。</p>",
  ("py", "Python（実行確認済み）", '''attr.Set(3.0)                        # ルートレイヤーに default
q = Usd.AttributeQuery(attr)         # 出どころ（ルートレイヤー）を覚える
q.Get()                              # 3.0

with Usd.EditContext(stage, stage.GetSessionLayer()):
    attr.Set(7.0)                    # もっと強いレイヤーに書く（出どころが変わる）
attr.Get()                           # 7.0
q.Get()                              # 3.0 ← 古い出どころのまま
q = Usd.AttributeQuery(attr)         # 作り直すと 7.0'''),
  "<p>同じ出どころの中で値だけが変わったなら、query もその新しい値を返します（実行確認済み）。強い層に新しい意見ができたなど、出どころが変わったときは作り直します。</p>",
  "<p class=\"small\"><b>試験：</b>「合成はキャッシュされ、値の解決はされない」「同じ属性を何度も読むなら UsdAttributeQuery」。</p>",
 ]),
# ---------------------------------------------------------------- 4-6 assetInfo
dict(ch="4-6", asked="2026-12-14",
 q="assetInfo にはどんなメタデータを入れられる？",
 a="どんなキーでも入れられるが、USD が意味を決めている決まったキーは4つ。",
 body=[
  "<table><tr><th>キー</th><th>型</th><th>意味</th></tr><tr><td><code>identifier</code></td><td>asset</td><td>アセットの出どころのパス</td></tr><tr><td><code>name</code></td><td>string</td><td>アセット管理での名前</td></tr><tr><td><code>version</code></td><td>string</td><td>公開されたリビジョン（v003 など）</td></tr><tr><td><code>payloadAssetDependencies</code></td><td>asset[]</td><td>ペイロードが依存するアセットの一覧</td></tr></table>",
  ("py", "Python", '''model = Usd.ModelAPI(prim)
model.SetAssetIdentifier(Sdf.AssetPath("chair.usd"))
model.SetAssetName("chair_a")
model.SetAssetVersion("v003")
prim.SetAssetInfoByKey("department", "set_dress")   # 独自キー'''),
  "<p>assetInfo は<b>記述的</b>で機能はありません。<code>identifier</code> を書いても USD がそのファイルを読むわけではありません。<code>payloadAssetDependencies</code> を外側のプリムに持たせると、ペイロードを読まずに依存関係が分かります。プリムだけでなくプロパティにも付けられます。</p>",
 ]),
dict(ch="4-8", asked="2026-12-27",
 q="リスト編集の導入がよく分からない。リストとは何で、編集とは何？なぜリストの編集だけ切り出されているの？",
 a="リストは references やリレーションシップのターゲットのように値が何個も並ぶ欄。編集は、完成したリストの代わりに「足す・消す」という操作を書くこと。ほかの値と決まりが違うので独立した章になっている。",
 body=[
  "<p>ふつうの値は一番強いレイヤーの値がまるごと勝ちます。リストに同じ決まりを使うと、ショットで1項目足しただけで、アセットが入れていた項目がすべて消えてしまいます。そこでリストの欄だけは、各レイヤーが prepend・append・delete などの操作を書き、USD が弱い順に適用して最終リストを作ります。</p>",
  ("none", "例（実行確認済み）", '''弱い層:  rel members = [</A>, </B>]
強い層:  prepend rel members = </C>   → 結果 [/C, /A, /B]
強い層:  rel members = [</C>]         → 結果 [/C]（キーワードなし＝リセット）'''),
  "<p>Unity にたとえると、プレハブのリスト型フィールドを、インスタンス側で「要素を1つ足す」だけ上書きできるようなものです。リスト全体を上書きすると、プレハブ側の後からの変更が届かなくなるのと同じ問題を避けています（たとえは補足）。</p>",
 ]),
dict(ch="4-8", asked="2026-12-27",
 q="例のコードの Python の文法が分からない。何をしているのか噛み砕いて教えて（build_stack / members / composed / weak_abc）",
 a="強い・弱いの2枚のサブレイヤーを持つ実験用ステージを作り、弱い層に /A, /B, /C を足して、合成後のリストを確かめるための小さな道具（関数）を4つ用意している。",
 body=[
  "<p><b>4つの関数の役割</b></p><table><tr><th>関数</th><th>していること</th></tr><tr><td><code>build_stack()</code></td><td>メモリ上にレイヤーを3枚作り、root のサブレイヤーに strong（強）と weak（弱）を並べたステージを返す</td></tr><tr><td><code>members(stage)</code></td><td><code>/World/Set</code> プリムの <code>members</code> リレーションシップを取り出す（なければ作る）</td></tr><tr><td><code>composed(stage)</code></td><td>合成後のターゲットを、文字列のリストにして返す</td></tr><tr><td><code>weak_abc(stage, weak)</code></td><td>書き込み先を弱い層に切り替えて、/A, /B, /C をターゲットに足す</td></tr></table>",
  ("py", "1行ずつ（コメントが説明）", '''def build_stack():                     # def 名前(): で関数（処理のまとまり）を定義
    """..."""                          # 三重引用符はこの関数の説明文（実行には影響しない）
    weak = Sdf.Layer.CreateAnonymous("weak.usda")   # ファイルに保存しない一時レイヤー
    strong = Sdf.Layer.CreateAnonymous("strong.usda")
    root = Sdf.Layer.CreateAnonymous("root.usda")
    root.subLayerPaths[:] = [strong.identifier, weak.identifier]
    # ↑ [:] は「リストの中身を全部入れ替える」。リストそのものを差し替えず、
    #   root が持っているサブレイヤー一覧の中身を書き換える（先頭が強い）
    return Usd.Stage.Open(root), weak, strong
    # ↑ カンマ区切りで3つまとめて返す（タプル）。受け取る側は
    #   stage, weak, strong = build_stack() と3つの変数に分けて受け取れる

def members(stage):
    return stage.DefinePrim("/World/Set").CreateRelationship("members")
    # ↑ メソッドを . でつないで続けて呼ぶ。「プリムを用意して → その rel を用意する」

def composed(stage):
    return [str(p) for p in members(stage).GetTargets()]
    # ↑ リスト内包表記。「GetTargets() の各要素 p を str(p) に変えて、新しいリストにする」
    #   for 文で書くと:  out = []
    #                    for p in members(stage).GetTargets(): out.append(str(p))

def weak_abc(stage, weak, items=("/A", "/B", "/C")):
    # ↑ items=... は既定値つき引数。呼ぶときに省けば ("/A", "/B", "/C") が使われる
    with Usd.EditContext(stage, weak):
        # ↑ with のブロックの中だけ、書き込み先（編集ターゲット）を weak にする。
        #   ブロックを抜けると自動で元（root）に戻る
        for path in items:              # items の要素を1つずつ path に入れてくり返す
            members(stage).AddTarget(path)   # ターゲットを1つ足す（prepend として書かれる）'''),
  "<p><b><code>stage, weak, strong = build_stack()</code> は何の文法？</b>　代入です。ただし左に変数が3つ並ぶ<b>アンパック代入</b>（unpacking assignment）という形です。</p><ol><li><code>build_stack()</code> の <code>return a, b, c</code> は、3つの値を1つの<b>タプル</b>（変更できないリストのようなもの）にまとめて返します。</li><li>左辺に変数をカンマで並べると、タプルの中身が<b>前から順に</b>1つずつ入ります。1番目のステージが <code>stage</code>、2番目が <code>weak</code>、3番目が <code>strong</code> です。</li></ol>",
  ("py", "アンパック代入の動き（実行確認済み）", '''t = ("a", 2, "c")        # 3つの値をまとめたタプル
x, y, z = t              # x="a", y=2, z="c"（前から順に入る）

result = build_stack()   # 1つの変数で受けると、タプルのまま入る
stage = result[0]        # 上の1行は、この3行と同じ意味
weak = result[1]
strong = result[2]

a, b = (1, 2, 3)         # 数が合わないとエラー
# ValueError: too many values to unpack (expected 2)
stage, _, strong = build_stack()   # 使わない値は _ で受けるのが慣習'''),
  "<p class=\"small\"><b>注意：</b>どの変数に何が入るかは、<b>名前ではなく順番</b>で決まります。<code>stage, strong, weak = build_stack()</code> と左を入れ替えて書いても、エラーにはならず、<code>strong</code> という名前の変数に弱い層が入ってしまいます（実行確認済み）。受け取る順は <code>return</code> の並び（stage, weak, strong）に合わせます。</p>",
  "<p>C# の <code>var (stage, weak, strong) = BuildStack();</code>（タプルの分解）と同じ考え方です（たとえは補足）。</p>",
  ("none", "実行結果（usd-core で実行確認済み）", '''stage, weak, strong = build_stack()
weak_abc(stage, weak)
composed(stage)   →  ['/A', '/B', '/C']

weak レイヤーの中身:
    prepend rel members = [</A>, </B>, </C>]'''),
  "<p>Unity の C# にたとえると、<code>with Usd.EditContext(...)</code> は <code>using (...) { }</code> のように「ブロックの間だけ設定を変えて、終わったら戻す」書き方です（たとえは補足）。</p>",
  "<p class=\"small\"><b>細かい注意（実行確認済み）：</b><code>members()</code> は <code>DefinePrim</code> と <code>CreateRelationship</code> を呼ぶので、with の外で呼ぶと、そのときの書き込み先（root）に <code>over \"Set\"</code> と空の rel の宣言が書かれます。値は入らないので結果は変わりませんが、「読むだけの関数でも書き込みが起きることがある」と覚えておくとデバッグで役立ちます。</p>",
 ]),
dict(ch="4-8", asked="2026-12-28",
 q="delete で「オフセットが異なると無言で失敗」とはどういう意味？サブレイヤーのオフセットのこと？",
 a="サブレイヤーではなく、リファレンスに書いたレイヤーオフセットのこと。delete は「同じ値の項目」を探して消すので、オフセットまで一致しないと別物とみなされ、何も消えない。しかもエラーも警告も出ないので、気づきにくい。",
 body=[
  "<p><b>delete の動き：</b>delete は「この項目を消して」という操作です。USD は弱い層のリストから<b>まったく同じ値</b>の項目を探して取り除きます。リファレンスの「値」は、アセットパス・プリムパス・レイヤーオフセット（時間をずらす量）の3つの組です。1つでも違えば別の項目とみなされます。</p>",
  "<p><b>「無言で失敗」とは：</b>一致する項目がないと、delete は何もしません。合成エラーにも警告にもならないので、「delete を書いたのにリファレンスが残っている」という形でしか気づけません。</p>",
  ("usda", "例：消えないケース", '''# 弱い層（アセット側）
def "Char" (
    prepend references = @walk.usda@</Walk> (offset = 10)   # 10フレームずらして参照
) {}

# 強い層（ショット側）
over "Char" (
    delete references = @walk.usda@</Walk>   # オフセットを書いていない → 別の値
) {}'''),
  ("none", "結果（usd-core 26.11 で実行確認済み）", '''弱い層 offset=10 / delete オフセットなし   → 残る（合成エラー 0 件）
弱い層 offset=10 / delete offset=10       → 消える
両方オフセットなし                         → 消える
サブレイヤー側に offset=10、リファレンスは両方なし → 消える（照合に無関係）'''),
  "<p><b>対策：</b>消したいリファレンスを、弱い層に書かれたとおり（オフセットも含めて）に delete に書きます。迷ったら <code>prim.GetPrimStack()</code> や <code>usdcat</code> で弱い層の記述を確認し、写して使うのが確実です（対策は補足）。</p>",
  "<p><b>なぜオフセットまで見るの？Xform が少し違うのは？</b>　delete が比べるのは「リファレンスという1行に書いた中身」だけだからです。<code>@walk.usda@&lt;/Walk&gt; (offset = 10)</code> の <code>(offset = 10)</code> はその1行の一部なので比べられます。一方、Xform（<code>xformOp:translate</code> など）はリファレンスではなく<b>プリムの属性</b>で、リファレンスのリストとは別の場所に書かれています。だから Xform が違っても delete の一致には関係しません。</p>",
  "<p>オフセットが値の一部になっている理由は、同じファイルを<b>時間をずらして2回参照する</b>ことができるからです。たとえば歩きのアニメーションを <code>offset = 0</code> と <code>offset = 48</code> で2本並べたとき、オフセットを見ずに照合すると「片方だけ消す」ができなくなります（理由は補足）。</p>",
  ("none", "何が一致判定に入るか（usd-core 26.11 で実行確認済み・補足）", '''入る:   アセットパス / プリムパス / offset・scale（レイヤーオフセット） / customData
入らない: プリムの Xform などの属性、サブレイヤーに付けたオフセット

弱い層に translate = (1,0,0) を書いた Char のリファレンス → delete で消える
弱い層のリファレンスが (scale = 2)       → オフセットなしの delete では残る
弱い層のリファレンスが (customData = {...}) → customData なしの delete では残る'''),
  "<p class=\"small\">原典が挙げるのはアセットパス・プリムパス・レイヤーオフセットの3つです。customData も比べられることは原典にはなく、実行して確かめた補足です。</p>",
 ]),
dict(ch="4-11", asked="2026-12-30",
 q="走査の章で「深さ優先」という単語が出てきた。どういう意味？ Pre and Post visit の走査の順の意味は？",
 a="深さ優先は、子に入ったらその子孫をいちばん下まで見終えてから隣の兄弟へ進む順番。Pre and Post visit は、各プリムを「入るとき（pre）」と「子孫を見終えて出るとき（post）」の2回知らせる走査で、親→子へ渡す処理は pre、子の結果を親にまとめる処理は post で行う。",
 body=[
  "<p><b>深さ優先：</b>フォルダーを1つ開いたら、その中のフォルダーも全部開いて見終えてから、隣のフォルダーへ移る順番です。反対の幅優先は、同じ階層を先に全部見てから1段下へ進みます。</p>",
  ("none", "この章の例のステージ（実行確認済み）", '''深さ優先: World → Box → Geometry → Cube → Materials → BoxMat → Environment → SkyLight
幅優先（補足）: World → Box → Environment → Geometry → Materials → SkyLight → Cube → BoxMat'''),
  "<p><b>Pre と Post：</b>深さ優先で歩くと、どのプリムにも「入る瞬間」と「子孫を見終えて出る瞬間」があります。<code>PreAndPostVisit</code> は両方で同じプリムを返し、<code>it.IsPostVisit()</code> で区別します。</p>",
  ("py", "Python で（実行確認済み）", '''it = iter(Usd.PrimRange.PreAndPostVisit(stage.GetPrimAtPath("/World/Box")))
for prim in it:
    print("post" if it.IsPostVisit() else "pre ", prim.GetName())
# pre Box / pre Geometry / pre Cube / post Cube / post Geometry /
# pre Materials / pre BoxMat / post BoxMat / post Materials / post Box'''),
  "<p><b>使い分け（補足）：</b>pre は親から子へ渡すもの（親の変換、非表示なら枝ごと飛ばす、インデントを深くする）。post は子がそろってから親で行うもの（子孫のバウンディングボックスや頂点数を合計する、インデントを戻す）。Unity なら、Transform を再帰でたどる関数で、子のループの<b>前</b>に書く処理が pre、<b>後</b>に書く処理が post にあたります（たとえは補足）。</p>",
 ]),
dict(ch="1-2", asked="2026-12-30",
 q="擬似ルート（疑似ルート）ってなんだっけ？",
 a="パス / が指す、ステージのいちばん上にある見えない親。usda ファイルには書かれないが、/World のようなルートプリムはすべてこの子になる。",
 body=[
  "<p>ファイルシステムの <code>/</code>（ルートディレクトリ）と同じです。<code>/World</code> や <code>/Other</code> のように、usda の一番外側に書いたプリム（ルートプリム）は、すべて疑似ルートの子として扱われます。疑似ルート自体は usda には出てきません。</p>",
  ("py", "Python で確かめる（実行確認済み）", '''root = stage.GetPseudoRoot()     # 疑似ルートを取り出す
root.GetPath()                   # Sdf.Path('/')
root.IsPseudoRoot()              # True
[c.GetName() for c in root.GetChildren()]    # ['World', 'Other']（ルートプリム）
stage.GetPrimAtPath("/World").GetParent().IsPseudoRoot()   # True
[p.GetName() for p in stage.Traverse()]      # ['World', 'Other']（疑似ルート自身は出ない）'''),
  "<p><b>なぜあるのか（補足）：</b>ルートプリムは何個でも並べられます。全部の上に共通の親が1つあると、「ステージ全体」を1つのプリムとして扱えます。<code>Stage.Traverse()</code> がここから始まるのも、疑似ルートの子孫がステージのすべてのプリムだからです（4-11）。Unity にたとえると、シーンの最上位の GameObject 一覧をまとめている「シーンそのもの」にあたります（たとえは補足）。</p>",
 ]),
dict(ch="4-11", asked="2026-12-30",
 q="イテレーターって何？トラバースをやってくれる関数的な？",
 a="近いが少し違う。イテレーターは関数ではなく、「次の1個をちょうだい」と頼むたびに次の要素を返し、今どこまで進んだかを覚えている『しおり』のようなオブジェクト。走査の順番を決めるのは PrimRange で、イテレーターはその上を1歩ずつ進む役。",
 body=[
  "<p><b>合っているところ：</b>for 文で回すと、ステージのプリムを順に1つずつ受け取れます。自分で親子をたどるコードを書かなくてよいので、「トラバースをやってくれるもの」という感覚は合っています。</p>",
  "<p><b>違うところ：</b>関数は呼ぶと一度に結果を返して終わります。イテレーターは<b>状態を持つオブジェクト</b>で、<code>next()</code> を呼ぶたびに次の1個を返し、「今どこにいるか」を覚えています。だから途中で「この枝の子は飛ばして」（<code>PruneChildren()</code>）や「今のは出るとき？」（<code>IsPostVisit()</code>）と、<b>今の位置について</b>尋ねたり指示したりできます。</p>",
  ("none", "役割分担", '''Usd.PrimRange（= stage.Traverse() の戻り値）  … 歩く範囲と順番（地図）
iter(PrimRange) で作るイテレーター            … 今どこまで進んだかを覚えるしおり
next(it) / for 文                           … しおりを1歩進めて、次のプリムを受け取る'''),
  ("py", "Python で（実行確認済み）", '''r = stage.Traverse()        # PrimRange（範囲）。まだ1つも歩いていない
it = iter(r)                # イテレーター（しおり）を作る
next(it).GetName()          # 'World'  ← 1歩進めて受け取る
next(it).GetName()          # 'Box'    ← 前の続きから

# for 文は、裏で iter() と next() をくり返しているだけ
for prim in stage.Traverse():
    print(prim.GetName())'''),
  "<p><b>なぜ <code>it = iter(...)</code> と変数に入れるの？</b>　<code>for prim in stage.Traverse():</code> と書くと、for 文が裏で作ったイテレーターは見えず、名前がないので話しかけられません。<code>PruneChildren()</code> や <code>IsPostVisit()</code> は<b>イテレーターのメソッド</b>（プリムのメソッドではない）なので、先に <code>it = iter(...)</code> で名前を付け、<code>for prim in it:</code> で回しながら <code>it.PruneChildren()</code> と呼びます。プリムに対して <code>prim.PruneChildren()</code> と書くと AttributeError になります（実行確認済み）。</p>",
  ("py", "PruneChildren の例（実行確認済み）", '''it = iter(stage.Traverse())
for prim in it:                  # for は it から次のプリムを受け取る
    if prim.GetName() == "Box":
        it.PruneChildren()       # しおりに「Box の中は飛ばして」と伝える
# 訪れた順: World, Box, Env, Sky  （Box の子孫は出てこない）'''),
  "<p>Unity の C# なら <code>IEnumerator</code> と <code>MoveNext()</code> / <code>Current</code> にあたります。<code>foreach</code> が裏でこれを使っているのと同じ関係です（たとえは補足）。</p>",
 ]),
dict(ch="4-11", asked="2026-12-30",
 q="Pre and Post visit で2回訪れる意味は？",
 a="入るとき（pre）と出るとき（post）がそろうと、その枝の『始まり』と『終わり』が分かる。子孫を全部見終えてから親で集計する処理や、入るときに準備して出るときに片付ける処理には、この2回が必要。",
 body=[
  "<p><b>1回だけだと困ること：</b>ふつうの走査は「入るとき」だけ知らせます。「Box の下にプリムが何個あるか」を数えたくても、Box に入った時点では子孫をまだ見ていません。そして「Box の中はここで終わり」という合図がないので、集計した結果をいつ Box に書けばよいか分かりません。</p>",
  "<p><b>2回あると：</b>pre で「Box の数え始め」、post で「Box の数え終わり」です。カッコの ( と ) のように、枝の始まりと終わりが対になります。</p>",
  ("none", "Box から見た流れ（実行確認済み）", '''pre  Box        ← カウンター 0 を用意
  pre  Geometry / pre Cube / post Cube / post Geometry
  pre  Materials / pre BoxMat / post BoxMat / post Materials
post Box        ← ここで Box の子孫は 4 個と確定し、親に報告できる'''),
  "<p>コード全体は本文の「なぜ同じプリムを2回訪れる必要があるのか」にあります。Unity で Transform を再帰でたどるなら、子のループの<b>前</b>に書く処理が pre、<b>後</b>に書く処理が post です。後ろ側に書く「子の結果をまとめる」処理が、1回だけの訪問ではできない部分です（たとえは補足）。</p>",
 ]),
dict(ch="4-12", asked="2026-12-30",
 q="レンダーデリゲートは、例えば Blender の Cycles にも渡せるの？",
 a="向きが逆。レンダーデリゲートは「Cycles に渡すもの」ではなく、Cycles を Hydra につなぐための差し込み口（プラグイン）そのもの。Cycles には Hydra 用のレンダーデリゲートがあり、Hydra に対応したアプリから Cycles で描ける（補足・Blender 公式の開発情報で確認）。",
 body=[
  "<p><b>まず役割を整理：</b>Hydra は「シーンを渡す側」と「絵を描く側」の間の共通の窓口です。シーンデリゲートがシーンを渡し、<b>レンダーデリゲートはレンダラー（描く側）が Hydra の窓口に差し込むプラグイン</b>です。「デリゲート」は「代理人」の意味で、レンダーデリゲートは Hydra に対してレンダラーの代理をします。だから「Cycles に渡す」のではなく、「<b>Cycles 用のレンダーデリゲートを作って差し込む</b>」と考えると合います。</p>",
  ("none", "向きのイメージ", '''[シーンを持つアプリ]                          [レンダラー]
 USD ステージ → シーンデリゲート → レンダーインデックス → レンダーデリゲート → Storm / Arnold / Cycles …
                 （アプリ側が用意）                       （レンダラー側が用意）'''),
  "<p><b>話1：Cycles が Hydra から「使われる側」になる</b>（補足）<br>2022年に Cycles のソースに Hydra 用のレンダーデリゲートが追加されました。Hydra のビューポートを持つアプリの中で Cycles を描画エンジンとして選べるようにするものです。ただし Hydra のプラグインは、読み込む側のアプリと<b>同じ USD のバージョン</b>でビルドする必要があるため、Blender 本体とは別にビルドする前提です（Blender の開発者向けコミット記録より）。Blender をインストールすれば自動で usdview から使える、というものではありません。</p>",
  "<p class=\"small\"><b>今の手順（補足・2026年12月に Cycles 公式の BUILDING.md で確認）：</b>Cycles のビルド手順には、Hydra 用レンダーデリゲートの作り方が2通り載っています。(1) USD リポジトリからビルドした USD 向け（usdview など）：<b>USD 25.11 以降</b>が必要。できたプラグインのフォルダーを <code>PXR_PLUGINPATH_NAME</code> で指定して usdview を起動すると試せます。(2) Houdini 向け：Houdini の USD ライブラリでビルドし、<b>Houdini 21 以降</b>が必要。どちらも自分でビルドして組み込む前提です。出典：<a href=\"https://github.com/blender/cycles/blob/main/BUILDING.md\">blender/cycles BUILDING.md</a></p>",
  "<p><b>話2：Blender が Hydra を「使う側」になる</b>（補足）<br>Blender 4.0 では「Hydra Storm」アドオンが入り、Blender のシーンを Hydra に渡して <b>Storm</b>（usdview の標準の描画）で表示できるようになりました。主な目的は、USD に書き出したシーンがほかのアプリでどう見えるかをプレビューすることです（Blender 4.0 リリースノートより）。この場合 Blender は「シーンデリゲートの側」で、描くのは Storm です。Cycles は Blender 内ではふだんどおり Hydra を通らずに動きます。</p>",
  "<p class=\"small\">対応状況はバージョンで変わるので、使うときは Blender と Cycles の最新の公式情報を確認してください。出典：<a href=\"https://lists.blender.org/pipermail/bf-blender-cvs/2022-March/171318.html\">Cycles: Add Hydra render delegate（2022年3月）</a>／<a href=\"https://wiki.blender.org/release_notes/4.0/add_ons/\">Blender 4.0 Add-ons リリースノート</a>。</p>",
 ]),
dict(ch="4-12", asked="2026-12-30",
 q="HdStorm・HdTiny・HdEmbree はどんな見た目になる？ HdStorm は Blender でいう Eevee みたいな感じ？",
 a="Storm は GPU で素早く描くリアルタイム表示で、Eevee と同じ『GPU で速く見る』側という点では近いが、機能はプレビュー向けに絞られている。Embree は CPU のレイキャストで灰色の面に柔らかい陰（AO）を付ける見本、Tiny は絵を出さずにコンソールへ文字を出すだけの見本。",
 body=[
  '<figure style="margin:8px 0"><svg viewBox="0 0 330 140" width="100%" role="img" aria-label="イメージ図：Storm は色と光沢のある球、Embree は灰色で影の柔らかい球、Tiny は文字だけのコンソール" style="max-width:480px;display:block">\n<defs>\n<radialGradient id="qSt" cx="35%" cy="32%" r="70%"><stop offset="0" stop-color="#fff"/><stop offset=".18" stop-color="#7fd0ff"/><stop offset=".7" stop-color="#1f6fb8"/><stop offset="1" stop-color="#0b2d52"/></radialGradient>\n<radialGradient id="qEm" cx="45%" cy="40%" r="65%"><stop offset="0" stop-color="#b8b8b8"/><stop offset=".75" stop-color="#7a7a7a"/><stop offset="1" stop-color="#3a3a3a"/></radialGradient>\n<filter id="qGr"><feTurbulence baseFrequency="1.6" numOctaves="1" seed="3"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 .35 0"/><feComposite in2="SourceGraphic" operator="in"/><feBlend in="SourceGraphic" mode="multiply"/></filter>\n</defs>\n<rect x="2" y="2" width="104" height="104" rx="8" fill="#20262e"/>\n<ellipse cx="54" cy="88" rx="30" ry="6" fill="#000" opacity=".45"/>\n<circle cx="54" cy="56" r="30" fill="url(#qSt)"/>\n<rect x="113" y="2" width="104" height="104" rx="8" fill="#5a5a5a"/>\n<ellipse cx="165" cy="88" rx="32" ry="8" fill="#2a2a2a" opacity=".7"/>\n<circle cx="165" cy="56" r="30" fill="url(#qEm)" filter="url(#qGr)"/>\n<rect x="224" y="2" width="104" height="104" rx="8" fill="#0d1117"/>\n<text x="232" y="24" font-size="8" fill="#7ee787" font-family="monospace">=&gt; Execute</text>\n<text x="232" y="36" font-size="8" fill="#7ee787" font-family="monospace">   RenderPass</text>\n<text x="232" y="52" font-size="8" fill="#c9d1d9" font-family="monospace">（絵は出ない）</text>\n<text x="54" y="124" font-size="11" text-anchor="middle" fill="currentColor">HdStorm</text>\n<text x="165" y="124" font-size="11" text-anchor="middle" fill="currentColor">HdEmbree</text>\n<text x="276" y="124" font-size="11" text-anchor="middle" fill="currentColor">HdTiny</text>\n</svg><figcaption class="small muted">イメージ図（実際のレンダリング結果ではありません）。Storm は材質と光源を反映した GPU のリアルタイム表示、Embree は既定では灰色（または displayColor）の面にカメラからの光と AO の柔らかい陰、Tiny は画像を作らずコンソールに文字を出すだけ。</figcaption></figure>',
  "<p><b>HdStorm</b><br>どう描くか：GPU のラスタライズ（OpenGL / Metal / Vulkan）。メッシュ・カーブ・点・ボリュームと、マテリアル（UsdPreviewSurface、ビルド次第で MaterialX）や各種ライトに対応<br>見た目：色・テクスチャ・ライトが反映された、すぐ動くビューポート表示。usdview の標準</p>",
  "<p><b>HdEmbree</b><br>どう描くか：Intel Embree を使った CPU のレイキャスト。対応する形はメッシュのみ<br>見た目：既定では、灰色50%（displayColor があればその色）の面に、カメラ位置からの光と AO（16サンプル）の陰。画素ごとに100サンプルまで重ねるので、最初はざらつき、だんだん滑らかになる。シーンのライトは既定でオフ</p>",
  "<p><b>HdTiny</b><br>どう描くか：描画しない。Hydra から届いたできごとを表示するだけ<br>見た目：画面には何も描かれず、コンソールに <code>=&gt; Execute RenderPass</code> のような文字が出る</p>",
  "<p><b>「Storm ≒ Eevee」はどこまで合っている？</b>　合っているのは「GPU で速く描き、触りながら見るためのもの」という点です。違うのは目的で、Eevee は最終画像まで作れる Blender のレンダラーですが、Storm は主に<b>プレビュー用</b>です。Blender 4.0 のリリースノートも、Storm はプレビュー向けに作られたもので Eevee ほどの機能はないと書いています。Blender でいえば「Eevee より、ビューポートのソリッド〜マテリアルプレビュー表示に近い役割」と考えると近いでしょう（このたとえは補足）。Embree は「Cycles を極端に簡単にしたもの」に近いですが、材質や光の計算はほぼせず、Hydra でレイトレーサーを作るときの<b>見本</b>です（補足）。</p>",
  "<p class=\"small\">補足：表の内容は原典にはなく、OpenUSD のソース（hdSt と hdEmbree の renderDelegate.cpp と config.h、hdTiny の README）で確認しました（2026年12月）。出典：<a href=\"https://github.com/PixarAnimationStudios/OpenUSD/blob/release/extras/imaging/examples/hdTiny/README.md\">hdTiny README</a>／<a href=\"https://github.com/PixarAnimationStudios/OpenUSD/tree/release/pxr/imaging/plugin/hdEmbree\">hdEmbree</a>／<a href=\"https://github.com/PixarAnimationStudios/OpenUSD/tree/release/pxr/imaging/hdSt\">hdSt（Storm）</a>／<a href=\"https://wiki.blender.org/release_notes/4.0/add_ons/\">Blender 4.0 Add-ons</a>。</p>",
 ]),
dict(ch="4-12", asked="2026-12-30",
 q="レイトレーシング系でいくと、Cycles はやはり業界でもスタンダード？",
 a="どれか1つが業界標準と言える確かな統計は見つからなかったので、断定はしない。Cycles は Blender に付属するオープンソースのレンダラーで、ほかにも RenderMan、Arnold、Houdini の Karma などのレイトレーシング系レンダラーが、用途や会社ごとに使い分けられている。これらにはどれも Hydra のレンダーデリゲートがある（補足・試験範囲外）。",
 body=[
  "<p class=\"small\">この話は試験範囲の外です。シェアや「標準」は年や分野で変わり、公式の統計もないため、ここでは<b>Hydra とのつながり</b>だけを公式情報で確かめて載せます（すべて補足、2026年12月に確認）。</p>",
  "<ul>"
  "<li><b>Cycles</b>（Blender）：オープンソース。Hydra 用レンダーデリゲートは自分でビルドして usdview や Houdini で使う（<a href=\"https://github.com/blender/cycles/blob/main/BUILDING.md\">BUILDING.md</a>）</li>"
  "<li><b>RenderMan</b>（Pixar）：Hydra 用プラグイン hdPrman がある。OpenUSD の既定のビルドには含まれない（<a href=\"https://openusd.org/dev/plugins_renderman.html\">openusd.org</a>）</li>"
  "<li><b>Arnold</b>（Autodesk）：arnold-usd に Hydra レンダーデリゲートが含まれる（<a href=\"https://github.com/Autodesk/arnold-usd\">arnold-usd</a>）</li>"
  "<li><b>Karma</b>（SideFX Houdini）：USD をシーン記述に使い、Hydra のレンダーデリゲートとして動く。CPU 版と、GPU も使う XPU 版がある（<a href=\"https://www.sidefx.com/docs/houdini/solaris/karma.html\">SideFX</a>）</li>"
  "</ul>",
  "<p>この章との関係でいえば、どのレンダラーもレンダーデリゲートとして同じ Hydra の窓口に差し込めるので、<b>同じ USD シーンをレンダラーを替えて描ける</b>のが Hydra のねらいです。どれが「標準」かより、パイプラインで使うレンダラーにレンダーデリゲートがあるかを確かめるのが実務的です。</p>",
 ]),
dict(ch="4-13", asked="2026-12-30",
 q="座標系で up axis を決めるだけだと、右手系と左手系が決まらないのでは？",
 a="そのとおり。upAxis は上の軸を決めるだけ。USD では利き手はメタデータで選ぶものではなく、仕様で『常に右手系』と決まっている。だから upAxis（Y か Z）と右手系の2つで座標系が1つに決まる（補足・OpenUSD 公式ドキュメントで確認）。",
 body=[
  "<p><b>USD の決まり：</b>OpenUSD の UsdGeom のドキュメントは「右手系の座標系に配置する」と定めています。カメラは +Y が上、+X が右、−Z の方向を見ます。つまり Y-up なら +Z が画面の手前です。upAxis に指定できるのは Y と Z だけです（X はエラー。usd-core で実行確認済み）。</p>",
  ("none", "決まり方（補足）", '''upAxis = "Y" ＋ 右手系 → +X 右 / +Y 上 / +Z 手前（Maya と同じ向き）
upAxis = "Z" ＋ 右手系 → +X 右 / +Z 上 / +Y 奥（Blender と同じ向き）
左手系はメタデータでは表せない'''),
  "<p><b>左手系の Unity とやり取りすると：</b>Unity は Y-up の左手系です。USD（右手系）の座標をそのまま使うと、左右（または前後）が鏡に映したように反転します。そのため USD を読み書きするツールは、<b>軸を1本（たとえば X か Z）反転</b>して変換し、それに合わせて面の巻き順や回転も直します。自分で変換を書くときは、位置だけでなく法線・回転・巻き順もそろえて反転しないと、モデルが裏返って見えます（補足）。</p>",
  "<p><b>orientation 属性との違い：</b>メッシュなどの <code>orientation</code>（<code>rightHanded</code> / <code>leftHanded</code>、既定は rightHanded）は、座標系の利き手ではなく<b>頂点の並び順からどちらを面の表とするか</b>の決まりです。rightHanded なら、右手の指を頂点の順に回したときの親指の向きが表（法線）です。左手系のツールから来たメッシュは、座標系を変換したうえで、巻き順が逆なら <code>orientation = \"leftHanded\"</code> を書く（または頂点の順を入れ替える）ことで表裏を合わせられます。</p>",
  ("py", "Python で確かめる（実行確認済み）", '''mesh = UsdGeom.Mesh.Define(stage, "/M")
mesh.GetOrientationAttr().Get()        # 'rightHanded'（既定）
UsdGeom.GetStageUpAxis(stage)          # 'Y'（既定）

# 負のスケールが奇数個あると、見た目の表裏が反転する
xf = UsdGeom.Xform.Define(stage, "/F")
xf.AddScaleOp().Set(Gf.Vec3f(1, 1, -1))
m2 = UsdGeom.Mesh.Define(stage, "/F/M")
m2.ComputeLocalToWorldTransform(0).GetDeterminant()   # -1.0 → 表裏が反転する'''),
  "<p class=\"small\">負のスケールで表裏が反転する点も UsdGeom のドキュメントにあります（変換行列の行列式が負なら反転）。軸を1本反転する変換は、まさにこの「負のスケール1つ」と同じことです。出典：<a href=\"https://github.com/PixarAnimationStudios/OpenUSD/blob/release/pxr/usd/usdGeom/overview.dox\">UsdGeom overview.dox（OpenUSD）</a>。</p>",
 ]),
dict(ch="5-1", asked="2026-12-30",
 q="プリムスペックとプロパティスペックがまだいまいち分からない。それぞれどのような情報が書かれるの？例で教えて",
 a="プリムスペックは1枚のレイヤーに書かれた『このパスにこんなプリムがある（指定子・型・メタデータ・子の一覧）』という記述。プロパティスペックは同じく『この属性／関係はこうだ（型・値・時間サンプル・ターゲット）』という記述。合成後のプリムは、複数レイヤーのスペックを重ねてできる1つの結果。",
 body=[
  ("usda", "1枚のレイヤーで見ると", '''def Sphere "Ball" (kind = "component")   # プリムスペック（def・Sphere・Ball・kind）
{
    double radius = 1                    # 属性スペック（double・radius・1）
    rel material:binding = </Mat>        # リレーションシップスペック（ターゲット /Mat）
}'''),
  "<p>Unity にたとえると、プリムスペックは「GameObject の記述（名前・種類・付いているコンポーネントの一覧）」、プロパティスペックは「コンポーネントの1つのフィールドの値」です。ただし USD では、同じプリムの記述が<b>レイヤーごとに何枚もあってよく</b>、強い順に重ねたものが最終的なプリムになります。プレハブとそのオーバーライドが、それぞれ別の紙に書かれているイメージです（たとえは補足）。</p>",
  ("none", "2枚のレイヤーを重ねると（実行確認済み）", '''asset.usda: def Sphere "Ball" (kind = "component") { radius = 1 }
shot.usda : over "Ball" { radius = 2 }
→ 合成後の /Ball: 型 Sphere, kind component, radius 2
   GetPrimStack() のスペック 2 個、radius の GetPropertyStack() も 2 個'''),
  "<p>本文の「それぞれのスペックに何が書かれるか（例で見る）」に、行ごとの対応表があります。</p>",
 ]),
dict(ch="5-2", asked="2026-12-31",
 q="「強いレイヤーの over があっても、弱い側の def なら def」とは、強い側で over にできるのは弱い側が class などのときだけ、という意味？",
 a="違う。強い側の over は、弱い側が def でも class でも書けて、値の上書きもちゃんと効く。この一文が言っているのは『合成後の指定子（def / over / class のどれになるか）』のことで、over を書いても弱い側の def が def のまま残る、という意味。",
 body=[
  "<p><b>2つの話を分ける：</b>(1) over を<b>書けるか・効くか</b>：いつでも書けて、値の意見は強さの順に普通に効きます。(2) 合成後の<b>指定子が何になるか</b>：over はいちばん弱い指定子で、どこかに def があれば def、class があれば class に解決されます。over のまま残るのは、どのレイヤーにも def も class もないときだけです（原典 Specifiers：over は def か class に解決される）。</p>",
  ("none", "3つの組み合わせ（usd-core で実行確認済み）", '''弱い層           強い層               合成後の指定子   size   Traverse に出る？
def "Box"  size=1 + over "Box" size=10  → def           10     出る
class "Box" size=1 + over "Box" size=10 → class         10     出ない（抽象）
（なし）          + over "Box" size=10  → over          10     出ない'''),
  "<p>つまり over は「中身を上書きする紙」で、「このプリムは実在するか・設計図か」という<b>立場</b>は def / class を書いた側が決めます。だから over を重ねてもプリムが消えたり設計図になったりはしません（説明の言い回しは補足）。</p>",
 ]),
dict(ch="5-2", asked="2026-12-31",
 q="「Sdf の Python API はプロパティ式」という文章を噛み砕いて。ほかにどんな API があり、プロパティ式ではないものはなに？",
 a="ここでの「プロパティ」は USD の属性・リレーションシップのことではなく、Python の書き方の用語。layer.subLayerPaths のように、メソッドを呼ばずに変数のような名前で読み書きする形をいう。Sdf はレイヤーやスペックの情報の多くをこの形で扱い、Usd や UsdGeom は GetXxx() / SetXxx() のメソッドで扱う。",
 body=[
  "<p><b>言葉の注意：</b>USD で「プロパティ」は属性とリレーションシップのことですが、この文の「プロパティ」は <b>Python のプロパティ</b>（オブジェクトの値を <code>obj.name</code> で読み、<code>obj.name = 値</code> で書ける仕組み）のことです。同じ言葉で意味が違います。</p>",
  ("py", "2つの書き方を比べる（usd-core で実行確認済み）", '''# Sdf：プロパティ式（代入と参照で読み書き）
layer = Sdf.Layer.CreateAnonymous()
layer.defaultPrim = "World"            # 書く（SetDefaultPrim() は Sdf.Layer にはない）
layer.subLayerPaths.append("a.usda")   # リストとして足す
spec = Sdf.CreatePrimInLayer(layer, "/World")
spec.specifier = Sdf.SpecifierDef      # プリムスペックの指定子
spec.typeName = "Xform"                # 型
spec.kind = "component"                # kind
attr = Sdf.AttributeSpec(spec, "size", Sdf.ValueTypeNames.Double)
attr.default = 4.0                     # 属性スペックの既定値
print(spec.name, spec.typeName)        # 読む → World Xform

# Usd / UsdGeom：メソッド式（Get / Set を呼ぶ）
stage = Usd.Stage.Open(layer)
prim = stage.GetPrimAtPath("/World")
prim.GetName(), prim.GetTypeName()     # ('World', 'Xform')。prim.name はない
stage.GetDefaultPrim()                 # Usd 側はメソッド
UsdGeom.Cube.Define(stage, "/World/Box").GetSizeAttr().Set(2.0)'''),
  "<p><b>Sdf でもプロパティ式でないもの：</b>「値を読み書きする」のではなく「何かを<b>する</b>」操作はメソッドや関数です。たとえば <code>Sdf.Layer.CreateNew()</code> / <code>FindOrOpen()</code> / <code>CreateAnonymous()</code>（レイヤーを作る・開く）、<code>layer.Save()</code>、<code>layer.ExportToString()</code>、<code>layer.GetPrimAtPath()</code>（探す）、<code>layer.SetTimeSample()</code> / <code>ListTimeSamplesForPath()</code>（時間サンプル）、<code>Sdf.CreatePrimInLayer()</code>（スペックを作る）などです（実行確認済み）。</p>",
  "<p><b>なぜ違うのか（補足）：</b>Sdf はレイヤーという「データそのもの」を直接いじる低レベルの API なので、フィールドを変数のように扱えると素直です。Usd は合成したステージを見る高レベルの API で、値の解決や書き込み先（編集ターゲット）の処理を伴うため、Get / Set のメソッドで動作をはっきり呼ぶ形になっていると考えられます。Unity の C# でいえば、<code>transform.position = v</code> がプロパティ式、<code>GetComponent&lt;T&gt;()</code> がメソッド式です。</p>",
 ]),
dict(ch="5-5", asked="2027-01-02",
 q="カプセル化は、Unity でアセットをエクスポートするとき必要な階層をパッケージにするのに似ている？ /World/Box と /Looks/Red でカプセル化されていないなら、World と Looks の親にプリムを作ればいいのでは？",
 a="そのとおり、それが正しい直し方。/Asset のような共通の親を作って World と Looks をその下に入れ、/Asset をデフォルトプリムにすれば、参照したときにマテリアルも一緒に持ち込まれ、バインドも付け替わる（usd-core で実行確認済み）。Unity のパッケージ書き出しとの違いは、USD は依存を自動で集めてくれない点。",
 body=[
  ("usda", "直したアセット（good.usda）", '''def Xform "Asset"                     # ← 新しく作った共通の親（デフォルトプリム）
{
    def "World" {
        def Cube "Cube" (prepend apiSchemas = ["MaterialBindingAPI"]) {
            rel material:binding = </Asset/Looks/Red>   # 親の下を指す
        }
    }
    def "Looks" {
        def Material "Red" {}
    }
}'''),
  ("none", "シーンの /Scene/Box から参照した結果（実行確認済み）", '''直す前（デフォルトプリム /World、マテリアルは /Looks/Red）:
  持ち込まれる: /Scene/Box, /Scene/Box/Cube
  バインド: なし（「参照のスコープ外を指している」という警告）

直した後（デフォルトプリム /Asset）:
  持ち込まれる: /Scene/Box/World/Cube, /Scene/Box/Looks/Red
  バインド: /Scene/Box/Looks/Red  ← パスが自動で付け替わる'''),
  "<p><b>直すときの注意（補足）：</b>(1) リレーションシップのターゲットも新しいパス（<code>/Asset/Looks/Red</code>）に書き直す。(2) 参照した側では階層が1段増える（<code>/Scene/Box/World/Cube</code>）。このアセットをすでに使っているシーンがあるなら、上書きのパスがずれないか確認する。第6部のアセット構造では、最初から「アセット名のルートプリムの下に Geom や Looks を置く」形にして、この問題が起きないようにします。</p>",
  "<p><b>Unity との似ている点・違う点（補足）：</b>「アセットとして持ち出したい範囲を1つにまとめる」という考え方は、Unity のパッケージ書き出しと同じです。ただし Unity の書き出しは、使っているマテリアルなどの<b>依存を自動で拾って</b>入れてくれます。USD の参照は<b>デフォルトプリム（または指定したプリム）の下だけ</b>を持ち込み、外にあるものは拾いません。だから作る側が、必要なものを最初から1つの親の下に置いておく必要があります。</p>",
 ]),
# ---------------------------------------------------------------- 5-4 ペイロード
dict(ch="5-4", asked="2027-01-02",
 q="Usd.Stage.Open(\"city.usda\", Usd.Stage.LoadNone) は、なぜアンロードされていることになるの？",
 a="2番目の引数 Usd.Stage.LoadNone が『ペイロードを1つもロードせずに開いて』という指示だから。city.usda の建物はペイロードでつないであるので、その中身（Body や Roof）は読み込まれない。引数を省くと既定の LoadAll になり、全部ロードされる。",
 body=[
  "<p><b>Open の2番目の引数：</b><code>Usd.Stage.Open(ファイル, 初期ロード設定)</code> の2番目は、開くときに<b>ペイロードをどうするか</b>を決めます。選べるのは <code>Usd.Stage.LoadAll</code>（すべてロード、省略したときの既定）と <code>Usd.Stage.LoadNone</code>（何もロードしない）の2つです。ロードしなかったペイロードは、あとで <code>prim.Load()</code> で1つずつ読み込めます。</p>",
  "<p><b>なぜ city.usda に効くのか：</b>例の city.usda では、3つの建物 <code>sm_bldgF_01〜03</code> が references ではなく <code>payload</code> で <code>sm_bldgF.usd</code> をつないでいます。LoadNone だとこのペイロードの先を合成しないので、建物の中身（Body、Roof）がステージに現れません。リファレンスはこの設定に関係なく常に合成されます。</p>",
  ("none", "結果の違い（usd-core で実行確認済み）", '''Open("city.usda")                    → /World, sm_bldgF_01, .../Body, ... （全部）
Open("city.usda", Usd.Stage.LoadNone) → Traverse(): ['/World'] だけ

# 建物のプリム自体は消えていない
TraverseAll():  /World, /World/sm_bldgF_01, _02, _03
sm_bldgF_01.IsLoaded()  → False
sm_bldgF_01.GetChildren() → []（中身はまだない）'''),
  "<p><b>もう1つのつまずきポイント：</b>LoadNone のとき、<code>Traverse()</code> には建物のプリム（sm_bldgF_01 など）<b>そのもの</b>も出てきません。<code>Traverse()</code> の既定の条件に「ロード済み（PrimIsLoaded）」が入っていて、ペイロードを持つのにロードしていないプリムは IsLoaded が False になるからです（4-11 のデフォルト述語）。プリムは存在しているので、<code>TraverseAll()</code> や <code>GetPrimAtPath()</code> では取り出せます。</p>",
  "<p>Unity にたとえると、シーンを開くときに Addressables の中身をまだ読み込まず、置き場所（空の親）だけを置いておき、必要なものだけ後で LoadAssetAsync するイメージです（たとえは補足）。</p>",
 ]),

dict(ch="5-4", asked="2026-12-20",
 q="reference と payload の違いがよく分からない",
 a="書き方も合成の仕組みもほぼ同じ。違いは、読み込むかどうかを後から選べるかだけ。",
 body=[
  "<ul><li><b>リファレンス</b>：ステージを開いたら必ず読み込まれる</li><li><b>ペイロード</b>：Load / Unload を切り替えられる。読まない間、中身はステージに存在しない</li></ul>",
  ("py", "Python（実行確認済み）", '''Usd.Stage.Open("shot.usda", Usd.Stage.LoadAll)
#  → /World/Chair と /World/Chair/Body がある

stage = Usd.Stage.Open("shot.usda", Usd.Stage.LoadNone)
#  → /World/Chair はあるが Body はない（IsLoaded() = False）
#  → 色はリファレンスとローカルから来るので、ちゃんと赤

stage.Load("/World/Chair")   # 必要になったら読む → Body が現れる'''),
  "<p>建物が1万棟ある街なら、全部リファレンスだと開くたびに全部のメッシュを読みます。ペイロードにすれば空の箱だけで開き、作業する建物だけを Load できます。よくある形は、シーンがアセットの軽い入口を<b>リファレンス</b>し、入口の中で重いジオメトリを<b>ペイロード</b>にする構成です（6-5）。Unity なら、リファレンスはシーンに直接置いたプレハブ、ペイロードは Addressables のように必要なときだけ読むアセットです。</p>",
  "<p class=\"small\"><b>ひっかけ：</b>強さは R が P より強い／Unload は中身を消すだけでプリム自体は残る／<code>LoadNone</code>・<code>Load()</code>・<code>Unload()</code>・<code>IsLoaded()</code> は API 名で覚える。</p>",
 ]),
# ---------------------------------------------------------------- 7-3 アセットの検証
dict(ch="7-3", asked="2026-12-22",
 q="usdchecker とは？",
 a="USD ファイルが規則どおりに書けているかを調べる、OpenUSD 付属のコマンドラインツール（USD Toolset の1つ）。",
 body=[
  ("none", "使い方", '''usdchecker chair.usda      # ファイルを検証
usdchecker chair.usdz      # USDZ パッケージも検証できる'''),
  "<p>ルール違反があればエラーや警告を一覧で出し、問題がなければ <code>Success!</code> と出します。</p>",
  "<ul><li><code>defaultPrim</code> が設定されているか（3-5。未設定はエラー）</li><li><code>upAxis</code> や <code>metersPerUnit</code> などのステージのメタデータ（この章の演習で直した3つのエラー）</li><li>参照しているファイルが見つかるか、USDZ の中身が規則どおりか</li></ul>",
  "<p>ユニットテストが通っても、ほかのアプリで正しく開けるか、Hydra で正しく描画されるかまでは分かりません。usdchecker を通すのが、アセットを安全に受け渡すための一番確かな保証です。7-4 のコンバーター演習でも、最後に usdchecker のエラーを0にしています。NVIDIA の Omniverse Asset Validator は、これに GUI や自動修正を足したものです。</p>",
  "<p class=\"small\"><b>試験：</b>Data Exchange と Debugging のドメインで「書き出した USD の準拠（compliance）を確かめるツールは？」→ usdchecker。</p>",
 ]),
]
