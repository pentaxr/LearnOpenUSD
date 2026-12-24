"""1-4 リレーションシップ（Relationships）"""

BODY = r"""
<h3>何のためにあるのか</h3>
<p>「この箱にはこのマテリアルを使う」「このライトはこの物だけを照らす」のように、あるプリムから別のプリムを指したいことがあります。パスを文字列のアトリビュートに書いておく手もありますが、そのプリムが参照で別の場所に持ち込まれたり、名前が変わったりすると、文字列は古い場所を指したまま壊れます。</p>
<p>リレーションシップは、指す先を<b>パスとして</b>覚え、合成で場所が変わったら<b>自動で読み替える</b>ことでこれを解決します。流れは、①ターゲットのパスを書く → ②参照などで階層が付け替わる → ③問い合わせると、付け替え後の正しいパスが返る、です。</p>

<h3>リレーションシップとは</h3>
<p>リレーションシップ（Relationship）は、プリム同士をつなぐ<b class="k">ポインター（リンク）</b>のようなプロパティです。あるプリムから、ほかのプリム・アトリビュート・さらには別のリレーションシップを<b>ターゲット（target）</b>として指せます。これにより、シーングラフのオブジェクト間に依存関係ができます。</p>

<h3>しくみ：パスを保存し、合成後に読み替える</h3>
<p>リレーションシップは、指す先の<b>パスの値</b>を保存します。ターゲットを問い合わせると、OpenUSD は<b class="k">パスの変換（Path Translation）</b>を行い、書かれたパスを合成後のシーンの対応するオブジェクトへ対応づけます。</p>
<figure class="diagram">
<svg viewBox="0 0 340 170" role="img" aria-label="参照で場所が変わってもリレーションシップのターゲットが付いていく図">
 <g font-size="11">
  <text x="10" y="16" fill="#5b6475">アセット側（Chair.usda）</text>
  <rect x="10" y="24" width="140" height="56" rx="6" fill="#e7f5ff" stroke="#1c7ed6"/>
  <text x="20" y="44" font-family="monospace" fill="#1d2330">/Chair/Geo</text>
  <text x="20" y="62" font-family="monospace" fill="#e8590c">rel → /Chair/Mat</text>
  <text x="190" y="16" fill="#5b6475">シーン側（参照で配置）</text>
  <rect x="190" y="24" width="140" height="56" rx="6" fill="#ebfbee" stroke="#76b900"/>
  <text x="196" y="44" font-family="monospace" fill="#1d2330" font-size="10">/Room/Chair_1/Geo</text>
  <text x="196" y="62" font-family="monospace" fill="#e8590c" font-size="10">→ /Room/Chair_1/Mat</text>
  <path d="M152 52 H188" stroke="#76b900" stroke-width="2"/>
  <text x="170" y="100" text-anchor="middle" fill="#4e7a00" font-weight="700">パスが自動で読み替えられる</text>
  <rect x="40" y="114" width="260" height="46" rx="8" fill="#fff4e6" stroke="#e8590c"/>
  <text x="170" y="133" text-anchor="middle" fill="#1d2330">ハードコードした文字列パスなら</text>
  <text x="170" y="150" text-anchor="middle" fill="#1d2330">/Chair/Mat のまま → 壊れる</text>
 </g>
</svg>
<figcaption>図1　リレーションシップはパスの変換に強い（robust against path translations）</figcaption>
</figure>
<p>これが、ハードコードしたパス文字列に対する大きな利点です。編集や参照（referencing）でターゲットのパスが変わっても、リレーションシップは<b class="k">自動的に新しい場所へ対応し直します</b>。</p>

<h3>複数のターゲット</h3>
<p>リレーションシップは<b>複数のターゲット</b>を持てます。オブジェクトのグループ化や収集に便利です。たとえば「このマテリアルを使うジオメトリ全部」を指す、といった使い方ができます。</p>

<h3>アトリビュートとの違い</h3>
<table>
<tr><th></th><th>アトリビュート</th><th>リレーションシップ</th></tr>
<tr><td>データ型</td><td>1つ持つ</td><td><b>持たない</b>（概念的には「リンク型」）</td></tr>
<tr><td>中身</td><td>値</td><td>ターゲットのパス（0個以上）</td></tr>
<tr><td>使い道</td><td>見た目・振る舞いのデータ</td><td>つながりの記録<b>だけ</b></td></tr>
</table>
<div class="box trap"><span class="lbl">ここが試験に出やすい</span>リレーションシップで<b>既存の2つのアトリビュートをつなぐことはできません</b>。それには<b class="k">アトリビュート接続（attribute connections）</b>を使います（シェーダーの入出力をつなぐときなど。2-6 で扱う）。</div>

<h3>代表的な使い道</h3>
<ul>
<li>ジオメトリをマテリアルにバインドする（<code>material:binding</code>）</li>
<li>プリムをコレクション（グループ）にまとめる</li>
<li>シェーディングネットワークでのつながり</li>
<li>階層と関係のないリンク（例：マテリアルバインディング、<code>proxyPrim</code>）</li>
</ul>
<p>ハードなパスの代わりにリレーションシップを使うと、<b>非破壊編集・ツールをまたいだ参照とアセット再利用・チームでの共同作業</b>がしやすくなります。</p>
"""

CH = dict(
    id="1-4", part=1, title="リレーションシップ", title_en="Relationships",
    domains=["model", "comp", "pipe", "vis"],
    sources=[("Relationships", "stage-setting/properties/relationships.html")],
    learn=[
        "リレーションシップ（Relationship）＝ほかのシーン要素を指すプロパティ",
        "パスの変換（Path Translation）に強い理由",
        "アトリビュートとの違い：データ型を持たない／アトリビュート同士はつなげない",
        "<code>CreateRelationship</code> / <code>GetTargets</code> / <code>SetTargets</code> / <code>AddTarget</code> / <code>RemoveTarget</code>",
        "組み込みのリレーションシップ：<code>proxyPrim</code> と <code>material:binding</code>",
    ],
    body=BODY,
    examples=[
        dict(title="例1：リレーションシップでプリムをグループにする", run=True, py='''
from pxr import Usd, UsdGeom

stage = Usd.Stage.CreateNew("relationships_ex1.usda")
UsdGeom.Xform.Define(stage, "/World")
sphere = UsdGeom.Sphere.Define(stage, "/World/Sphere")
cube = UsdGeom.Cube.Define(stage, "/World/Cube")

# 型なしの入れ物をグループにする
group = stage.DefinePrim("/World/Group")
# custom=True：スキーマにない独自のリレーションシップ
rel = group.CreateRelationship("members", custom=True)
rel.SetTargets([sphere.GetPath(), cube.GetPath()])

# 後から名前で取り出してターゲットを確認
members = group.GetRelationship("members")
print("Group members:", [str(p) for p in members.GetTargets()])
stage.Save()
print(stage.GetRootLayer().ExportToString())
''', usda_title="relationships_ex1.usda（Group 部分）", usda='''
def "Group"
{
    # custom rel＝独自のリレーションシップ
    # ターゲットは < > で囲んだパス（複数可）
    custom rel members = [
        </World/Sphere>,
        </World/Cube>,
    ]
}
'''),
        dict(title="例2：組み込みのリレーションシップ（proxyPrim）", run=True, py='''
from pxr import Usd, UsdGeom

stage = Usd.Stage.CreateNew("relationships_ex2.usda")
UsdGeom.Xform.Define(stage, "/World")
# 重い（高解像度）プリムと、軽い代理プリム
high = UsdGeom.Sphere.Define(stage, "/World/HiRes")
low = UsdGeom.Cube.Define(stage, "/World/Proxy")
UsdGeom.Imageable(high).GetPurposeAttr().Set("render")
UsdGeom.Imageable(low).GetPurposeAttr().Set("proxy")

# render 側のプリムに「代理はこれ」というリンクを書く
UsdGeom.Imageable(high).GetProxyPrimRel().SetTargets([low.GetPath()])

# proxyPrim に対応したツールはプレビューで代理を描く
draw = UsdGeom.Imageable(high).ComputeProxyPrim()
print("Preview should draw:", draw[0].GetPath() if draw else high.GetPath())
stage.Save()
''', usda_title="relationships_ex2.usda（HiRes 部分）", usda='''
def Sphere "HiRes"
{
    # スキーマ組み込みのリレーションシップ（custom がない）
    rel proxyPrim = </World/Proxy>
    # 用途（purpose）は render
    uniform token purpose = "render"
}
''', note="<code>purpose</code>（render / proxy など）は表示の用途を表すアトリビュートです。"),
        dict(title="例3：マテリアルバインディング（material:binding）", run=True, py='''
from pxr import Usd, UsdGeom, UsdShade, Sdf, Gf

stage = Usd.Stage.CreateNew("relationships_ex3.usda")
cube_1 = UsdGeom.Cube.Define(stage, "/World/Cube_1")
cube_2 = UsdGeom.Cube.Define(stage, "/World/Cube_2")
looks = stage.DefinePrim("/World/Looks")

# 緑のマテリアル（UsdPreviewSurface）
green = UsdShade.Material.Define(stage, "/World/Looks/GreenMat")
ps = UsdShade.Shader.Define(stage, "/World/Looks/GreenMat/PreviewSurface")
ps.CreateIdAttr("UsdPreviewSurface")
ps.CreateInput("diffuseColor", Sdf.ValueTypeNames.Color3f).Set(Gf.Vec3f(0, 1, 0))
green.CreateSurfaceOutput().ConnectToSource(ps.ConnectableAPI(), "surface")

# 2つの Cube に同じマテリアルをバインド
for c in (cube_1, cube_2):
    UsdShade.MaterialBindingAPI.Apply(c.GetPrim()).Bind(green)

# 直接バインディングを読んで確認
for c in (cube_1, cube_2):
    mat = UsdShade.MaterialBindingAPI(c).GetDirectBinding().GetMaterial()
    print(c.GetPath(), "->", mat.GetPath())
stage.Save()
''', usda_title="relationships_ex3.usda（Cube_1 部分）", usda='''
def Cube "Cube_1" (
    # MaterialBindingAPI を適用したしるし
    prepend apiSchemas = ["MaterialBindingAPI"]
)
{
    # マテリアルを指すリレーションシップ
    rel material:binding = </World/Looks/GreenMat>
}
''', note="シェーダーの出力をマテリアルの surface につなぐ <code>ConnectToSource</code> は<b>アトリビュート接続</b>で、リレーションシップではありません。"),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>prim.CreateRelationship(name, custom)</code></td><td>リレーションシップを作る</td></tr>
<tr><td><code>prim.GetRelationship(name)</code></td><td>名前で取得</td></tr>
<tr><td><code>rel.GetTargets()</code></td><td>ターゲットのパス一覧（パス変換済み）</td></tr>
<tr><td><code>rel.SetTargets([...])</code></td><td>ターゲットを丸ごと設定</td></tr>
<tr><td><code>rel.AddTarget(path)</code> / <code>RemoveTarget(path)</code></td><td>1つ追加／削除</td></tr>
<tr><td><code>UsdShade.MaterialBindingAPI.Apply(prim).Bind(mat)</code></td><td>マテリアルをバインド</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="raw", title="🔗 ターゲットを足したり外したりする", desc="Group の <code>members</code> リレーションシップを操作して、usda がどう変わるか見ましょう。",
             html="""<div class="chips" id="relbtns"><button type="button" data-p="/World/Sphere">Sphere</button><button type="button" data-p="/World/Cube">Cube</button><button type="button" data-p="/World/Cone">Cone</button></div><div class="code"><div class="hd usda">usda</div><pre id="relout"></pre></div><div class="log" id="rellog">ボタンで AddTarget / RemoveTarget を切り替えます。</div>""",
             js="""{const T=[];const out=document.getElementById('relout'),log=document.getElementById('rellog');
const draw=()=>{out.textContent='def "Group"\\n{\\n    custom rel members = '+(T.length===0?'None':T.length===1?'<'+T[0]+'>':'[\\n'+T.map(p=>'        <'+p+'>,').join('\\n')+'\\n    ]')+'\\n}';
document.querySelectorAll('#relbtns button').forEach(b=>b.setAttribute('aria-pressed',T.includes(b.dataset.p)))};
document.getElementById('relbtns').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const p=b.dataset.p,i=T.indexOf(p);
if(i<0){T.push(p);log.innerHTML='<code>rel.AddTarget(\"'+p+'\")</code>'}else{T.splice(i,1);log.innerHTML='<code>rel.RemoveTarget(\"'+p+'\")</code>'}draw()});draw();}"""),
        dict(kind="choice", title="🧭 どっちを使う？ リレーションシップ or アトリビュート接続",
             prompt="やりたいことを選んでください。",
             options=[
                 dict(label="Cube にマテリアルを割り当てる", html="<b>リレーションシップ</b>：<code>rel material:binding = &lt;/World/Looks/Mat&gt;</code>"),
                 dict(label="テクスチャの出力をシェーダーの入力につなぐ", html="<b>アトリビュート接続（connection）</b>：既存のアトリビュート同士をつなぐのはリレーションシップではできない。"),
                 dict(label="選択セットのように複数のプリムをまとめる", html="<b>リレーションシップ</b>：複数のターゲットを持てる。"),
                 dict(label="重いモデルの軽い代理を指定", html="<b>リレーションシップ</b>：組み込みの <code>proxyPrim</code>。"),
             ]),
    ],
    cards=[
        ["Relationship", "リレーションシップ", "ほかのプリム／プロパティを指すプロパティ。データ型を持たない。"],
        ["Target", "ターゲット", "リレーションシップが指す先のパス。複数可。"],
        ["Path Translation", "パスの変換", "書かれたパスを合成後のシーンの場所に対応づけること。"],
        ["Attribute Connection", "アトリビュート接続", "アトリビュート同士をつなぐ仕組み。シェーダーで使う。"],
        ["material:binding", "マテリアルバインディング", "ジオメトリ→マテリアルを指すリレーションシップ。"],
        ["proxyPrim", "プロキシプリム", "重いプリムから軽い代理を指す組み込みリレーションシップ。"],
        ["purpose", "パーパス（用途）", "default / render / proxy / guide の表示用途。"],
        ["custom", "カスタム", "スキーマにない独自のプロパティであるしるし。"],
    ],
    traps=[
        ("リレーションシップにデータ型はない", "「リレーションシップの型は path」などは誤り。データ型を持たず、リンクを記録するだけ。"),
        ("アトリビュート同士はつなげない", "既存の2つのアトリビュートをつなぐのは attribute connection。リレーションシップではない。"),
        ("文字列パスより強い", "参照などでパスが変わっても、リレーションシップは自動で読み替えられる（Path Translation）。文字列アトリビュートに入れたパスは読み替えられない（補足）。"),
        ("ターゲットは複数OK", "1つのリレーションシップが複数のターゲットを持てる。"),
    ],
    quiz=[
        dict(d="Data Modeling", en="Which statement about relationships is correct?", ja="リレーションシップについて正しいのは？", o=[["They store a string value that names the target prim", "ターゲットのプリム名を string 値として持つ"], ["They can hold only a single target at any time", "ターゲットは常に1つだけ"], ["They connect the values of two existing attributes", "既存の2つのアトリビュートの値をつなぐ"], ["They have no data type and only record links", "データ型を持たず、つながりだけを記録する"]], a=3, x="データ型なし・複数ターゲット可。アトリビュート同士は attribute connection。"),
        dict(d="Composition", en="An asset with a relationship targeting /Chair/Mat is referenced into /Room/Chair_1. What does GetTargets() return on the composed stage?", ja="/Chair/Mat を指すリレーションシップを持つアセットを /Room/Chair_1 に参照した。GetTargets() は？", o=[["/Room/Chair_1/Mat", "/Room/Chair_1/Mat"], ["/Chair/Mat", "/Chair/Mat"], ["An empty list", "空リスト"], ["An error because the target is outside the stage", "エラー"]], a=0, x="パスの変換により、合成後の場所 /Room/Chair_1/Mat に読み替えられます。"),
        dict(d="Visualization", en="Which mechanism should you use to connect a texture node's output to a shader's diffuseColor input?", ja="テクスチャノードの出力をシェーダーの diffuseColor 入力につなぐには？", o=[["A relationship on the shader prim", "シェーダープリムのリレーションシップ"], ["A sublayer holding the texture", "テクスチャを含むサブレイヤー"], ["An attribute connection", "アトリビュート接続"], ["A material:binding relationship", "material:binding リレーションシップ"]], a=2, x="既存のアトリビュート同士は connection でつなぎます。"),
        dict(d="Pipeline Development", en="Which method adds one more target without replacing the existing targets?", ja="既存のターゲットを置き換えずに1つ追加するメソッドは？", o=[["SetTargets()", "SetTargets()"], ["AddTarget()", "AddTarget()"], ["GetTargets()", "GetTargets()"], ["CreateRelationship()", "CreateRelationship()"]], a=1, x="SetTargets は丸ごと置き換え。AddTarget は追加。"),
        dict(d="Visualization", en="What is the purpose of the built-in proxyPrim relationship on UsdGeom.Imageable?", ja="UsdGeom.Imageable の組み込みリレーションシップ proxyPrim の目的は？", o=[["To bind a preview material to the prim for fast display", "高速表示のためにプレビュー用マテリアルをバインドする"], ["To group several prims into one collection", "複数のプリムを1つのコレクションにまとめる"], ["To define which prim is the layer's default prim", "レイヤーのデフォルトプリムを決める"], ["To point a heavy prim to a lightweight proxy for preview", "重いプリムからプレビュー用の軽い代理を指す"]], a=3, x="原典 Example 2。proxyPrim に対応したツールはプレビューで代理を描きます。"),
    ],
    summary=[
        "リレーションシップ＝ほかのプリム／プロパティを指すプロパティ。<b>データ型なし</b>",
        "ターゲットはパスで保存され、合成後にパスの変換で読み替えられる",
        "複数のターゲットを持てる（グループ化・コレクション）",
        "アトリビュート同士をつなぐのは attribute connection",
        "例：<code>material:binding</code>、<code>proxyPrim</code>、独自の <code>custom rel</code>",
    ],
    new_terms="ターゲット（Target）／パスの変換（Path Translation）／アトリビュート接続（Attribute Connection）／パーパス（purpose）",
    next="<p>第1部の4章目。次は <b>1-5 タイムコードとタイムサンプル</b>で、時間で変わる値を学びます。</p>",
)
