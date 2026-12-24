"""1-6 プリムとプロパティのパス"""

BODY = r"""
<h3>何のためにあるのか</h3>
<p>プリムやそのアトリビュートを、プログラムやほかのファイルから指定するには「住所」が要ります。パスはその住所で、フォルダのパスと同じように <code>/World/Geometry/Box</code> と書きます。アトリビュートは <code>.size</code>、バリアントは <code>{color=red}</code> のように付け足します。パスは文字列の計算だけで扱えるので、まだプリムがなくても組み立てられます（下の質疑応答コラム）。</p>

<h3>パスとは</h3>
<p>パス（Path）は、シーングラフ内の<b class="k">プリムやプロパティの場所</b>を表します。プリムのパスは、プリム名を <code>/</code> でつないだ文字列で、ファイルシステムのディレクトリと似ています。階層の起点であるステージの<b>疑似ルート（pseudo-root）</b>は <code>/</code> で表します。</p>
<p>例：<code>/World/Geometry/Box</code> は、ルートプリム <code>World</code> の子 <code>Geometry</code> の、さらに子の <code>Box</code> を表します。</p>

<h3>3種類の区切り記号</h3>
<p>パスは <code>pxr.Sdf.Path</code> クラスで扱います。プリム・プロパティ（アトリビュートとリレーションシップ）・バリアント（Variant）をすべて表せます。</p>
<table>
<tr><th>記号</th><th>意味</th><th>例</th></tr>
<tr><td><code>/</code></td><td>プリムの名前空間（namespace）の区切り</td><td><code>/geo/box</code></td></tr>
<tr><td><code>.</code></td><td>プロパティの始まり</td><td><code>/geo/box.weight</code></td></tr>
<tr><td><code>{ }</code></td><td>バリアントの選択</td><td><code>/geo/box{size=large}</code></td></tr>
</table>
<figure class="diagram">
<svg viewBox="0 0 340 96" role="img" aria-label="パスの分解">
 <g font-family="monospace" font-size="15">
  <text x="14" y="34"><tspan fill="#1c7ed6">/World/Geom/Sphere</tspan><tspan fill="#e8590c">.userProperties:tag</tspan></text>
 </g>
 <g font-size="11"><path d="M14 44 H170" stroke="#1c7ed6" stroke-width="3"/><path d="M172 44 H330" stroke="#e8590c" stroke-width="3"/>
 <text x="92" y="64" text-anchor="middle" fill="#1c7ed6">プリムのパス（GetPrimPath）</text>
 <text x="250" y="64" text-anchor="middle" fill="#e8590c">プロパティ名（name）</text>
 <text x="250" y="82" text-anchor="middle" fill="#5b6475">: は名前空間の区切り（補足）</text></g>
</svg>
<figcaption>図1　プロパティのパス＝プリムのパス＋「.」＋プロパティ名</figcaption>
</figure>

<h3>パスの4つの使い道</h3>
<ol>
<li><b>一意に識別する</b>：シーン内のすべてのプリムとプロパティは固有のパスを持つ</li>
<li><b>階層をたどる</b>：ステージを通じて特定のプリムにアクセスする</li>
<li><b>書き込む場所を指定する</b>：プリムを作る・変えるときの配置場所</li>
<li><b>問い合わせ・絞り込み</b>：<code>Sdf.PathExpression</code> で位置にもとづいてプリムを選ぶ</li>
</ol>

<h3>パスは「場所」であって「実体」ではない</h3>
<p><code>GetPrimAtPath()</code> は有効か無効なプリムを返すので、<b class="k">使う前に必ず有効性を確認</b>します。「無効」とは、そのプリムがステージに存在しない、またはパス自体が不正な場合です。</p>
<p>同じように、プロパティのパスは場所を示すだけで、<b class="k">それ自体は何も作りません</b>。<code>AppendProperty</code> でパスを組み立て、<code>CreateAttribute</code> や <code>CreateRelationship</code> で実際のスペック（spec）を書きます。</p>
"""

PARSE_HTML = r"""
<div class="small">パスを入力（またはボタンで例を選択）すると、種類と構成要素に分解します。</div>
<div class="chips" id="pexs"><button type="button">/World/Geometry/Box</button><button type="button">/geo/box.weight</button><button type="button">/geo/box{size=large}</button><button type="button">/World/Geom/Sphere.userProperties:tag</button><button type="button">/</button><button type="button">Geometry/Box</button></div>
<input id="pin" type="text" value="/World/Geometry/Box" style="width:100%;font-size:16px;padding:8px;font-family:monospace;border-radius:8px;border:1px solid var(--line);background:var(--bg);color:var(--ink)" aria-label="パス">
<div class="log" id="pout"></div>
"""
PARSE_JS = r"""
{const i=document.getElementById('pin'),o=document.getElementById('pout');
const f=()=>{const p=i.value.trim();let h='';
if(p==='/'){o.innerHTML='<b>疑似ルート（pseudo-root）</b>。すべてのプリムの親。';return}
const abs=p.startsWith('/');const dot=p.indexOf('.');const prim=dot<0?p:p.slice(0,dot),prop=dot<0?'':p.slice(dot+1);
const vm=prim.match(/\{([^=}]+)=([^}]*)\}/);const names=prim.replace(/\{[^}]*\}/g,'').split('/').filter(Boolean);
h+=`<div>${abs?'絶対パス（absolute）':'相対パス（relative・補足）'}</div>`;
h+=`<div>種類：<b>${prop?'プロパティのパス（IsPropertyPath）':vm?'バリアント選択つきのプリムパス':'プリムのパス（IsPrimPath）'}</b></div>`;
h+=`<div>プリム階層：${names.map((n,k)=>`<code>${n.replace(/[<>&]/g,'')}</code>`).join(' → ')||'—'}</div>`;
if(names.length)h+=`<div>名前（name）：<code>${(prop||names[names.length-1]).replace(/[<>&]/g,'')}</code>　親（GetParentPath）：<code>${prop?prim.replace(/[<>&]/g,''):(abs?'/':'')+names.slice(0,-1).join('/')||'/'}</code></div>`;
if(vm)h+=`<div>バリアントセット <code>${vm[1].replace(/[<>&]/g,'')}</code> で <code>${vm[2].replace(/[<>&]/g,'')}</code> を選択</div>`;
if(prop&&prop.includes(':'))h+=`<div>プロパティ名の <code>:</code> は名前空間の区切り（例：primvars:, xformOp:, userProperties:）</div>`;
o.innerHTML=h};
i.addEventListener('input',f);document.getElementById('pexs').addEventListener('click',e=>{const b=e.target.closest('button');if(b){i.value=b.textContent;f()}});f();}
"""

CH = dict(
    id="1-6", part=1, title="プリムとプロパティのパス", title_en="Prim and Property Paths",
    domains=["model", "pipe", "dbg"],
    sources=[("Prim and Property Paths", "stage-setting/prim-property-paths.html")],
    learn=[
        "パス（Path）がプリム・プロパティ・バリアントの場所を表すこと",
        "区切り記号 <code>/</code>・<code>.</code>・<code>{ }</code> の意味",
        "<code>Sdf.Path</code> の組み立て：<code>AppendChild</code> / <code>AppendProperty</code> / <code>GetParentPath</code> / <code>GetPrimPath</code>",
        "パスは場所であって実体ではない：有効性の確認と Create 系 API",
        "パスの4つの使い道（識別・移動・書き込み先・絞り込み）",
    ],
    body=BODY,
    examples=[
        dict(title="例1：パスでプリムを取得し、有効性を確かめる", run=True, py='''
from pxr import Usd

stage = Usd.Stage.CreateNew("paths.usda")
stage.DefinePrim("/hello")
stage.DefinePrim("/hello/world")

hello = stage.GetPrimAtPath("/hello")
hello_world = stage.GetPrimAtPath("/hello/world")
# /world は存在しない → 無効なプリム
world = stage.GetPrimAtPath("/world")

print("Is /hello valid?", hello.IsValid())
print("Is /hello/world valid?", hello_world.IsValid())
print("Is /world valid?", world.IsValid())
stage.Save()
''', usda_title="paths.usda", usda='''
#usda 1.0

# /hello
def "hello"
{
    # /hello/world（/world ではない）
    def "world"
    {
    }
}
'''),
        dict(title="例2：Sdf.Path でパスを組み立てて移動する", run=True, py='''
from pxr import Usd, UsdGeom, Sdf

stage = Usd.Stage.CreateInMemory()
world = Sdf.Path("/World")
# AppendChild で子のパスを作る
geometry = world.AppendChild("Geometry")
sphere = geometry.AppendChild("Sphere")

stage.DefinePrim(world)
stage.DefinePrim(geometry)
UsdGeom.Sphere.Define(stage, sphere)

print("path:", sphere)
print("IsPrimPath:", sphere.IsPrimPath())
print("parent:", sphere.GetParentPath())
print("name:", sphere.name)
print("Geometry valid:", stage.GetPrimAtPath(geometry).IsValid())
'''),
        dict(title="例3：プロパティのパスからアトリビュートとリレーションシップを書く", run=True, py='''
from pxr import Usd, UsdGeom, Sdf

stage = Usd.Stage.CreateNew("paths_property_authoring.usda")
sphere = UsdGeom.Sphere.Define(stage, "/World/Geom/Sphere")

# プロパティのパスを組み立てる（まだ何も作られない）
p = sphere.GetPath().AppendProperty("userProperties:tag")
print(p, "| prim:", p.GetPrimPath(), "| name:", p.name)
owner = stage.GetPrimAtPath(p.GetPrimPath())
print("defined before:", owner.GetAttribute(p.name).IsDefined())

# CreateAttribute で初めてスペックが書かれる
attr = owner.CreateAttribute(p.name, Sdf.ValueTypeNames.String)
attr.Set("surveyed")
print("defined after:", attr.IsDefined(), stage.GetAttributeAtPath(p).Get())

# リレーションシップも同じ流れ
marker = UsdGeom.Xform.Define(stage, "/World/Markers/MarkerA")
r = sphere.GetPath().AppendProperty("my:ref")
rel = owner.CreateRelationship(r.name)
rel.AddTarget(marker.GetPath())
print([str(t) for t in stage.GetRelationshipAtPath(r).GetTargets()])
stage.Save()
''', usda_title="paths_property_authoring.usda（Sphere 部分）", usda='''
def Sphere "Sphere"
{
    # パス /World/Geom/Sphere.my:ref のリレーションシップ
    custom rel my:ref = </World/Markers/MarkerA>
    # パス /World/Geom/Sphere.userProperties:tag のアトリビュート
    custom string userProperties:tag = "surveyed"
}
''', note="<code>CreateAttribute</code> で作ったスキーマ外のプロパティは、usda では <code>custom</code> がつきます（補足・実行確認済み）。"),
        dict(title="補足：パスの種類を判定する", run=True, py='''
from pxr import Sdf

for s in ["/geo/box", "/geo/box.weight", "/geo/box{size=large}", "/"]:
    p = Sdf.Path(s)
    print(f"{s:22} prim={p.IsPrimPath()} prop={p.IsPropertyPath()} "
          f"variant={p.ContainsPrimVariantSelection()} root={p.IsAbsoluteRootPath()}")
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>Sdf.Path("/World")</code></td><td>パスを作る</td></tr>
<tr><td><code>path.AppendChild(name)</code></td><td>子プリムのパス</td></tr>
<tr><td><code>path.AppendProperty(name)</code></td><td>プロパティのパス</td></tr>
<tr><td><code>path.GetParentPath()</code> / <code>GetPrimPath()</code></td><td>親のパス／所属プリムのパス</td></tr>
<tr><td><code>path.name</code></td><td>末尾の名前</td></tr>
<tr><td><code>path.IsPrimPath()</code> / <code>IsPropertyPath()</code></td><td>種類の判定</td></tr>
<tr><td><code>prim.GetPath()</code></td><td>プリムのパス（Sdf.Path）</td></tr>
<tr><td><code>stage.GetPrimAtPath</code> / <code>GetAttributeAtPath</code> / <code>GetRelationshipAtPath</code> / <code>GetPropertyAtPath</code></td><td>パスから取得</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="raw", title="🧭 パス分解ツール", html=PARSE_HTML, js=PARSE_JS),
    ],
    cards=[
        ["Path / Sdf.Path", "パス", "プリム・プロパティ・バリアントの場所を表す。"],
        ["Pseudo-root", "疑似ルート", "パス / 。階層の起点。"],
        ["Namespace", "名前空間", "プリムの入れ子構造。/ で区切る。"],
        ["Property path", "プロパティのパス", "プリムのパス + . + プロパティ名。"],
        ["Variant selection path", "バリアント選択パス", "/geo/box{size=large} のように { } で表す。"],
        ["AppendChild", "AppendChild", "子プリムのパスを作る Sdf.Path のメソッド。"],
        ["AppendProperty", "AppendProperty", "プロパティのパスを作る。何も作成はしない。"],
        ["Sdf.PathExpression", "パス式", "パスのパターンでプリムを絞り込む仕組み。"],
    ],
    traps=[
        ("パスは作成しない", "<code>AppendProperty</code> や <code>Sdf.Path(...)</code> はパスを作るだけ。プロパティそのものは <code>CreateAttribute</code> / <code>CreateRelationship</code> で作る。"),
        ("区切りの取り違え", "<code>/</code> はプリム、<code>.</code> はプロパティ、<code>{}</code> はバリアント。<code>:</code> はプロパティ名の中の名前空間（例：primvars:displayColor）。"),
        ("GetPrimAtPath は例外を出さない", "存在しないパスでは無効なプリムが返る。使う前に <code>IsValid()</code>。"),
        ("/hello/world と /world は別物", "名前が同じでも、親が違えば別のプリム。"),
    ],
    quiz=[
        dict(d="Data Modeling", en="Which string is a property path?", ja="プロパティのパスはどれ？", o=[["/geo/box", ""], ["/geo/box.weight", ""], ["/geo/box{size=large}", ""], ["/geo/box/weight", ""]], a=1, x="ピリオド以降がプロパティ。D は weight という名前の子プリムのパス。"),
        dict(d="Data Modeling", en="What does the path /geo/box{size=large} express?", ja="/geo/box{size=large} は何を表す？", o=[["A property named size on the prim box, valued large", "box プリムの size プロパティ（値は large）"], ["A relationship target pointing at large", "large を指すリレーションシップターゲット"], ["A metadata field named size with value large", "値が large の size メタデータ"], ["The box prim with variant set 'size' set to 'large'", "バリアント size で large を選んだ box"]], a=3, x="波かっこはバリアント選択を表します。"),
        dict(d="Pipeline Development", en="After p = prim.GetPath().AppendProperty('userProperties:tag'), what exists on the stage?", ja="AppendProperty でパスを作った直後、ステージには何がある？", o=[["Nothing new; a path is only an address", "何も増えない。パスは住所にすぎない"], ["A string attribute named userProperties:tag", "userProperties:tag という string アトリビュート"], ["An empty relationship named userProperties:tag", "userProperties:tag という空のリレーションシップ"], ["A custom metadata entry on the prim's own spec", "プリム自身のスペックにカスタムメタデータ"]], a=0, x="原典 Example 3：A property path identifies a property location but does not create anything by itself."),
        dict(d="Pipeline Development", en="Which Sdf.Path method returns /World/Geometry for /World/Geometry/Sphere?", ja="/World/Geometry/Sphere から /World/Geometry を得るメソッドは？", o=[["AppendChild()", ""], ["GetPrimPath()", ""], ["GetParentPath()", ""], ["GetNameToken()", ""]], a=2, x="親のパスは GetParentPath。GetPrimPath はプロパティのパスから所属プリムを得るときに使う（プリムパスにはそのまま自分を返す）。"),
        dict(d="Debugging and Troubleshooting", en="stage.GetPrimAtPath('/world') is called on a stage that only contains /hello/world. What happens?", ja="/hello/world しかないステージで GetPrimAtPath('/world') を呼ぶと？", o=[["It returns /hello/world because the prim name matches", "名前が一致するので /hello/world を返す"], ["It returns an invalid prim; check IsValid() before use", "無効なプリムが返る（使う前に IsValid で確認）"], ["It raises an exception because the path does not exist", "パスがないので例外になる"], ["It creates a new typeless prim at /world", "/world に新しい型なしプリムを作る"]], a=1, x="パスは完全な場所で一致させます。存在しなければ無効なプリム。"),
    ],
    summary=[
        "パス＝プリム・プロパティ・バリアントの場所。<code>Sdf.Path</code> で扱う",
        "<code>/</code> プリム、<code>.</code> プロパティ、<code>{}</code> バリアント",
        "使い道：一意の識別・階層の移動・書き込み先・絞り込み（Sdf.PathExpression）",
        "<code>AppendChild</code> / <code>AppendProperty</code> / <code>GetParentPath</code> / <code>GetPrimPath</code>",
        "パスは場所だけ。取得したら有効性を確認、作るなら Create 系 API",
    ],
    new_terms="名前空間（Namespace）／スペック（Spec）／パス式（Sdf.PathExpression）／バリアント選択パス",
    next="<p>第1部の6章目。次は <b>1-7 USD のファイル形式</b>（.usd / .usda / .usdc / .usdz）です。</p>",
)
