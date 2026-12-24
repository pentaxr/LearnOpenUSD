"""4-9 アクティブ／非アクティブなプリム（Active and Inactive Prims）"""

BODY = r"""
<h3>何のためにあるのか</h3>
<p>参照してきたアセットの一部を「このショットでは要らない」とき、アセットのファイルから消すと、ほかのショットでも消えてしまいます。非アクティブ化は、<b>自分のレイヤーに「ここから下は無いものとして扱って」と書くだけ</b>で、元のファイルを変えずにプリムを外す方法です。外したプリムとその子孫は合成も走査もされないので、シーンも軽くなります。もう一度 active に戻せば元どおりです。</p>

<h3>アクティブと非アクティブ</h3>
<p>USD のプリムは<b>既定ですべてアクティブ（active）</b>です。プリムを<b>非アクティブ（inactive）</b>にすることは、ステージからの<b class="k">非破壊的な削除</b>に相当します。プリムとその子孫を合成・処理の対象から一時的に外す（<b>剪定・prune</b>）ので、走査も効率的になります。</p>
<ul>
<li>アクティブなプリムとそのアクティブな子は、走査や処理で訪れられる</li>
<li><code>active</code> メタデータを <b>false</b> にすると、そのプリム自身が訪れられなくなり、<b>子孫は合成すらされない</b></li>
<li>シーン記述にはプリムが残っているので、再びアクティブにすれば戻る。これが<b>ステージからプリムを「消す」標準的な方法</b></li>
</ul>

<h3>非アクティブにしたときの効果</h3>
<ol>
<li>そのプリムは、<code>UsdPrimDefaultPredicate</code> で決まる<b>デフォルトのステージ走査から除外</b>される（4-11）</li>
<li>子孫のシーン記述は<b>すべて合成されない</b></li>
</ol>
<p>ただし、<b>より強いレイヤー</b>で <code>active = true</code> を書けば上書きでき、剪定したサブツリーを選んで復活させられます。</p>

<figure class="diagram">
<svg viewBox="0 0 340 150" role="img" aria-label="非アクティブなプリムと子孫">
 <g font-size="11.5">
  <rect x="10" y="10" width="90" height="26" rx="6" fill="#ebfbee" stroke="#76b900"/><text x="55" y="28" text-anchor="middle" fill="#1d2330">/World</text>
  <path d="M30 36 V58 H48 M30 58 V118 H48" stroke="#adb5bd" fill="none"/>
  <rect x="48" y="46" width="130" height="26" rx="6" fill="#f1f3f5" stroke="#868e96" stroke-dasharray="4 3"/><text x="113" y="64" text-anchor="middle" fill="#495057">Box  active = false</text>
  <path d="M68 72 V86 H86 M68 86 V100 H86" stroke="#ced4da" fill="none" stroke-dasharray="3 3"/>
  <text x="90" y="90" fill="#adb5bd">Geometry（合成されない）</text>
  <text x="90" y="104" fill="#adb5bd">Materials（合成されない）</text>
  <rect x="48" y="106" width="130" height="26" rx="6" fill="#ebfbee" stroke="#76b900"/><text x="113" y="124" text-anchor="middle" fill="#1d2330">Environment</text>
  <text x="270" y="50" text-anchor="middle" fill="#1d2330">Traverse()</text>
  <text x="270" y="68" text-anchor="middle" fill="#4e7a00">/World ✓</text>
  <text x="270" y="84" text-anchor="middle" fill="#e03131">/World/Box ✗</text>
  <text x="270" y="100" text-anchor="middle" fill="#e03131">子孫 ✗</text>
  <text x="270" y="116" text-anchor="middle" fill="#4e7a00">Environment ✓</text>
 </g>
</svg>
<figcaption>図1　非アクティブなプリムは走査から外れ、子孫は合成されない</figcaption>
</figure>
<div class="box note"><span class="lbl">補足（実行確認済み）</span>非アクティブなプリム自身は <code>GetPrimAtPath</code> で取得でき（IsValid は True、IsActive は False）、<code>TraverseAll()</code> では見えます。しかしその子は合成されないので、<code>GetPrimAtPath("/World/Box/Geometry")</code> は無効なプリムになります。</div>
"""

SETUP = '''
from pxr import Usd, UsdGeom, UsdLux, UsdShade

stage = Usd.Stage.CreateNew("active-inactive.usda")
world = UsdGeom.Xform.Define(stage, "/World")
stage.SetDefaultPrim(world.GetPrim())
UsdGeom.Xform.Define(stage, "/World/Box")
UsdGeom.Scope.Define(stage, "/World/Box/Geometry")
UsdGeom.Cube.Define(stage, "/World/Box/Geometry/Cube")
UsdGeom.Scope.Define(stage, "/World/Box/Materials")
UsdShade.Material.Define(stage, "/World/Box/Materials/BoxMat")
UsdGeom.Scope.Define(stage, "/World/Environment")
UsdLux.DistantLight.Define(stage, "/World/Environment/SkyLight")
stage.Save()
'''

CH = dict(
    id="4-9", part=4, title="アクティブ／非アクティブなプリム", title_en="Active and Inactive Prims",
    domains=["pipe", "dbg", "agg"],
    sources=[("Active and Inactive Prims", "beyond-basics/active-inactive-prims.html")],
    learn=[
        "プリムは既定でアクティブ。非アクティブ化＝非破壊的な削除",
        "非アクティブなプリムは走査から外れ、子孫は合成されない",
        "強いレイヤーの active = true で復活できる",
        "<code>SetActive(bool)</code> / <code>IsActive()</code>",
    ],
    body=BODY,
    examples=[
        dict(title="例1：Box を非アクティブにして走査を比べる", run=True, py=SETUP + '''
stage = Usd.Stage.Open("active-inactive.usda")
print("BEFORE:", [str(p.GetPath()) for p in stage.Traverse()])

box = stage.GetPrimAtPath("/World/Box")
box.SetActive(False)          # False で非アクティブ、True でアクティブ
print("AFTER :", [str(p.GetPath()) for p in stage.Traverse()])
print("box valid:", box.IsValid(), "IsActive:", box.IsActive())
print("child  :", stage.GetPrimAtPath("/World/Box/Geometry"))
''', usda_title="active-inactive.usda（抜粋）", usda='''
def Xform "World"
{
    def Xform "Box" (
        # 非破壊的な削除：データは残る
        active = false
    )
    {
        # 子孫は合成されない
        def Scope "Geometry"
        {
            def Cube "Cube"
            {
            }
        }
    }
}
'''),
        dict(title="例2：強いレイヤーで active = true に戻す（補足）", run=True, py=SETUP + '''
from pxr import Sdf

weak = Sdf.Layer.CreateNew("weak.usda")
strong = Sdf.Layer.CreateNew("strong.usda")
root = Sdf.Layer.CreateNew("shot.usda")
root.subLayerPaths = ["strong.usda", "weak.usda", "active-inactive.usda"]
stage = Usd.Stage.Open(root)

with Usd.EditContext(stage, weak):
    stage.GetPrimAtPath("/World/Box").SetActive(False)   # 弱い側で消す
print("weak only:", stage.GetPrimAtPath("/World/Box").IsActive())

with Usd.EditContext(stage, strong):
    stage.GetPrimAtPath("/World/Box").SetActive(True)    # 強い側で戻す
print("strong active=true:", stage.GetPrimAtPath("/World/Box").IsActive(),
      "| Cube back:", stage.GetPrimAtPath("/World/Box/Geometry/Cube").IsValid())
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>prim.SetActive(False)</code></td><td>active メタデータを false に（非アクティブ化）</td></tr>
<tr><td><code>prim.SetActive(True)</code></td><td>アクティブに（強いレイヤーで書けば復活）</td></tr>
<tr><td><code>prim.IsActive()</code></td><td>現在ステージでアクティブか</td></tr>
<tr><td><code>prim.ClearActive()</code></td><td>このレイヤーの active オピニオンを消す（補足）</td></tr>
<tr><td><code>stage.Traverse()</code> / <code>TraverseAll()</code></td><td>既定の述語／すべて（4-11）</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="raw", title="🌲 プリムを非アクティブにしてみる", desc="プリムをタップして active を切り替えます。非アクティブなプリムの子孫は合成されず、Traverse() の結果から消えます。",
             html="""<div id="aiT" class="tree"></div><div class="log" id="aiO"></div>""",
             js="""{const T=[['/World',0],['/World/Box',1],['/World/Box/Geometry',2],['/World/Box/Geometry/Cube',3],['/World/Box/Materials',2],['/World/Box/Materials/BoxMat',3],['/World/Environment',1],['/World/Environment/SkyLight',2]];
const off=new Set(['/World/Box']);const E=document.getElementById('aiT'),O=document.getElementById('aiO');
const anc=p=>[...off].some(a=>p!==a&&p.startsWith(a+'/'));
const d=()=>{E.innerHTML=T.map(([p,l])=>{const n=p.split('/').pop(),gone=anc(p),ia=off.has(p);return '<button type="button" data-p="'+p+'" style="display:block;margin:3px 0 3px '+(l*16)+'px;padding:5px 10px;border-radius:8px;border:1px '+(ia?'dashed #868e96':'solid #76b900')+';background:'+(gone?'transparent':ia?'#f1f3f5':'#ebfbee')+';color:'+(gone?'#adb5bd':'inherit')+';text-decoration:'+(gone?'line-through':'none')+'"'+(gone?' disabled':'')+'>'+n+(ia?' (inactive)':'')+'</button>'}).join('');
const tr=T.filter(([p])=>!off.has(p)&&!anc(p)).map(([p])=>p);O.innerHTML='<b>Traverse()</b>：'+tr.join(', ')};
E.addEventListener('click',e=>{const b=e.target.closest('button');if(!b||b.disabled)return;const p=b.dataset.p;off.has(p)?off.delete(p):off.add(p);d()});d();}"""),
    ],
    cards=[
        ["Active / Inactive", "アクティブ／非アクティブ", "active メタデータ。既定は true。"],
        ["Deactivate", "非アクティブ化", "非破壊的な削除。子孫は合成されない。"],
        ["Prune", "剪定", "サブツリーを合成・処理から外すこと。"],
        ["SetActive", "SetActive", "active メタデータを設定する。"],
        ["UsdPrimDefaultPredicate", "デフォルト述語", "既定の走査の条件。非アクティブは除外。"],
    ],
    traps=[
        ("非破壊", "シーン記述には残る。RemovePrim（スペック削除）とは違う。"),
        ("子孫は合成されない", "単に隠すのではなく、子孫は合成そのものから外れる。"),
        ("強いレイヤーで復活", "強いレイヤーの active = true で上書きできる。"),
        ("可視性（visibility）とは別", "非アクティブは合成から外す。invisible は描画しないだけで合成はされる（補足）。"),
    ],
    quiz=[
        dict(d="Pipeline Development", en="What is the recommended non-destructive way to remove a prim from a stage?", ja="ステージからプリムを非破壊的に取り除く推奨の方法は？", o=[["prim.SetActive(False)", ""], ["stage.RemovePrim(path)", ""], ["Set visibility to invisible", "visibility を invisible"], ["Rename the prim", "名前を変える"]], a=0, x="This is effectively the way to delete a prim from the stage."),
        dict(d="Composition", en="/World/Box is deactivated. What happens to /World/Box/Geometry?", ja="/World/Box を非アクティブにした。/World/Box/Geometry は？", o=[["It is still traversed as a normal prim", "通常のプリムとして走査される"], ["It becomes a class prim automatically", "自動で class プリムになる"], ["It is moved up to the root of the stage", "ステージのルートへ移動する"], ["Its scene description is not composed", "シーン記述が合成されない"]], a=3, x="All scene description for the deactivated prim's descendants will not be composed."),
        dict(d="Composition", en="A weak layer sets active = false on a prim and a stronger layer sets active = true. Is the prim active?", ja="弱い側が active=false、強い側が active=true。アクティブ？", o=[["No, an authored false always wins", "いいえ、書かれた false が常に勝つ"], ["Yes, the stronger opinion reactivates it", "はい、強いオピニオンで有効に戻る"], ["Only inside usdview, not in Python", "usdview の中だけ有効"], ["Neither; conflicting values raise an error", "どちらでもなくエラー"]], a=1, x="the inactive state can be overridden by stronger layer opinions."),
        dict(d="Debugging and Troubleshooting", en="After deactivating /World/Box, stage.GetPrimAtPath('/World/Box/Geometry') returns an invalid prim. Why?", ja="Box を非アクティブにしたら GetPrimAtPath('/World/Box/Geometry') が無効に。なぜ？", o=[["The layer file was deleted from disk", "レイヤーファイルが消された"], ["The path string has invalid syntax for a prim", "プリムのパス文字列の書式が誤っている"], ["Descendants of an inactive prim are not composed", "非アクティブなプリムの子孫は合成されない"], ["The prim needs Load() to be called first", "先に Load() を呼ぶ必要がある"]], a=2, x="補足（実行確認済み）。"),
        dict(d="Visualization", en="Why can deactivating prims improve performance?", ja="非アクティブ化で性能が上がる理由は？", o=[["It compresses the layers on disk", "ディスク上のレイヤーを圧縮する"], ["It enables GPU instancing of the prims", "プリムの GPU インスタンシングが有効になる"], ["It converts the layers to .usdc", "レイヤーを .usdc に変換する"], ["Pruned subtrees skip composition", "剪定したサブツリーが合成から外れる"]], a=3, x="which can make traversals more efficient."),
        dict(d="Data Modeling", en="How is deactivation stored in usda?", ja="非アクティブ化は usda でどう書かれる？", o=[["As prim metadata: active = false", "メタデータ active = false"], ["As an attribute visibility = 'invisible'", "visibility 属性を invisible"], ["By deleting the def", "def の行を消す"], ["As a relationship", "リレーションシップを外す"]], a=0, x="例1の usda 参照。"),
        dict(d="Pipeline Development", en="Which predicate determines whether inactive prims are skipped by default traversals?", ja="デフォルト走査で非アクティブを飛ばす条件を決める述語は？", o=[["UsdPrimAllPrimsPredicate", ""], ["UsdPrimIsModel", ""], ["UsdPrimDefaultPredicate", ""], ["UsdPrimIsLoaded only", ""]], a=2, x="4-11 で詳しく扱う。"),
    ],
    summary=[
        "プリムは既定でアクティブ。SetActive(False) は非破壊的な削除",
        "非アクティブなプリムは既定の走査から外れ、子孫は合成されない",
        "強いレイヤーの active = true で選択的に復活できる",
        "大きなシーンの複雑さと性能の管理に使う",
    ],
    new_terms="剪定（Prune）／デフォルト述語（Default predicate）",
    next="<p>第4部の9章目。次は <b>4-10 モデルの種類（Model Kinds）</b>です。</p>",
)
