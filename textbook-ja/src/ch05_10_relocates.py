"""5-10 relocates（再配置）＋演習"""

BODY = r"""
<h3>なぜ relocates が要るのか</h3>
<p>アセットを参照すると、その子は参照元プリムの下に現れます。ステージ上の本物のプリムですが、<b>自分のレイヤーで書いたものではなく</b>、合成の結果として現れただけです。</p>
<p>この違いは、名前を変えたり移動したくなったときに効いてきます。自分で書いたプリムなら自分のレイヤーを直せば済みますが、合成アーク越しに来たプリムの名前はソースのアセットにあり、それを直すと<b>ほかの利用者全員</b>に影響します。</p>
<p><b class="k">relocates（再配置）</b>はこの問題を解きます。relocate は<b>レイヤーのメタデータ</b>に書くルールで、「プリムが本来現れるパス」を「このレイヤースタックで置きたいパス」へ対応づけます。ソースのアセットは変わらず、それを参照するほかのシーンにも影響しません。</p>

<div class="box note"><span class="lbl">LIVERPS の E</span>relocates は LIVERPS の <b>E</b>（r<b>E</b>locates）。強さは variant sets と references の間です。だから覚え方が LIVRPS から <b>LIVERPS</b> に変わりました。</div>

<h3>書き方とルール</h3>
<ul>
<li>レイヤーメタデータに、<b>ソースパス：ターゲットパス</b>の辞書として書く</li>
<li>対象は<b>プリムのパスだけ</b>。プリムとその下すべてを動かす。属性やリレーションシップ単体は動かせない</li>
<li>使いどころ：自分が所有しない／直したくない参照アセットの中のプリム、パイプラインの命名規則に合わない名前、下流のために名前空間を整理したいがアセットはそのまま使い続けたいとき</li>
</ul>

<h3>3つの使い方</h3>
<div class="scroll-x"><table>
<tr><th>使い方</th><th>例</th></tr>
<tr><td>その場で改名（rename）</td><td><code>&lt;/World/StreetLamp/lamp_grp_v2_FINAL&gt;: &lt;/World/StreetLamp/geometry&gt;</code></td></tr>
<tr><td>親を変える（reparent）</td><td><code>&lt;/World/District_01/clock_tower&gt;: &lt;/World/Landmarks/clock_tower&gt;</code></td></tr>
<tr><td>取り除く（remove）</td><td><code>&lt;/World/Sign_01/tmp_rig_helper&gt;: &lt;&gt;</code>（空パス）</td></tr>
</table></div>
<p>取り除く場合は<b>合成時の除去</b>で、非アクティブ化（deactivation）とは違います。プリムはステージにまったく現れません。</p>

<figure class="diagram">
<svg viewBox="0 0 340 150" role="img" aria-label="relocates による親の付け替え">
 <g font-size="10.5" font-family="monospace">
  <text x="80" y="14" text-anchor="middle" font-family="sans-serif" font-weight="700" fill="#1d2330">block_asset（そのまま）</text>
  <text x="10" y="36" fill="#1d2330">Block</text>
  <text x="24" y="54" fill="#1d2330">├ office_tower</text>
  <text x="24" y="72" fill="#1d2330">├ warehouse</text>
  <text x="24" y="90" fill="#e8590c">└ clock_tower</text>
  <text x="250" y="14" text-anchor="middle" font-family="sans-serif" font-weight="700" fill="#1d2330">合成後のステージ</text>
  <text x="180" y="36" fill="#1d2330">World</text>
  <text x="190" y="54" fill="#1d2330">├ District_01</text>
  <text x="204" y="72" fill="#1d2330">├ office_tower</text>
  <text x="204" y="90" fill="#1d2330">└ warehouse</text>
  <text x="190" y="108" fill="#1d2330">└ Landmarks</text>
  <text x="204" y="126" fill="#e8590c">└ clock_tower</text>
  <path d="M130 88 C 160 95, 170 120, 200 124" stroke="#e8590c" fill="none" stroke-width="2" marker-end="url(#ar510)"/>
  <defs><marker id="ar510" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#e8590c"/></marker></defs>
 </g>
</svg>
<figcaption>図1　アセットを直さずに、合成で来たプリムを別の親の下へ</figcaption>
</figure>

<h3>知っておくべき制約（混乱の大半はこの2つ）</h3>
<div class="box warn"><span class="lbl">① 合成アークで来たプリムだけ</span>自分のレイヤースタックで直接定義したプリムをソースにすると、relocate は効きません。しかも<b>合成エラーにならず</b>、プリムは<b>黙って消え</b>、ターゲットも作られません。relocate を足してプリムが消えたら、ソースが本当にリファレンスやペイロードから来ているか確認しましょう。</div>
<div class="box warn"><span class="lbl">② 元のパスにはもう書けない</span>relocate が効くと、古いパスはステージ上に存在しません。そこに書いたオピニオンは<b>無視</b>され、こちらは USD が<b>警告</b>を出します（invalid opinion at the relocation source path …, which will be ignored）。以後は<b>ターゲットのパス</b>に書きます。</div>

<h3>usdview で確かめる</h3>
<ul>
<li>relocates_simple.usd：ツリーには <code>geometry</code>（下に pole と bulb）。ディスク上の lamp_asset.usd には <code>lamp_grp_v2_FINAL</code> しかない</li>
<li><code>geometry</code> を選んで <b>Composition</b> タブを開くと、リファレンスのアークと relocate が並んで見える</li>
<li>ターゲットを書き換えて <b>File &gt; Reload All Layers</b> すると、ツリーの名前が追従する</li>
</ul>
"""

ASSET = '''
from pxr import Usd, Sdf

# ベンダーの看板アセット（原典では既存ファイル）
a = Sdf.Layer.CreateNew("signage_asset.usda")
a.ImportFromString("""#usda 1.0
(
    defaultPrim = "Sign"
)
def Xform "Sign"
{
    def Mesh "sign_MESH_01"
    {
    }
    def Mesh "post_MESH_01"
    {
    }
    def Xform "tmp_rig_helper"
    {
    }
}
""")
a.Save()

stage = Usd.Stage.CreateNew("main_street_signage.usda")
stage.DefinePrim("/World/Sign_01", "Xform").GetReferences().AddReference("./signage_asset.usda")
def children():
    return [p.GetName() for p in stage.GetPrimAtPath("/World/Sign_01").GetChildren()]
'''

CH = dict(
    id="5-10", part=5, title="relocates（再配置）", title_en="Relocates",
    domains=["comp", "agg", "dbg"],
    sources=[("Relocates", "creating-composition-arcs/relocates/index.html"), ("What Are Relocates?", "creating-composition-arcs/relocates/what-are-relocates.html"), ("Exercise: Working With Relocates", "creating-composition-arcs/relocates/working-with-relocates.html")],
    learn=[
        "relocates＝所有しない（合成で来た）プリムを改名・移動・除去するアーク（LIVERPS の E）",
        "レイヤーメタデータにソース：ターゲットの辞書で書く",
        "改名・親の付け替え・空パスでの除去",
        "2つの制約：ローカル定義のプリムは黙って消える／元のパスのオピニオンは無視される",
        "Python では <code>layer.relocates</code> に書く",
    ],
    body=BODY,
    examples=[
        dict(title="演習：命名を整え、リグヘルパーを除去", run=True, py=ASSET + '''
print("before:", children())
# relocates はプリムではなくレイヤーのメタデータ
stage.GetRootLayer().relocates = [
    (Sdf.Path("/World/Sign_01/sign_MESH_01"), Sdf.Path("/World/Sign_01/sign")),
    (Sdf.Path("/World/Sign_01/post_MESH_01"), Sdf.Path("/World/Sign_01/post")),
    (Sdf.Path("/World/Sign_01/tmp_rig_helper"), Sdf.Path.emptyPath),   # 除去
]
print("after: ", children())
stage.Save()
print(stage.GetRootLayer().ExportToString().split("def")[0])
''', usda_title="main_street_signage.usda", usda='''
#usda 1.0
(
    # レイヤーメタデータ：ソース : ターゲット
    relocates = {
        # 命名規則に合わせて改名
        </World/Sign_01/sign_MESH_01>: </World/Sign_01/sign>,
        </World/Sign_01/post_MESH_01>: </World/Sign_01/post>,
        # 空パス <> は除去
        </World/Sign_01/tmp_rig_helper>: <>
    }
)

def "World"
{
    # アセット側は一切変更しない
    def Xform "Sign_01" (
        prepend references = @./signage_asset.usda@
    )
    {
    }
}
'''),
        dict(title="制約①：ローカル定義のプリムは黙って消える", run=True, py='''
from pxr import Usd, Sdf

stage = Usd.Stage.CreateInMemory()
stage.DefinePrim("/World/Local/child")          # 自分のレイヤーで定義
stage.GetRootLayer().relocates = [
    (Sdf.Path("/World/Local/child"), Sdf.Path("/World/Local/renamed")),
]
print("children:", [p.GetName() for p in stage.GetPrimAtPath("/World/Local").GetChildren()])
print("renamed exists:", stage.GetPrimAtPath("/World/Local/renamed").IsValid())
'''),
        dict(title="制約②：元のパスへのオピニオンは無視される", run=True, py=ASSET + '''
layer = stage.GetRootLayer()
layer.relocates = [(Sdf.Path("/World/Sign_01/sign_MESH_01"), Sdf.Path("/World/Sign_01/sign"))]
# うっかり古いパスに書いてしまう
old = stage.OverridePrim("/World/Sign_01/sign_MESH_01")
print("old path valid:", old.IsValid())
for err in stage.GetCompositionErrors():
    print("composition error:", type(err).__name__)
# 正しくはターゲットのパスに書く
stage.GetPrimAtPath("/World/Sign_01/sign").CreateAttribute("note", Sdf.ValueTypeNames.String).Set("ok")
print(stage.GetPrimAtPath("/World/Sign_01/sign").GetAttribute("note").Get())
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>layer.relocates = [(src, dst), …]</code></td><td>relocates を書く（レイヤーメタデータ）</td></tr>
<tr><td><code>Sdf.Path.emptyPath</code></td><td>ターゲットにすると除去（usda では <code>&lt;&gt;</code>）</td></tr>
<tr><td><code>stage.GetCompositionErrors()</code></td><td>合成エラーの一覧（補足）</td></tr>
<tr><td>usdview：Composition タブ</td><td>リファレンスと relocate が見える</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="raw", title="🚚 relocates を試す", desc="relocate のルールを選ぶと、合成後のツリーと注意点が変わります。",
             html="""<div class="chips" id="rlM"><button type="button" data-v="none">なし</button><button type="button" data-v="ren">改名</button><button type="button" data-v="rep">親を変える</button><button type="button" data-v="rm">除去 &lt;&gt;</button><button type="button" data-v="loc">ローカル定義を指す</button><button type="button" data-v="old">元のパスに over</button></div><pre class="code" id="rlT" style="margin-top:8px"></pre><div class="log" id="rlO"></div>""",
             js="""{let m='ren';const T=document.getElementById('rlT'),O=document.getElementById('rlO');
const R={none:['World\\n├ District_01  (ref)\\n│ ├ office_tower\\n│ └ clock_tower\\n└ Landmarks','アセットどおりの階層。'],
ren:['World\\n├ District_01  (ref)\\n│ ├ office_tower\\n│ └ <b>clock</b>\\n└ Landmarks','<code>&lt;…/clock_tower&gt;: &lt;…/clock&gt;</code> アセットは無変更で改名。'],
rep:['World\\n├ District_01  (ref)\\n│ └ office_tower\\n└ Landmarks\\n  └ <b>clock_tower</b>','別の親へ。District_01 の子ではなくなる。'],
rm:['World\\n├ District_01  (ref)\\n│ └ office_tower\\n└ Landmarks','空パスで<b>合成時に除去</b>。非アクティブとは違い、ステージに現れない。'],
loc:['World\\n├ District_01  (ref)\\n│ ├ office_tower\\n│ └ clock_tower\\n└ Landmarks\\n  <s>(my_light)</s>','Landmarks/my_light（自分で定義）をソースにすると、<b>エラーなしで消え</b>、ターゲットも作られない。'],
old:['World\\n├ District_01  (ref)\\n│ └ office_tower\\n└ Landmarks\\n  └ clock_tower','relocate 後に <code>over \"clock_tower\"</code> を District_01 の下に書くと<b>無視</b>され、警告が出る。ターゲットに書く。']};
const d=()=>{document.querySelectorAll('#rlM button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===m));T.innerHTML=R[m][0];O.innerHTML=R[m][1]};
document.getElementById('rlM').addEventListener('click',e=>{const b=e.target.closest('button');if(b){m=b.dataset.v;d()}});d();}"""),
    ],
    cards=[
        ["Relocate", "relocates（再配置）", "合成で来たプリムのパスを、このレイヤースタックで付け替えるアーク。LIVERPS の E。"],
        ["Layer metadata", "レイヤーメタデータ", "relocates を書く場所。プリムではなくレイヤーに書く。"],
        ["Source path / Target path", "ソースパス／ターゲットパス", "本来現れるパス／置きたいパス。"],
        ["Empty path <>", "空パス", "ターゲットにすると合成時に除去。"],
        ["Reparent", "親の付け替え", "サブツリーの外へ移す使い方。"],
        ["LIVERPS", "LIVERPS", "relocates が入って LIVRPS から変わった強さの順序。"],
    ],
    traps=[
        ("プリムだけ", "属性・リレーションシップ単体は relocate できない。"),
        ("ローカル定義は黙って消える", "エラーにならない。プリムが消えたらソースが参照・ペイロード由来か確認。"),
        ("元のパスは無効", "古いパスへのオピニオンは無視され警告が出る。ターゲットに書く。"),
        ("除去 ≠ 非アクティブ", "<code>&lt;&gt;</code> は合成時に現れなくなる。active=false はプリムが存在したまま。"),
        ("どこに書く？", "prim のメタデータではなく<b>レイヤー</b>のメタデータ。Python は <code>layer.relocates</code>。"),
        ("強さ", "V と R の間（L I V E R P S）。"),
    ],
    quiz=[
        dict(d="Composition", en="What problem do relocates solve?", ja="relocates が解決する問題は？", o=[["Loading heavy data only when needed", "重いデータを必要なときだけ読む"], ["Switching between the variants of an asset", "アセットのバリアントを切り替える"], ["Renaming or moving prims that came from arcs", "アークで来たプリムを改名・移動する"], ["Converting files between USD formats", "USD の形式間でファイルを変換する"]], a=2, x="What Are Relocates?"),
        dict(d="Composition", en="Where are relocates authored?", ja="relocates はどこに書く？", o=[["As layer metadata mapping source to target", "ソースとターゲットの対応表"], ["As prim metadata on the moved prim", "移すプリム自身のメタデータ"], ["As a string attribute on the parent", "親プリムに書いた string 属性"], ["Only inside the stage's session layer, never saved", "ステージのセッションレイヤーだけ（保存されない）"]], a=0, x="Python: stage.GetRootLayer().relocates = [...]"),
        dict(d="Composition", en="Where do relocates sit in LIVERPS strength ordering?", ja="LIVERPS で relocates はどこ？", o=[["Strongest, above local opinions", "最強（ローカルより上）"], ["Between payloads and specializes", "payloads と specializes の間"], ["Weakest, below specializes", "最弱（specializes より下）"], ["Between variant sets and references", "variant sets と references の間"]], a=3, x="E。"),
        dict(d="Composition", en="What does relocating a prim to the empty path <> do?", ja="空パス <> へ relocate すると？", o=[["Deactivates the prim but keeps it", "プリムを残したまま非アクティブにする"], ["Removes the prim during composition", "合成時にプリムを取り除く"], ["Moves the prim up to the stage root", "プリムをステージのルートへ移す"], ["Raises an error for the empty path", "空のパスでエラーになる"]], a=1, x="composition-time removal, not a deactivation."),
        dict(d="Debugging and Troubleshooting", en="After adding a relocate, a prim disappears and the target is never created, with no composition error. What is the most likely cause?", ja="relocate を足したらプリムが消え、ターゲットも無く、エラーもない。最も可能性の高い原因は？", o=[["The referenced asset failed to load", "参照したアセットの読み込みに失敗した"], ["The target path contains a typo", "ターゲットのパスに綴りの誤りがある"], ["The source prim is local, not from an arc", "ソースがアーク由来でなくローカルにある"], ["The payloads in the scene are unloaded", "シーンのペイロードがアンロードされている"]], a=2, x="caution の内容（補足・実行確認済み）。"),
        dict(d="Debugging and Troubleshooting", en="You author an over at a relocate's source path. What happens?", ja="relocate のソースパスに over を書くと？", o=[["It is applied to the relocated target path instead", "代わりに移動先のターゲットパスに適用される"], ["It creates a duplicate prim at the source", "ソースに重複プリムが作られる"], ["It cancels the relocate for that prim", "そのプリムの relocate が取り消される"], ["It is ignored, and USD reports an invalid opinion", "無視され、不正なオピニオンとして報告される"]], a=3, x="以後はターゲットに書く。"),
        dict(d="Composition", en="Which can be relocated?", ja="relocate できるのは？", o=[["A prim and everything beneath it", "プリムとその下すべて"], ["A single attribute of a prim", "プリムの属性1つ"], ["A relationship and its targets", "リレーションシップとターゲット"], ["A whole layer of the stage", "ステージのレイヤー1つ"]], a=0, x="Only prim paths participate."),
        dict(d="Pipeline Development", en="A vendor asset has a child named lamp_grp_v2_FINAL. Your pipeline requires the name geometry, and other shows use the asset as-is. Best approach?", ja="ベンダーアセットの子が lamp_grp_v2_FINAL。規則では geometry、他のショーはそのまま使う。最善策は？", o=[["Edit the vendor asset to rename it", "ベンダーのアセットを編集して改名する"], ["Relocate it to geometry in your own layer", "自分のレイヤーで relocate する"], ["Deactivate it and rebuild a copy named geometry", "非アクティブにし、geometry という名のコピーを作り直す"], ["Wrap it in a variant named geometry", "geometry という名のバリアントで包む"]], a=1, x="ソースを壊さず、他の利用者にも影響しない。"),
        dict(d="Debugging and Troubleshooting", en="In usdview, how can you confirm that a prim's name comes from a relocate?", ja="usdview でプリム名が relocate 由来だと確かめるには？", o=[["The Meta Data tab shows kind = relocated on the prim", "Meta Data タブにプリムの kind = relocated が出る"], ["Toggling Abstract Prims reveals the original name", "Abstract Prims を切り替えると元の名前が出る"], ["The Composition tab shows the reference and the relocate", "Composition タブでリファレンスと relocate を確認する"], ["Only the Python Interpreter can reveal this", "Python インタープリターでしか分からない"]], a=2, x="演習 step 5。"),
    ],
    summary=[
        "relocates＝合成で来たプリムを、ソースを変えずに改名・移動・除去（LIVERPS の E）",
        "レイヤーメタデータに <code>{ &lt;src&gt;: &lt;dst&gt; }</code>、Python は <code>layer.relocates</code>",
        "空パス <code>&lt;&gt;</code> は合成時の除去（非アクティブとは別）",
        "ローカル定義のソースはエラーなしで消える",
        "元のパスのオピニオンは無視され警告。以後はターゲットに書く",
    ],
    new_terms="再配置（Relocate）／親の付け替え（Reparent）／空パス（Empty path）",
    next="<p>第5部の10章目。次は第5部の総まとめ <b>5-11 LIVERPS の強さの順序</b>です。</p>",
)
