"""4-11 ステージの走査（Stage Traversal）"""

BODY = r"""
<h3>何のためにあるのか</h3>
<p>「シーンの全メッシュを数える」「全ライトの強さを2倍にする」のような処理では、ステージのプリムを順にたどる必要があります。ただし、非アクティブなプリム、ロードしていないペイロードの中身、設計図（class）まで全部たどると、無駄が多く、結果も意図と違ってしまいます。USD の走査には、<b>どのプリムを訪れるかの条件（述語）</b>と、途中で枝を切る方法が用意されています。</p>

<h3>ステージの走査とは</h3>
<p>ステージの走査（Stage Traversal）は、シーンデータを問い合わせたり編集したりするために、ステージのシーングラフをたどる処理です。子プリムを順に見る、親にさかのぼる、階層をたどって目的のプリムを探す、などを行います。</p>

<h3>しくみ</h3>
<ul>
<li>走査は <b><code>Usd.PrimRange</code></b> で行う。<code>Usd.Stage.Traverse</code> も PrimRange を返す。PrimRange は「どこからどこまで歩くか」を表し、<code>for</code> で回すと<b>イテレーター</b>（iterator）が「次のプリム」を1つずつ渡してくれる。イテレーターは、今どこまで進んだかを覚えている<b>しおり</b>のようなもの（Python の一般用語。詳しくは章末の質疑応答コラム）</li>
<li>違い：<code>PrimRange</code> は<b>開始プリムを引数</b>に取り、<code>Stage.Traverse</code> は<b>疑似ルート</b>から始める。疑似ルート（pseudo-root）はパス <code>/</code> が指す、ステージのすべてのプリムの親になる見えない入れ物（1-2 で学習）。usda ファイルには書かれず、<code>Traverse()</code> の結果にも疑似ルート自身は出てこない（実行確認済み）</li>
<li>プリムを1つずつ<b class="k">深さ優先（depth-first）</b>で歩く（下で説明）。不要な枝は<b>述語</b>や <code>PruneChildren</code> で飛ばして最適化できる</li>
</ul>
<h3>深さ優先とは：1本の枝を下まで行ってから、隣へ</h3>
<p>階層をたどる順番には大きく2通りあります。<b>深さ優先</b>は、ある子に入ったら、その子孫を<b>いちばん下まで見終えてから</b>次の兄弟へ進む順番です。フォルダーを1つ開いたら、中身を全部見てから隣のフォルダーへ移るのと同じです。もう1つの<b>幅優先（breadth-first）</b>は、同じ深さのものを先に全部見てから1段下へ進む順番です（幅優先は比較のための補足。USD の走査は深さ優先）。</p>
<div class="code"><div class="hd out">この章の例のステージで（usd-core で実行確認済み）</div><pre><code>World
├ Box
│ ├ Geometry ─ Cube
│ └ Materials ─ BoxMat
└ Environment ─ SkyLight

深さ優先（Traverse の順）:
World → Box → Geometry → Cube → Materials → BoxMat → Environment → SkyLight
         └──── Box の子孫を全部見終えてから ────┘  → 隣の Environment へ

幅優先なら（補足）:
World → Box → Environment → Geometry → Materials → SkyLight → Cube → BoxMat</code></pre></div>
<p>深さ優先だと、<b>親は必ず子より先</b>に、そして<b>1つの枝の中身はひとかたまり</b>で出てきます。だから「この枝はいらない」と分かった時点で <code>PruneChildren</code> でまとめて飛ばせます。また、メモリーに覚えておくのは「今いる枝」だけで済みます（理由は補足）。</p>
<table>
<tr><th>モード</th><th>動き</th></tr>
<tr><td>Default</td><td>子プリムを順に訪れる</td></tr>
<tr><td>PreAndPostVisit</td><td>各プリムを<b>2回</b>訪れる：入るとき（pre）と、子の階層から「出る」とき（post）</td></tr>
</table>
<h4>Pre と Post：「入るとき」と「出るとき」</h4>
<p>深さ優先で歩くと、どのプリムにも「そこに<b>入る</b>瞬間」と、その子孫を全部見終えて「そこから<b>出る</b>瞬間」があります。ふつうの走査（Default）は入るときだけ知らせます。<code>PreAndPostVisit</code> は出るときにも、もう一度同じプリムを返します。そのとき <code>it.IsPostVisit()</code> が True になるので、入りか出かを見分けられます。</p>
<div class="code"><div class="hd out">Box から PreAndPostVisit（usd-core で実行確認済み）</div><pre><code>pre  Box
  pre  Geometry
    pre  Cube   post Cube       ← 子がないので入ってすぐ出る
  post Geometry                 ← Cube を見終えたので出る
  pre  Materials
    pre  BoxMat post BoxMat
  post Materials
post Box                        ← Box の子孫を全部見終えた</code></pre></div>
<p><b>何に使うのか</b>（使い道の例は補足）：</p>
<ul>
<li><b>Pre（入るとき）</b>：親から子へ受け渡すものに向く。たとえば親の変換を先に計算して子に渡す、親が非表示なら子孫ごと飛ばす（Prune）、インデントを1段深くする。</li>
<li><b>Post（出るとき）</b>：子の結果が全部そろってから親で行う処理に向く。たとえば子孫のバウンディングボックスや頂点数を合計して親に書く、インデントを1段戻す、「この枝の処理が終わった」と記録する。</li>
</ul>
<h4>なぜ同じプリムを2回訪れる必要があるのか</h4>
<p>1回だけ（入るときだけ）だと困るのは、<b>「子孫を全部見終えた」瞬間が分からない</b>ことです。たとえば「Box の下にプリムが何個あるか」を数えたいとします。Box に入った時点では、子孫はまだ1つも見ていないので答えが出ません。その後 Cube や BoxMat が順に出てきますが、ふつうの走査では「Box の中はここで終わり」という合図がなく、次に Environment が来て初めて「たぶん終わった」と推測するしかありません。</p>
<p>PreAndPostVisit なら、<b>入るとき（pre）に「数え始め」、出るとき（post）に「数え終わり」</b>ができます。始めと終わりが対になっているので、カッコの <code>(</code> と <code>)</code> のように、どこからどこまでがその枝かがはっきりします。</p>
<div class="code"><div class="hd py">pre で用意し、post で締める（usd-core で実行確認済み）</div><pre><code>stack = []                       # 今いる枝の「カウンター」を積む
it = iter(Usd.PrimRange.PreAndPostVisit(stage.GetPrimAtPath(&quot;/World&quot;)))
for prim in it:
    if not it.IsPostVisit():     # pre：入るとき → この枝用のカウンターを用意
        stack.append(0)
    else:                        # post：出るとき → 子孫を数え終えた
        n = stack.pop()
        print(prim.GetName(), &quot;の子孫:&quot;, n)
        if stack:
            stack[-1] += n + 1   # 親のカウンターに「自分＋子孫」を足す</code></pre></div>
<div class="code"><div class="hd out">出力</div><pre><code>Cube の子孫: 0
Geometry の子孫: 1
BoxMat の子孫: 0
Materials の子孫: 1
Box の子孫: 4
SkyLight の子孫: 0
Environment の子孫: 1
World の子孫: 7</code></pre></div>
<p>このように「入るときに準備し、出るときに片付ける・集計する」処理には両方が必要です。ほかにも、入るときに字下げを深くして出るときに戻す、入るときに親の設定を覚えて出るときに元に戻す、といった処理があります（例は補足）。再帰関数で書くなら「子を呼ぶ前」と「呼んだ後」にあたる2か所を、ループ1本で書けるのが PreAndPostVisit です。</p>

<h3>述語（predicate）</h3>
<table>
<tr><th>述語</th><th>条件</th><th>対応するメソッド</th></tr>
<tr><td><code>Usd.PrimIsActive</code></td><td>active メタデータが True</td><td>IsActive()</td></tr>
<tr><td><code>Usd.PrimIsLoaded</code></td><td>（祖先の）ペイロードがロード済み</td><td>IsLoaded()</td></tr>
<tr><td><code>Usd.PrimIsModel</code></td><td>kind が model のサブ kind</td><td>IsModel()</td></tr>
<tr><td><code>Usd.PrimIsGroup</code></td><td>kind が group</td><td>IsGroup()</td></tr>
<tr><td><code>Usd.PrimIsAbstract</code></td><td>指定子が class</td><td>IsAbstract()</td></tr>
<tr><td><code>Usd.PrimIsDefined</code></td><td>指定子が def</td><td>IsDefined()</td></tr>
</table>
<ul>
<li><code>Stage.Traverse()</code> は<b class="k">アクティブ・ロード済み・定義済み・非抽象</b>のプリムを深さ優先で返す（＝デフォルト述語）</li>
<li><code>Stage.TraverseAll()</code> は<b>すべて</b>のプリム</li>
</ul>
<div class="box warn"><span class="lbl">注意：ビット演算子で組み合わせる</span>述語は <code>&amp;</code>・<code>|</code>・<code>~</code> で組み合わせる。<code>and</code> / <code>or</code> / <code>not</code> は<b>意図どおりに動かない</b>。<br><code>Usd.PrimIsActive and Usd.PrimIsLoaded</code> は、Python の評価で単に後ろの <code>PrimIsLoaded</code> だけになる（補足）。</div>
<div class="box note"><span class="lbl">効率</span>大きなステージでは全体の Traverse より、特定のプリムの子（<code>GetAllChildren</code>）や <code>PrimRange(prim)</code> から始めるなど、訪れるプリムを減らすのが効率的。</div>
"""

SETUP = '''
from pxr import Usd, UsdGeom, UsdLux, UsdShade

stage = Usd.Stage.CreateNew("stage_traversal.usda")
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
    id="4-11", part=4, title="ステージの走査", title_en="Stage Traversal",
    domains=["pipe", "dbg", "vis"],
    sources=[("Stage Traversal", "beyond-basics/stage-traversal.html")],
    learn=[
        "走査は Usd.PrimRange（Stage.Traverse は疑似ルートから）",
        "深さ優先。Default と PreAndPostVisit の2モード",
        "述語 PrimIsActive / Loaded / Model / Group / Abstract / Defined",
        "述語はビット演算子 & | ~ で組み合わせる",
        "<code>PruneChildren</code> で枝を飛ばす",
    ],
    body=BODY,
    examples=[
        dict(title="例1・2：深さ優先の走査と型でのふるい分け", run=True, py=SETUP + '''
stage = Usd.Stage.Open("stage_traversal.usda")
for prim in stage.Traverse():          # 深さ優先
    print(prim.GetPath())

scopes = xforms = 0
for prim in stage.Traverse():
    if UsdGeom.Scope(prim):            # 型が合わなければ無効＝False
        scopes += 1
    elif UsdGeom.Xform(prim):
        xforms += 1
print("Scope:", scopes, "Xform:", xforms)
''', usda_title="stage_traversal.usda（構造）", usda='''
# Box の子孫が Environment より先に訪れられる
def Xform "World"
{
    def Xform "Box"
    {
        def Scope "Geometry"
        {
            def Cube "Cube" {}
        }
        def Scope "Materials"
        {
            def Material "BoxMat" {}
        }
    }
    def Scope "Environment"
    {
        def DistantLight "SkyLight" {}
    }
}
'''),
        dict(title="例3・4：子だけ／PrimRange／Prune／PreAndPostVisit", run=True, py=SETUP + '''
stage = Usd.Stage.Open("stage_traversal.usda")
print("children of default prim:", [str(c.GetPath()) for c in stage.GetDefaultPrim().GetAllChildren()])
print("PrimRange(/World/Box):", [str(p.GetPath()) for p in Usd.PrimRange(stage.GetPrimAtPath("/World/Box"))])

# PruneChildren は iter() で得たイテレーターに対して呼ぶ
it = iter(Usd.PrimRange.Stage(stage))
visited = []
for prim in it:
    visited.append(prim.GetName() or "/")
    if prim.GetName() == "Box":
        it.PruneChildren()             # Box の子を飛ばす
print("pruned:", visited)

# pre / post で2回訪れる
it = iter(Usd.PrimRange.PreAndPostVisit(stage.GetPrimAtPath("/World/Box/Geometry")))
print([("post " if it.IsPostVisit() else "pre ") + p.GetName() for p in it])
'''),
        dict(title="補足：述語の組み合わせと and の落とし穴", run=True, py=SETUP + '''
stage = Usd.Stage.Open("stage_traversal.usda")
stage.GetPrimAtPath("/World/Box").SetActive(False)
stage.CreateClassPrim("/_Template")

print("Traverse()   :", [str(p.GetPath()) for p in stage.Traverse()])
print("TraverseAll():", [str(p.GetPath()) for p in stage.TraverseAll()])
pred = Usd.PrimIsDefined & ~Usd.PrimIsActive
print("defined & ~active:", [str(p.GetPath()) for p in stage.TraverseAll() if pred(p)])
bad = Usd.PrimIsActive and Usd.PrimIsLoaded
print("'and' gives just the 2nd term:", bad is Usd.PrimIsLoaded)
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>stage.Traverse()</code></td><td>アクティブ・ロード済み・定義済み・非抽象を深さ優先</td></tr>
<tr><td><code>stage.TraverseAll()</code></td><td>すべてのプリム</td></tr>
<tr><td><code>Usd.PrimRange(prim, predicate=...)</code></td><td>指定プリムから、述語つき</td></tr>
<tr><td><code>Usd.PrimRange.Stage(stage)</code></td><td>ステージ全体の PrimRange</td></tr>
<tr><td><code>Usd.PrimRange.PreAndPostVisit(prim)</code> / <code>it.IsPostVisit()</code></td><td>pre/post 訪問</td></tr>
<tr><td><code>it = iter(range); it.PruneChildren()</code></td><td>今のプリムの子を飛ばす</td></tr>
<tr><td><code>prim.GetChildren()</code> / <code>GetAllChildren()</code></td><td>直下の子だけ</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="raw", title="🚶 走査の順番を見る", desc="モードと Prune を選ぶと、訪れる順番が番号で表示されます。",
             html="""<div class="chips" id="stM"><button type="button" data-v="def">Traverse()</button><button type="button" data-v="prune">Box で Prune</button><button type="button" data-v="pp">PreAndPostVisit</button></div><ol class="small" id="stL" style="padding-left:22px;margin:8px 0"></ol>""",
             js="""{const T=[['World',[['Box',[['Geometry',[['Cube',[]]]],['Materials',[['BoxMat',[]]]]]],['Environment',[['SkyLight',[]]]]]]];let m='def';const L=document.getElementById('stL');
const walk=(n,d,o)=>{for(const[nm,c]of n){o.push(['pre',nm,d]);if(!(m==='prune'&&nm==='Box'))walk(c,d+1,o);if(m==='pp')o.push(['post',nm,d])}return o};
const d=()=>{document.querySelectorAll('#stM button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===m));L.innerHTML=walk(T,0,[]).map(([k,n,dp])=>'<li style="margin-left:'+dp*10+'px">'+(m==='pp'?'<span class="pn">'+k+'</span> ':'')+n+'</li>').join('')};
document.getElementById('stM').addEventListener('click',e=>{const b=e.target.closest('button');if(b){m=b.dataset.v;d()}});d();}"""),
    ],
    cards=[
        ["Stage Traversal", "ステージの走査", "シーングラフをたどって問い合わせ・編集する。"],
        ["UsdPrimRange", "Usd.PrimRange", "走査のイテレーター。開始プリムを取る。"],
        ["Depth-first", "深さ優先", "子孫をたどり切ってから兄弟へ。"],
        ["PreAndPostVisit", "PreAndPostVisit", "入るときと出るときの2回訪れるモード。"],
        ["Predicate", "述語", "走査を事前にふるい分ける条件。& | ~ で組み合わせる。"],
        ["PruneChildren", "PruneChildren", "今のプリムの子孫を飛ばす。"],
        ["TraverseAll", "TraverseAll", "非アクティブや class も含め全部。"],
    ],
    traps=[
        ("Traverse の既定", "active・loaded・defined・non-abstract。class、over だけ、非アクティブ、未ロードは出ない。"),
        ("and / or は使えない", "述語の組み合わせは & | ~。and は後ろの項になるだけ。"),
        ("PruneChildren は iter() に", "for prim in range ではなく it = iter(range) に対して呼ぶ。"),
        ("Traverse と PrimRange の違い", "Traverse は疑似ルートから、PrimRange は任意の開始プリムから。"),
        ("深さ優先", "Box の子孫がすべて Environment より先。"),
    ],
    quiz=[
        dict(d="Pipeline Development", en="Which prims does Usd.Stage.Traverse() yield by default?", ja="Stage.Traverse() が既定で返すプリムは？", o=[["Every prim, including classes and overs", "class や over も含む全プリム"], ["Only prims whose kind is a model, plus their parents", "kind がモデルのプリムとその親だけ"], ["Active, loaded, defined, non-abstract prims", "アクティブ・ロード済み・定義済み・非抽象"], ["Only prims authored in the root layer", "ルートレイヤーに書かれたプリムだけ"]], a=2, x="TraverseAll はすべて。"),
        dict(d="Debugging and Troubleshooting", en="A developer writes predicate = Usd.PrimIsActive and Usd.PrimIsLoaded. What is wrong?", ja="predicate = Usd.PrimIsActive and Usd.PrimIsLoaded の問題は？", o=[["Nothing; the predicate works as written", "問題なし（そのまま動く）"], ["Usd.PrimIsLoaded does not exist in USD", "Usd.PrimIsLoaded は存在しない"], ["Predicates must be passed as strings", "述語は文字列で渡す必要がある"], ["Python 'and' does not combine them; use &", "Python の and では組めない。& を使う"]], a=3, x="Always combine traversal predicates with bitwise operators."),
        dict(d="Pipeline Development", en="What is the difference between Usd.PrimRange and Usd.Stage.Traverse?", ja="Usd.PrimRange と Stage.Traverse の違いは？", o=[["PrimRange walks breadth-first, Traverse depth-first", "PrimRange は幅優先、Traverse は深さ優先"], ["PrimRange takes a start prim; Traverse uses the root", "PrimRange は開始点を取り、Traverse は根から"], ["Traverse is much slower than PrimRange", "Traverse は PrimRange よりずっと遅い"], ["There is no difference between them", "両者に違いはなく、結果も順序も同じ"]], a=1, x="Traverse も PrimRange を返す。"),
        dict(d="Pipeline Development", en="How do you skip all descendants of the current prim during a traversal?", ja="走査中、今のプリムの子孫を飛ばすには？", o=[["Call PruneChildren() on the iterator", "イテレーターの PruneChildren() を呼ぶ"], ["Use break inside the for loop body", "for ループの中で break する"], ["Call prim.SetActive(False) first", "先に prim.SetActive(False) する"], ["Use continue inside the for loop", "for ループ内で continue する"]], a=0, x="You must use iter() to invoke iterator methods."),
        dict(d="Visualization", en="Which traversal mode visits each prim twice?", ja="各プリムを2回訪れるモードは？", o=[["Usd.PrimRange default mode", ""], ["Usd.Stage.TraverseAll mode", ""], ["Usd.PrimIsModel predicate filter", "Usd.PrimIsModel 述語フィルター"], ["Usd.PrimRange.PreAndPostVisit", ""]], a=3, x="入るとき（pre）と出るとき（post）。"),
        dict(d="Pipeline Development", en="Which predicate corresponds to prim.IsAbstract()?", ja="prim.IsAbstract() に対応する述語は？", o=[["Usd.PrimIsDefined", ""], ["Usd.PrimIsAbstract", ""], ["Usd.PrimIsGroup", ""], ["Usd.PrimIsActive", ""]], a=1, x="指定子が class。"),
        dict(d="Debugging and Troubleshooting", en="A class prim /_Template does not appear in stage.Traverse(). How can you see it?", ja="class の /_Template が Traverse() に出ない。見るには？", o=[["You cannot; class prims do not exist", "見られない（class は存在しない）"], ["Save the stage, then traverse it again", "保存してから走査し直す"], ["Use TraverseAll() or allow abstract prims", "TraverseAll() か抽象を許す述語を使う"], ["Call GetChildren() on the pseudo-root", "疑似ルートの GetChildren() を呼ぶ"]], a=2, x="既定の述語は非抽象のみ。"),
        dict(d="Pipeline Development", en="In which order does traversal visit prims?", ja="走査はどの順で訪れる？", o=[["Depth-first", "深さ優先"], ["Breadth-first", "幅優先"], ["Alphabetical across the stage", "全体でアルファベット順"], ["Random", "ランダム"]], a=0, x="Traversals operate by walking prim by prim in depth-first order."),
    ],
    summary=[
        "走査は Usd.PrimRange。Stage.Traverse は疑似ルートから",
        "深さ優先。PreAndPostVisit で pre/post の2回",
        "Traverse の既定＝active・loaded・defined・non-abstract。TraverseAll は全部",
        "述語は & | ~ で組み合わせる（and は不可）",
        "PruneChildren（iter() のイテレーターで）や開始プリムの指定で効率化",
    ],
    new_terms="深さ優先（Depth-first）／述語（Predicate）",
    next="<p>第4部の11章目。次は <b>4-12 Hydra</b> です。</p>",
)
