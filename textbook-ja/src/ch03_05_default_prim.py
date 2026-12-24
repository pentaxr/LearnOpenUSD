"""3-5 デフォルトプリム（Default Prim）"""

BODY = r"""
<h3>何に困っていたのか</h3>
<p>3-4 のリファレンスは「どのファイルの、どのプリムをつなぎ込むか」を指定します。でも、使う人が毎回 <code>@chair.usda@&lt;/Chair&gt;</code> のようにファイルの中のパスまで知っていなければならないとしたら面倒です。アセット側で中の名前を変えたとたん、参照しているシーンがすべて壊れます。</p>
<p>そこでアセットのファイルに「このファイルを参照されたら、ここを渡す」という<b>入口</b>を書いておきます。これがデフォルトプリムです。使う側はファイル名だけを書けばよくなります。</p>

<h3>全体の流れ</h3>
<ol>
<li>アセットのファイルの先頭（レイヤーのメタデータ）に <code>defaultPrim = "Car"</code> と書く</li>
<li>シーン側は <code>references = @simple_scene.usda@</code> とファイル名だけを書く</li>
<li>USD はパスが省かれていることに気づき、そのファイルの defaultPrim を見て <code>/Car</code> をつなぎ込む。同じファイルの <code>/Building</code> は入ってこない</li>
<li>defaultPrim が書かれていなければ、つなぎ込む先が決まらないので、警告を出して空のまま進む</li>
</ol>

<h3>デフォルトプリムの定義</h3>
<p>デフォルトプリム（Default Prim）は、<b>レイヤーのメタデータ</b>として指定する<b class="k">トップレベルのプリム</b>です。ステージの主な入口（ルート）になり、ほかのツールに「どこから読めばよいか」を伝えます。</p>
<pre class="code"><code><span class="cm"># simple_scene.usda（抜粋）</span>
#usda 1.0
(
    defaultPrim = "Car"   <span class="cm"># レイヤーのメタデータ：入口は Car</span>
)
def Xform "Car" { ... }      <span class="cm"># 参照されると、これが現れる</span>
def Xform "Building" { ... } <span class="cm"># デフォルトでなければ参照されない</span></code></pre>

<figure class="diagram">
<svg viewBox="0 0 340 150" role="img" aria-label="defaultPrim と参照">
 <g font-size="11">
  <rect x="10" y="10" width="140" height="100" rx="8" fill="#f8f9fa" stroke="#adb5bd"/>
  <text x="80" y="28" text-anchor="middle" font-weight="700" fill="#1d2330">simple_scene.usda</text>
  <rect x="22" y="40" width="116" height="26" rx="6" fill="#ebfbee" stroke="#76b900" stroke-width="2"/><text x="80" y="57" text-anchor="middle" fill="#1d2330">Car ★ defaultPrim</text>
  <rect x="22" y="74" width="116" height="26" rx="6" fill="#fff" stroke="#adb5bd"/><text x="80" y="91" text-anchor="middle" fill="#5b6475">Building</text>
  <path d="M150 53 H200" stroke="#76b900" stroke-width="2.5" marker-end="url(#dpA)"/>
  <defs><marker id="dpA" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#76b900"/></marker></defs>
  <rect x="200" y="10" width="130" height="100" rx="8" fill="#e7f5ff" stroke="#1c7ed6"/>
  <text x="265" y="28" text-anchor="middle" font-weight="700" fill="#1d2330">shot.usda</text>
  <text x="265" y="50" text-anchor="middle" fill="#1d2330" font-family="monospace" font-size="10">/MyCar</text>
  <text x="265" y="66" text-anchor="middle" fill="#1c7ed6" font-size="10">references =</text>
  <text x="265" y="80" text-anchor="middle" fill="#1c7ed6" font-size="10" font-family="monospace">@simple_scene.usda@</text>
  <text x="265" y="98" text-anchor="middle" fill="#4e7a00" font-size="10">→ 中身は Car</text>
  <text x="170" y="136" text-anchor="middle" fill="#e8590c">defaultPrim がないと：空のレイヤーとして解決＋警告</text>
 </g>
</svg>
<figcaption>図1　プリムパスを省いたリファレンス／ペイロードは defaultPrim を読み込む</figcaption>
</figure>

<h3>なぜ大切か</h3>
<ul>
<li>ステージにはデフォルトプリムを設定するのが<b class="k">ベストプラクティス</b>。USD を読むツールを主要なコンテンツへ導く</li>
<li>ツールによっては、デフォルトプリムがないステージを<b>無効</b>とみなすこともある</li>
<li><code>usdchecker</code> はデフォルトプリムを確認し、<b>未設定ならエラー</b>を報告する</li>
<li>ルートレイヤーが別のステージから<b>リファレンスやペイロードで読まれる</b>とき、利用者がターゲットのプリムを手で指定しなくて済む</li>
<li><code>defaultPrim</code> を "Building" に変えれば、参照したときに Building が現れる</li>
<li>設定がないまま参照すると<b class="k">空のレイヤーとして解決</b>され、ログに<b>警告</b>が出る</li>
</ul>
<div class="box note"><span class="lbl">補足（実行確認済み）</span>usd-core 26.11 では、defaultPrim のないファイルを参照すると <code>Unresolved reference prim path @nodef.usda@&lt;defaultPrim&gt;</code> という警告が出て、子プリムは空になりました。また、このバージョンでは入れ子のパス（/a/b）も SetDefaultPrim できましたが、原典は「トップレベルのプリム」でなければならないとしています。試験では原典どおり「トップレベル」と覚えましょう。</div>
"""

CH = dict(
    id="3-5", part=3, title="デフォルトプリム", title_en="Default Prim",
    domains=["comp", "pipe", "dbg"],
    sources=[("Default Prim", "composition-basics/default-prim.html")],
    learn=[
        "デフォルトプリム（Default Prim）＝レイヤーのメタデータで指定するトップレベルの入口",
        "設定はベストプラクティス。usdchecker は未設定をエラーにする",
        "参照・ペイロードでプリムパスを省くと defaultPrim が使われる",
        "未設定のまま参照すると空のレイヤー＋警告",
        "<code>SetDefaultPrim</code> / <code>GetDefaultPrim</code>",
    ],
    body=BODY,
    examples=[
        dict(title="例1：デフォルトプリムを設定する", run=True, py='''
from pxr import Usd

stage = Usd.Stage.CreateNew("default_prim.usda")
stage.DefinePrim("/hello")
stage.DefinePrim("/hello/world")
hello_prim = stage.GetPrimAtPath("/hello")

# ステージのルートレイヤーに defaultPrim を設定
stage.SetDefaultPrim(hello_prim)
assert stage.GetDefaultPrim() == hello_prim
stage.Save()
print(stage.GetRootLayer().ExportToString())
''', usda_title="default_prim.usda", usda='''
#usda 1.0
(
    # レイヤーのメタデータ
    defaultPrim = "hello"
)

# トップレベルのプリム＝入口
def "hello"
{
    def "world"
    {
    }
}
'''),
        dict(title="補足：defaultPrim がないと参照は空になる", run=True, py='''
from pxr import Usd

src = Usd.Stage.CreateNew("nodef.usda")
src.DefinePrim("/Car")
src.DefinePrim("/Building")
src.Save()  # defaultPrim なし

stage = Usd.Stage.CreateInMemory()
p = stage.DefinePrim("/MyCar")
p.GetReferences().AddReference("./nodef.usda")  # プリムパス省略
print("children (no defaultPrim):", p.GetChildren())

# プリムパスを明示すれば読める
p.GetReferences().ClearReferences()
p.GetReferences().AddReference("./nodef.usda", "/Car")
print("explicit /Car ok:", p.IsValid(), "HasDefaultPrim:", src.HasDefaultPrim())
''', note="1つ目の参照では usd-core が <code>Unresolved reference prim path</code> の警告を出します（stderr）。"),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>stage.SetDefaultPrim(prim)</code></td><td>ルートレイヤーの defaultPrim を設定</td></tr>
<tr><td><code>stage.GetDefaultPrim()</code></td><td>defaultPrim の取得</td></tr>
<tr><td><code>stage.HasDefaultPrim()</code> / <code>ClearDefaultPrim()</code></td><td>有無の確認／削除（補足）</td></tr>
<tr><td><code>layer.defaultPrim</code></td><td>Sdf.Layer のメタデータとして直接読み書き（補足）</td></tr>
<tr><td><code>usdchecker file.usda</code></td><td>未設定ならエラーを報告</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="choice", title="🎯 defaultPrim を切り替えて参照してみる", desc="simple_scene.usda の defaultPrim を選ぶと、それを参照した shot.usda の /MyCar に何が現れるかが変わります。",
             prompt="simple_scene.usda の defaultPrim は…", start=0,
             options=[
                 dict(label='"Car"', html='<b>/MyCar</b> の下に <code>Body</code>（車のメッシュ）が現れる。<br>型も Xform になる。'),
                 dict(label='"Building"', html='<b>/MyCar</b> の中身は <code>Structure</code>（建物）。名前は MyCar のまま、中身が建物に。'),
                 dict(label='未設定', html='<b>空のレイヤー</b>として解決。/MyCar には何も現れず、ログに<b>警告</b>。usdchecker はエラー。<br>回避策：<code>AddReference("simple_scene.usda", "/Car")</code> のようにプリムパスを明示。'),
             ]),
    ],
    cards=[
        ["Default Prim", "デフォルトプリム", "レイヤーのメタデータで示すトップレベルの入口プリム。"],
        ["defaultPrim", "defaultPrim（メタデータ）", "usda のレイヤーヘッダーに書くキー。"],
        ["SetDefaultPrim", "SetDefaultPrim", "ステージのルートレイヤーに defaultPrim を設定。"],
        ["usdchecker", "usdchecker", "準拠チェックツール。defaultPrim 未設定をエラーにする。"],
        ["Entry point", "入口", "ツールが最初に注目する主要コンテンツ。"],
    ],
    traps=[
        ("トップレベルのみ", "原典：SetDefaultPrim に渡すプリムはステージのトップレベルでなければならない。"),
        ("ステージではなくレイヤーのメタデータ", "defaultPrim はルートレイヤーのメタデータとして保存される。"),
        ("未設定はエラーではなく空＋警告", "参照時は空のレイヤーとして解決され、警告が出る（例外では止まらない）。usdchecker ではエラー。"),
        ("プリムパスを明示すれば不要", "AddReference(path, primPath) なら defaultPrim がなくても読める。"),
    ],
    quiz=[
        dict(d="Composition", en="A layer has no defaultPrim and is referenced without a prim path. What happens?", ja="defaultPrim のないレイヤーをプリムパスなしで参照すると？", o=[["It resolves as empty and a warning is logged", "空として解決され、警告が出る"], ["The first root prim in the file is used", "ファイル内の最初のルートプリムが使われる"], ["The stage fails to open with an error", "エラーでステージが開けない"], ["Every root prim in the layer is referenced", "レイヤーの全ルートプリムが参照される"]], a=0, x="原典：it will resolve as an empty layer and output a warning message in the log."),
        dict(d="Debugging and Troubleshooting", en="Which tool reports an error when a stage has no default prim?", ja="defaultPrim 未設定をエラーとして報告するツールは？", o=[["usdcat --flatten", "usdcat --flatten"], ["usdview --unloaded", "usdview --unloaded"], ["usdzip --list", "usdzip --list"], ["usdchecker", "usdchecker"]], a=3, x="usdchecker checks for a default prim."),
        dict(d="Data Modeling", en="Where is the defaultPrim stored?", ja="defaultPrim はどこに保存される？", o=[["As an attribute on the prim", "プリムの属性"], ["In the session layer only", "セッションレイヤーのみ"], ["As layer metadata", "レイヤーのメタデータ"], ["In a separate .json file", "別の json"]], a=2, x="A default prim is part of the layer metadata."),
        dict(d="Pipeline Development", en="Which prim may be passed to Usd.Stage.SetDefaultPrim() according to Learn OpenUSD?", ja="原典によると SetDefaultPrim に渡せるプリムは？", o=[["Any prim, at any depth in the hierarchy", "階層のどの深さのプリムでも"], ["A top-level prim directly under the root", "ルート直下のトップレベルのプリム"], ["Only a prim whose specifier is class", "指定子が class のプリムだけ"], ["Only the stage's pseudo-root prim", "ステージの疑似ルートだけ"]], a=1, x="the prim must be a top-level prim on the stage."),
        dict(d="Content Aggregation", en="Why is setting a default prim a best practice for asset files?", ja="アセットファイルに defaultPrim を設定するのがベストプラクティスな理由は？", o=[["It speeds up rendering of the whole asset", "アセット全体の描画が速くなる"], ["It turns on scenegraph instancing", "シーングラフ・インスタンシングが有効になる"], ["It sets the stage's up axis to Y", "ステージのアップ軸を Y にする"], ["Others can reference it without a prim path", "プリムパスなしで参照できる"]], a=3, x="eliminates the need for consumers to specify a target prim manually."),
        dict(d="Composition", en="simple_scene.usda has defaultPrim = \"Building\". A prim references @simple_scene.usda@ with no prim path. What is composed under it?", ja="defaultPrim = \"Building\" のファイルをプリムパスなしで参照。何が合成される？", o=[["Car and its descendants", "Car とその子孫"], ["Both Car and Building", "Car と Building の両方"], ["Building and its descendants", "Building とその子孫"], ["Nothing; a path is required", "何もない（パスが必要）"]], a=2, x="defaultPrim が指すプリムが参照される。"),
        dict(d="Debugging and Troubleshooting", en="An artist's reference shows nothing and the log says 'Unresolved reference prim path ...<defaultPrim>'. What is the best fix?", ja="参照が空で、ログに Unresolved reference prim path …<defaultPrim> と出た。最善の修正は？", o=[["Set defaultPrim in the referenced layer", "参照先に defaultPrim を設定する"], ["Convert the referenced file to .usdc", "参照先ファイルを .usdc に変換する"], ["Mute the referenced layer and reload", "参照先レイヤーをミュートして読み直す"], ["Make the referencing prim inactive", "参照元のプリムを非アクティブにする"]], a=0, x="補足（実行確認済み）：未設定時の警告文。"),
        dict(d="Pipeline Development", en="Which code sets /World as the default prim?", ja="/World を defaultPrim にするコードは？", o=[["stage.GetPrimAtPath('/World').SetDefault(True)", ""], ["stage.SetDefaultPrim(stage.GetPrimAtPath('/World'))", ""], ["stage.SetMetadata('rootPrim', Sdf.Path('/World'))", ""], ["stage.GetRootLayer().SetDefaultPrim('/World/')", ""]], a=1, x="SetDefaultPrim は Usd.Prim を受け取る。"),
    ],
    summary=[
        "デフォルトプリム＝レイヤーのメタデータで示すトップレベルの入口",
        "設定はベストプラクティス。usdchecker は未設定をエラーにする",
        "プリムパスなしの参照／ペイロードは defaultPrim を読む",
        "未設定のまま参照すると空のレイヤー＋警告",
        "<code>stage.SetDefaultPrim(prim)</code> / <code>GetDefaultPrim()</code>",
    ],
    new_terms="入口（Entry point）",
    next="<p>第3部の5章目。次は <b>3-6 バリアントセットの基本（Variant Sets Basics）</b>で第3部が終わります。</p>",
)
