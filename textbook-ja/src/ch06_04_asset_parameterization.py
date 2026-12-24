"""6-4 アセットのパラメーター化（Asset Parameterization）＋演習"""

BODY = r"""
<h3>何に困っていたのか</h3>
<p>色違いの車を10色用意したいとき、色ごとにアセットを作ると、形を直すたびに10個とも直すことになります。かといって利用者に中身を自由に書き換えさせると、アセットの品質を保てません。パラメーター化は、<b>作者が「ここは変えてよい」とつまみを用意し、利用者はそのつまみだけを回す</b>やり方です。つまみには、バリアント、プリムバー、マテリアルの入力などを使います。</p>

<h3>パラメーター化とは</h3>
<p><b class="k">アセットのパラメーター化（Asset parameterization）</b>は、一部のフィールドやプロパティを<b>下流で変えられる</b>ようにして、コンテンツの再利用を可能にすることです。主な方法は2つ：<b>バリアントセット</b>と<b>primvar</b>。</p>

<div class="cols2">
<div class="box note"><span class="lbl">バリアントセット</span>離散的な選択肢（red / blue / green）。ユーザーはまず<b>エントリーポイント</b>を見て、プリムに離散的なバリアントがあるかを確かめる。アセット構造の規約で、特定のバリアント（例：アルベドの違いを表す <code>color_variant</code>）を必須にすることもある。</div>
<div class="box tip"><span class="lbl">primvar</span>離散化しにくい／非効率な変化に。補間できる追加パラメーターで、主にシェーディングへデータを渡す。<b>プリム階層を下へ継承</b>されるので、エントリーポイントに書ける。</div>
</div>

<h3>primvar によるパラメーター化</h3>
<ul>
<li>マテリアルを、<code>primvars:asset_base_color</code> などエントリーポイントの primvar を読むように作る</li>
<li>階層の複数のプリムが同じ primvar を書いたら、<b>子のオピニオンが親より強い</b></li>
<li><code>asset_</code> の接頭辞で名前空間の衝突を避ける</li>
</ul>

<h3>公開インターフェースとしての扱い</h3>
<p>明示的に「内部」と書かれていない限り、エントリーポイントに書かれたバリアントと primvar は一般に<b>「公開」</b>で、下流が編集・設定してよく、安定性が期待されます。</p>

<h3>インスタンシングとの相性</h3>
<div class="scroll-x"><table>
<tr><th></th><th>バリアント選択</th><th>primvar</th></tr>
<tr><td>シーングラフ・インスタンシング</td><td>対応</td><td>対応</td></tr>
<tr><td>選択や値の違い</td><td><b>新しいプロトタイプ</b>を生む</td><td>プロトタイプを<b>生まない</b></td></tr>
<tr><td>向いている用途</td><td>形や構成ごと変わる離散的な差</td><td>単一プロパティのパラメーター（<b>軽い選択</b>）。メモリを節約する代わりに、マテリアルでの参照（lookup）が増える</td></tr>
</table></div>

<h3>コレクションとリレーションシップ</h3>
<p>アセットのプリムインターフェースの一部として、<b>コレクションとリレーションシップ</b>で特定のプリムの所属や役割を示せます。例：実物照明（practical lights）をエントリーポイントのコレクションにまとめておけば、下流で見つけて明るさや ON/OFF を操作しやすくなります。</p>

<h3>演習のポイント（exercise_05）</h3>
<ul>
<li>roof のマテリアルは <code>UsdPrimvarReader_float3</code> で <code>accentColor</code> を読み、見つからなければ <code>inputs:fallback</code>（緑）を使う</li>
<li><code>UsdGeom.PrimvarsAPI(default_prim).CreatePrimvar("accentColor", Float3, constant)</code> を赤に → 屋根が赤</li>
<li>usdview で roof を選び accentColor を見ると、値は fallback ではなく<b>エントリーポイントから継承</b>されている。属性名の横の <b>(i)</b> は「継承されたプロパティ」の印</li>
</ul>
"""

ASSET = '''
from pxr import Usd, UsdGeom, UsdShade, Sdf

stage = Usd.Stage.CreateNew("lrg_bldgF.usda")
default_prim = UsdGeom.Xform.Define(stage, "/World").GetPrim()
stage.SetDefaultPrim(default_prim)
roof = UsdGeom.Mesh.Define(stage, "/World/Geometry/roof").GetPrim()

# roof のマテリアル：primvar を読み、なければ fallback（緑）
mtl = UsdShade.Material.Define(stage, "/World/Looks/roof")
reader = UsdShade.Shader.Define(stage, "/World/Looks/roof/PrimvarAccentColor")
reader.CreateIdAttr("UsdPrimvarReader_float3")
reader.CreateInput("fallback", Sdf.ValueTypeNames.Float3).Set((0.3372549, 0.7372549, 0.6))
reader.CreateInput("varname", Sdf.ValueTypeNames.String).Set("accentColor")
reader.CreateOutput("result", Sdf.ValueTypeNames.Float3)
UsdShade.MaterialBindingAPI.Apply(roof).Bind(mtl)
'''

CH = dict(
    id="6-4", part=6, title="アセットのパラメーター化", title_en="Asset Parameterization",
    domains=["model", "agg", "vis"],
    sources=[("Asset Parameterization", "asset-structure/asset-parameterization/index.html"), ("What Is Asset Parameterization?", "asset-structure/asset-parameterization/what-is-asset-parameterization.html"), ("Exercise: Asset Parameterization", "asset-structure/asset-parameterization/exercise-asset-parameterization.html")],
    learn=[
        "パラメーター化＝下流で一部の値を変えられるようにして再利用する",
        "バリアントセットと primvar の使い分け",
        "エントリーポイントのバリアント・primvar は「公開」",
        "インスタンシング：バリアントの違いはプロトタイプを増やし、primvar は増やさない",
        "演習：PrimvarsAPI で accentColor を作る",
    ],
    body=BODY,
    examples=[
        dict(title="演習：accentColor をアセットのパラメーターにする", run=True, py=ASSET + '''
primvars_api = UsdGeom.PrimvarsAPI(default_prim)
accent_color = primvars_api.CreatePrimvar("accentColor", Sdf.ValueTypeNames.Float3, UsdGeom.Tokens.constant)
accent_color.Set((1.0, 0.0, 0.0))
stage.Save()

# roof 自身には書いていないが、継承で見える（usdview の (i)）
pv = UsdGeom.PrimvarsAPI(roof).FindPrimvarWithInheritance("accentColor")
print("roof has local primvar:", UsdGeom.PrimvarsAPI(roof).HasPrimvar("accentColor"))
print("inherited from:", pv.GetAttr().GetPath(), "=", pv.Get())
''', usda_title="lrg_bldgF.usda（抜粋）", usda='''
#usda 1.0
(
    defaultPrim = "World"
)

def Xform "World"
{
    # エントリーポイントの primvar ＝ 公開パラメーター
    float3 primvars:accentColor = (1, 0, 0)
    uniform token primvars:accentColor:interpolation = "constant"

    def Scope "Looks"
    {
        def Material "roof"
        {
            def Shader "PrimvarAccentColor"
            {
                # primvar を読むノード
                uniform token info:id = "UsdPrimvarReader_float3"
                # 見つからないときの緑
                float3 inputs:fallback = (0.337, 0.737, 0.6)
                string inputs:varname = "accentColor"
            }
        }
    }
}
'''),
        dict(title="補足：子のオピニオンが親より強い", run=True, py=ASSET + '''
UsdGeom.PrimvarsAPI(default_prim).CreatePrimvar("accentColor", Sdf.ValueTypeNames.Float3).Set((1, 0, 0))
UsdGeom.PrimvarsAPI(stage.GetPrimAtPath("/World/Geometry")).CreatePrimvar(
    "accentColor", Sdf.ValueTypeNames.Float3).Set((0, 0, 1))
pv = UsdGeom.PrimvarsAPI(roof).FindPrimvarWithInheritance("accentColor")
print(pv.GetAttr().GetPath(), pv.Get())
'''),
        dict(title="補足：インスタンシングでのプロトタイプ数（バリアント vs primvar）", run=True, py='''
from pxr import Usd, UsdGeom, Sdf

asset = Usd.Stage.CreateNew("car.usda")
root = UsdGeom.Xform.Define(asset, "/RaceCar").GetPrim()
asset.SetDefaultPrim(root)
UsdGeom.Mesh.Define(asset, "/RaceCar/body")
vs = root.GetVariantSets().AddVariantSet("color_variant")
for v in ("red", "blue"):
    vs.AddVariant(v)
    vs.SetVariantSelection(v)
    with vs.GetVariantEditContext():
        asset.OverridePrim("/RaceCar/body").CreateAttribute("paint", Sdf.ValueTypeNames.String).Set(v)
vs.SetVariantSelection("red")
asset.Save()

def count_prototypes(mode):
    s = Usd.Stage.CreateInMemory()
    for i in range(4):
        p = s.DefinePrim(f"/World/car_{i}")
        p.GetReferences().AddReference("./car.usda")
        p.SetInstanceable(True)
        color = ["red", "blue"][i % 2]
        if mode == "variant":
            p.GetVariantSet("color_variant").SetVariantSelection(color)
        else:
            UsdGeom.PrimvarsAPI(p).CreatePrimvar("asset_base_color", Sdf.ValueTypeNames.Color3f).Set(
                (1, 0, 0) if color == "red" else (0, 0, 1))
    return len(s.GetPrototypes())

print("variant selections -> prototypes:", count_prototypes("variant"))
print("primvars           -> prototypes:", count_prototypes("primvar"))
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>UsdGeom.PrimvarsAPI(prim).CreatePrimvar(name, type, interp)</code></td><td>primvar を作る</td></tr>
<tr><td><code>UsdGeom.Tokens.constant</code></td><td>補間：プリム全体で1つの値</td></tr>
<tr><td><code>PrimvarsAPI(prim).FindPrimvarWithInheritance(name)</code></td><td>祖先から継承された primvar を探す</td></tr>
<tr><td><code>UsdPrimvarReader_float3</code></td><td>primvar を読むシェーダーノード（varname, fallback）</td></tr>
<tr><td><code>stage.GetPrototypes()</code></td><td>インスタンシングのプロトタイプ一覧（第8部）</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="raw", title="🎛️ バリアントか primvar か", desc="下流で変えたいものを選ぶと、どちらが向いているかと理由を表示します。",
             html="""<div class="chips" id="pzM"><button type="button" data-v="0">車のボディ形状（セダン／クーペ）</button><button type="button" data-v="1">ボディの塗装色（無段階）</button><button type="button" data-v="2">ストライプの色</button><button type="button" data-v="3">LOD（高／中／低）</button><button type="button" data-v="4">汚れ具合 0〜1</button></div><div class="log" id="pzO"></div>""",
             js="""{const R=[['バリアント','形や構成が離散的に変わる。違う選択はインスタンシングで別プロトタイプになる'],['primvar','無段階の値は離散化しにくい。エントリーポイントの primvar をマテリアルが読む。プロトタイプも増えない'],['primvar','単一プロパティのパラメーターは primvar が軽い（asset_accent_color など、asset_ 接頭辞）'],['バリアント','離散的な選択肢。アセット規約で必須のバリアントにすることも'],['primvar','連続値。マテリアル側で lookup が増える代わりにメモリを節約']];
const O=document.getElementById('pzO');document.getElementById('pzM').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;document.querySelectorAll('#pzM button').forEach(x=>x.setAttribute('aria-pressed',x===b));const r=R[+b.dataset.v];O.innerHTML='おすすめ：<b>'+r[0]+'</b><br>'+r[1]});}"""),
    ],
    cards=[
        ["Asset parameterization", "アセットのパラメーター化", "下流で一部の値を変えられるようにして再利用する。"],
        ["Variant set", "バリアントセット", "離散的なパラメーター。違う選択は別プロトタイプ。"],
        ["Primvar", "primvar", "補間できる追加パラメーター。階層を下へ継承される。"],
        ["UsdPrimvarReader", "プリムバーリーダー", "primvar を読むシェーダーノード。fallback を持つ。"],
        ["Inherited property (i)", "継承されたプロパティ", "usdview で (i) と表示。祖先の primvar。"],
        ["asset_ prefix", "asset_ 接頭辞", "名前空間の衝突を避けるための規約。"],
    ],
    traps=[
        ("primvar はプロトタイプを増やさない", "バリアント選択の違いは新しいプロトタイプ、primvar の違いは増やさない（補足・実行確認済み）。"),
        ("子が強い", "同じ primvar を階層の複数箇所で書いたら子のオピニオンが勝つ。"),
        ("公開がデフォルト", "エントリーポイントのバリアント・primvar は、内部と明記しない限り公開扱い。"),
        ("primvar のコスト", "メモリは節約できるが、マテリアルでの lookup が増える。"),
    ],
    quiz=[
        dict(d="Data Modeling", en="What are the two primary ways to parameterize assets?", ja="アセットをパラメーター化する主な2つの方法は？", o=[["Sublayers and payloads", "サブレイヤーとペイロード"], ["Relocates and inherits", "relocates と inherits"], ["Variant sets and primvars", "バリアントセットと primvar"], ["Kinds and purposes on each prim", "各プリムの kind と purpose"]], a=2, x=""),
        dict(d="Content Aggregation", en="Varying variant selections across instanceable prims will do what?", ja="instanceable なプリムでバリアント選択が異なると？", o=[["Break instancing entirely", "インスタンシング不可"], ["Share one prototype", "1つを共有"], ["Raise an error", "エラー"], ["Generate new prototypes", "新しいプロトタイプを生む"]], a=3, x="primvar は生まない。"),
        dict(d="Data Modeling", en="Why is primvar parameterization generally the lighter choice for single property parameters?", ja="単一プロパティのパラメーターで primvar が一般に軽い選択なのはなぜ？", o=[["It adds no prototypes, trading memory for material lookups", "プロトタイプを増やさずメモリを節約する"], ["It is faster to author than any variant or arc", "どのバリアントやアークよりも書くのが速い"], ["It disables composition on the parameterized prim", "パラメーター化したプリムの合成を止める"], ["Hydra requires a primvar for every material parameter", "Hydra はマテリアルの全パラメーターにプリムバーを求める"]], a=0, x=""),
        dict(d="Data Modeling", en="A primvar is authored on both the asset entry point and a child prim. Which value does a descendant see?", ja="同じ primvar をエントリーポイントと子プリムの両方に書いた。子孫が見るのは？", o=[["The entry point's value, which is higher", "エントリーポイントの値（上のほう）"], ["The child prim's value, which is closer", "子プリムの値（近いほう）"], ["The average of the two authored values", "書かれた2つの値の平均"], ["The reader's fallback, due to the conflict", "衝突のためリーダーの fallback"]], a=1, x="child opinions are stronger than parents."),
        dict(d="Visualization", en="In the exercise, which shader node reads primvars:accentColor and falls back to green?", ja="演習で primvars:accentColor を読み、なければ緑にするノードは？", o=[["UsdPreviewSurface", ""], ["UsdUVTexture", ""], ["UsdPrimvarReader_float3", ""], ["UsdPrimvarReader_string", ""]], a=2, x=""),
        dict(d="Debugging and Troubleshooting", en="In usdview, what does the (i) symbol next to an attribute name indicate?", ja="usdview で属性名の横の (i) は何を示す？", o=[["An inherited property, such as a primvar", "プリムバーなど継承されたプロパティ"], ["An invalid property that failed to resolve", "解決に失敗した無効なプロパティ"], ["An instanced property from a prototype", "プロトタイプ由来のインスタンスのプロパティ"], ["An interpolated property between samples", "サンプル間で補間されたプロパティ"]], a=0, x=""),
        dict(d="Content Aggregation", en="How can practical lights in an asset be made easy to find and control downstream?", ja="アセット内の実物照明を下流で見つけやすく操作しやすくするには？", o=[["Rename every light prim in the asset to LIGHT", "アセット内のライトプリムをすべて LIGHT に改名する"], ["Move them into a separate payload", "別のペイロードに移す"], ["Deactivate them until they are needed", "必要になるまで非アクティブにする"], ["Gather them in an entry-point collection", "エントリーポイントのコレクションにまとめる"]], a=3, x=""),
        dict(d="Data Modeling", en="Why use the asset_ prefix for entry point primvars such as primvars:asset_base_color?", ja="primvars:asset_base_color のように asset_ を付ける理由は？", o=[["It is required by the schema", "スキーマで必須"], ["To avoid namespace collisions", "衝突を避ける"], ["To mark them internal", "内部用の印"], ["To enable interpolation", "補間を有効化"]], a=1, x=""),
    ],
    summary=[
        "パラメーター化＝一部の値を下流で変えられるようにして再利用",
        "離散的ならバリアントセット、離散化しにくければ primvar（階層を下へ継承）",
        "エントリーポイントのバリアント・primvar は原則「公開」",
        "バリアント選択の違いはプロトタイプを増やし、primvar は増やさない",
        "コレクション・リレーションシップでプリムの所属や役割を示す",
    ],
    new_terms="パラメーター化（Parameterization）／継承されたプロパティ（Inherited property）／実物照明（Practical lights）",
    next="<p>第6部の4章目。次は <b>6-5 リファレンス／ペイロードパターンとロフティング</b>です。</p>",
)
