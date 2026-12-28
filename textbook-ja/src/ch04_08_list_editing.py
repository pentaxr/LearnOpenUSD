"""4-8 リスト編集（List Editing）"""

BODY = r"""
<h3>「リスト」とは何のことか</h3>
<p>USD の値の多くは、<code>size = 2</code> のように<b>1つだけ</b>です。ところが、次のように<b>値が何個も並ぶ</b>欄があります。この章でいう「リスト」は、こうした欄のことです。</p>
<ul>
<li>プリムの <code>references</code>（参照しているファイルの一覧）</li>
<li>リレーションシップのターゲット（マテリアルを使うメッシュの一覧など）</li>
<li><code>apiSchemas</code>（プリムに付けた API スキーマの一覧）</li>
</ul>

<h3>何に困っていたのか：「一番強い値が勝つ」ではうまくいかない</h3>
<p>3-2 で見たとおり、ふつうの値は<b>一番強いレイヤーの値がまるごと勝ち</b>、弱い値は隠れます。リストにも同じ決まりを当てはめるとどうなるでしょう。</p>
<p>アセットのレイヤーが、箱のグループに <code>[/A, /B]</code> を入れていたとします。ショットのレイヤーで「/C も足したい」と思って <code>[/C]</code> と書くと、強いショットの値がまるごと勝ち、結果は <code>[/C]</code> だけになります。アセットが入れた /A と /B は消えてしまいます（実行確認済み）。足したいだけなのに、<b>アセット側の中身をすべて書き写さないと足せない</b>のでは、アセットが後で項目を増やしたときに追いつけません。</p>

<h3>「編集」とは：値ではなく操作を書く</h3>
<p>そこで、リストの欄では各レイヤーが<b>完成したリストではなく「操作」</b>を書けるようになっています。「先頭に /C を足す（prepend）」「末尾に足す（append）」「/B を消す（delete）」のような指示です。USD はこれらを<b>弱いレイヤーから強いレイヤーの順に</b>適用して、最終的なリストを作ります。これがリスト編集（List Editing）です。</p>
<div class="code"><div class="hd out">流れ（usd-core で実行確認済み）</div><pre><code>弱い層（アセット）:  rel members = [&lt;/A&gt;, &lt;/B&gt;]     ← 元のリスト
強い層（ショット）:  prepend rel members = &lt;/C&gt;     ← 「先頭に /C を足す」という操作
結果:               [/C, /A, /B]                     ← アセットの項目は残る</code></pre></div>
<p>これまで何度も書いてきた <code>prepend references = ...</code> の <code>prepend</code> も、この操作の1つです。</p>

<h3>なぜリストだけ別の章になっているのか</h3>
<p>ほかの値はすべて「一番強い値が勝つ」の1つの決まりで説明できますが、リストだけは<b>複数のレイヤーの意見を足し引きして混ぜる</b>という別の決まりで動くからです。しかも合成アークの一覧（references や inherits）もリストなので、この決まりを知らないと「自分が足したリファレンスがなぜ弱いのか」「消したはずの項目がなぜ残るのか」が説明できません。そのため、独立した章で扱います。</p>

<p>リスト編集される主なフィールド：</p>
<ul>
<li>合成アーク：<code>references</code>・<code>payload</code>・<code>inherits</code>・<code>specializes</code>・<code>variantSets</code></li>
<li><code>apiSchemas</code>（適用された API スキーマの一覧）</li>
<li>リレーションシップのターゲット、属性のコネクション</li>
</ul>
<div class="box warn"><span class="lbl">例外</span><code>subLayers</code> は見た目に反して<b>リスト編集されない</b>（下で詳しく）。</div>

<h3>操作</h3>
<table>
<tr><th>操作</th><th>usda</th><th>効果</th></tr>
<tr><td><b>Prepend</b></td><td><code>prepend rel m = ...</code></td><td>合成後のリストの<b>前</b>に足す</td></tr>
<tr><td><b>Append</b></td><td><code>append rel m = ...</code></td><td><b>後ろ</b>に足す</td></tr>
<tr><td><b>Delete</b></td><td><code>delete rel m = ...</code></td><td>弱いレイヤーが入れた項目を消す</td></tr>
<tr><td><b>明示（リセット）</b></td><td><code>rel m = [...]</code>（キーワードなし）</td><td>弱い側を全部捨てて、このリストだけにする</td></tr>
<tr><td>Reorder（非推奨）</td><td><code>reorder rel m = ...</code></td><td>足し引きせず相対順序だけ制約</td></tr>
</table>
<p><code>add</code> もまだ読めますが新規には使いません。公式の用語集はリスト編集を prepend・append・remove（delete）・reset の4つとしています。</p>

<h3>Prepend と Append はサンドイッチ</h3>
<figure class="diagram">
<svg viewBox="0 0 340 120" role="img" aria-label="prepend と append のサンドイッチ">
 <g font-size="12" text-anchor="middle">
  <text x="170" y="18" fill="#5b6475" font-size="11">weak: [A, B, C]　strong: prepend D / append E</text>
  <rect x="20" y="30" width="56" height="34" rx="6" fill="#e7f5ff" stroke="#1c7ed6" stroke-width="2"/><text x="48" y="52" fill="#1d2330" font-weight="700">D</text>
  <rect x="82" y="30" width="56" height="34" rx="6" fill="#f8f9fa" stroke="#adb5bd"/><text x="110" y="52" fill="#1d2330">A</text>
  <rect x="144" y="30" width="56" height="34" rx="6" fill="#f8f9fa" stroke="#adb5bd"/><text x="172" y="52" fill="#1d2330">B</text>
  <rect x="206" y="30" width="56" height="34" rx="6" fill="#f8f9fa" stroke="#adb5bd"/><text x="234" y="52" fill="#1d2330">C</text>
  <rect x="268" y="30" width="56" height="34" rx="6" fill="#fff4e6" stroke="#e8590c" stroke-width="2"/><text x="296" y="52" fill="#1d2330" font-weight="700">E</text>
  <text x="48" y="84" fill="#1c7ed6" font-size="10.5">最強のアーク</text>
  <text x="296" y="84" fill="#e8590c" font-size="10.5">最弱のアーク</text>
  <text x="170" y="108" fill="#1d2330" font-size="11">合成アークでは リストの順序 ＝ 強さの順序</text>
 </g>
</svg>
<figcaption>図1　強いレイヤーの append は、強いレイヤーが書いても「最弱のアーク」になる</figcaption>
</figure>
<div class="box warn"><span class="lbl">ひっかけの元</span>合成アークでは<b>先頭のアークが最強</b>。強いレイヤーから <code>append</code> したリファレンスはそのプリムで<b>最も弱い</b>アークになる。「なぜ自分のリファレンスが勝たない？」の典型的な原因。</div>

<h3>Delete は下にしか届かない</h3>
<ul>
<li><code>delete</code> は<b>弱いレイヤー</b>が入れた項目だけを消す。上には届かない：強いレイヤーが同じ項目を prepend し直せば存在する</li>
<li>照合は<b>値全体</b>。リファレンスならアセットパス・プリムパス・<b>そのリファレンスに書いたレイヤーオフセット</b>（<code>(offset = 10)</code> など）がすべて一致する必要がある。パスは書いたレイヤー基準で解決してから比べるので、<code>@./B.usda@</code> と1階層下の <code>@../B.usda@</code> も同じファイルなら一致する。オフセットが違うと一致せず、<b>エラーも警告も出ないまま</b>何も消えない（サブレイヤーに付けたオフセットは照合に関係しない。実行確認済み）</li>
</ul>

<h3>明示リストはリセットであってロックではない</h3>
<ul>
<li>キーワードなしの形は、弱いオピニオンを<b>すべて捨てる</b>（下のレイヤーを聞かない）</li>
<li>ただし止めるのは<b>弱い側だけ</b>。もっと強いレイヤーの prepend・append・delete は普通に効く</li>
<li>空の明示リストは <code>references = None</code> と書き出される（<code>[]</code> と書いても None に戻る）</li>
</ul>

<h3>Reorder（非推奨）は「先頭へ移動」ではない</h3>
<p>既存の項目を並べ替えるだけで、足しも消しもしません（リストにない名前は警告なしで無視）。保証するのは<b>名前を挙げた項目の相対順序</b>だけで、隣の項目は一緒に引きずられます。基本リスト [A, B, C, D] に対して：</p>
<table>
<tr><th>reorder</th><th>結果</th><th>理由</th></tr>
<tr><td>[C, A]</td><td>[C, D, A, B]</td><td>C を A の前に。D も C と一緒に前へ</td></tr>
<tr><td>[C, B]</td><td>[A, C, D, B]</td><td>C を B の前に。B が後ろへ</td></tr>
<tr><td>[B, D]</td><td>[A, B, C, D]</td><td><b>何もしない</b>（すでに B は D の前）</td></tr>
</table>
<p>複数のレイヤーの reorder は弱い順に<b>積み重なり</b>、消された項目を復活させることもできません。</p>

<h3>subLayers は例外</h3>
<ul>
<li>型は文字列のただのベクターでリスト操作ではない。<code>prepend subLayers = [...]</code> は<b>パースエラー</b>でファイルが開けない</li>
<li>強いレイヤーは弱いレイヤーが入れた<b>リファレンスは消せる</b>が、<b>サブレイヤーは消せない</b>（<code>delete subLayers</code> は書けない）</li>
<li>不要なサブレイヤーは、その記述を持つレイヤーを直すか、<b>ミュート</b>する（ミュートはステージの状態でファイルとして配れない）</li>
<li><code>layer.subLayerPaths</code> は Python のリストのようで違う：ない項目の <code>remove()</code> は<b>無言で何もしない</b>、<code>index()</code> は例外でなく <b>-1</b></li>
</ul>
"""

HELP = '''
from pxr import Usd, Sdf

def build_stack():
    """ルートに強い・弱いの2サブレイヤーを持つステージ"""
    weak = Sdf.Layer.CreateAnonymous("weak.usda")
    strong = Sdf.Layer.CreateAnonymous("strong.usda")
    root = Sdf.Layer.CreateAnonymous("root.usda")
    root.subLayerPaths[:] = [strong.identifier, weak.identifier]  # 先頭が強い
    return Usd.Stage.Open(root), weak, strong

def members(stage):
    return stage.DefinePrim("/World/Set").CreateRelationship("members")

def composed(stage):
    return [str(p) for p in members(stage).GetTargets()]

def weak_abc(stage, weak, items=("/A", "/B", "/C")):
    with Usd.EditContext(stage, weak):
        for path in items:
            members(stage).AddTarget(path)
'''

CH = dict(
    id="4-8", part=4, title="リスト編集", title_en="List Editing",
    domains=["comp", "dbg", "pipe"],
    sources=[("List Editing", "beyond-basics/list-editing.html")],
    learn=[
        "リスト編集（List Editing）＝リストの値を弱い順から操作で合成する",
        "prepend / append / delete / 明示（リセット）、reorder は非推奨",
        "合成アークではリストの順序＝強さ。強いレイヤーの append は最弱のアーク",
        "Clear・Remove・Set([]) の3つの「消す」の違い",
        "subLayers はリスト編集されない例外",
    ],
    body=BODY,
    examples=[
        dict(title="例1：レイヤーをまたいだ prepend と append", run=True, py=HELP + '''
stage, weak, strong = build_stack()
weak_abc(stage, weak)
with Usd.EditContext(stage, strong):
    members(stage).AddTarget("/D", Usd.ListPositionBackOfPrependList)  # 既定
    members(stage).AddTarget("/E", Usd.ListPositionBackOfAppendList)
print(strong.ExportToString())
print("composed:", composed(stage))
''', usda_title="strong.usda", usda='''
#usda 1.0

over "World"
{
    over "Set"
    {
        # 弱い側の前に入る
        prepend rel members = </D>
        # 弱い側の後ろに入る
        append rel members = </E>
    }
}
'''),
        dict(title="例2：3つの「消す」", run=True, py=HELP + '''
# 1. delete：弱い側の1項目を消す
stage, weak, strong = build_stack(); weak_abc(stage, weak)
with Usd.EditContext(stage, strong):
    members(stage).RemoveTarget("/B")
print("RemoveTarget('/B')     ->", composed(stage))

# 2. 明示：弱い側を全部捨てる
stage, weak, strong = build_stack(); weak_abc(stage, weak)
with Usd.EditContext(stage, strong):
    members(stage).SetTargets(["/X", "/Y"])
print("SetTargets(['/X','/Y']) ->", composed(stage))

# 3. clear：このレイヤーの自分のオピニオンだけを消す
stage, weak, strong = build_stack(); weak_abc(stage, weak)
with Usd.EditContext(stage, strong):
    members(stage).ClearTargets(removeSpec=False)
print("ClearTargets()          ->", composed(stage))

# リファレンスでも同じ（補足）：SetReferences([]) は None と書かれる
stage, weak, strong = build_stack()
prim = stage.DefinePrim("/P")
with Usd.EditContext(stage, strong):
    prim.GetReferences().SetReferences([])
print(strong.ExportToString().split("over")[1].strip())
'''),
        dict(title="例3：reorder は「先頭へ移動」ではない", run=True, py=HELP + '''
for order in (["/C", "/A"], ["/C", "/B"], ["/B", "/D"]):
    stage, weak, strong = build_stack()
    weak_abc(stage, weak, ("/A", "/B", "/C", "/D"))
    with Usd.EditContext(stage, strong):
        members(stage)
    # Usd レベルの API はないので Sdf のスペックで書く
    strong.GetRelationshipAtPath("/World/Set.members").targetPathList.orderedItems = order
    print(f"reorder {order} -> {composed(stage)}")

# subLayerPaths は Python のリストと違う（補足）
layer = Sdf.Layer.CreateAnonymous()
print("index of missing:", layer.subLayerPaths.index("nope"))
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>authored</th><th>弱い側への効果</th></tr>
<tr><td><code>AddReference(...)</code> / <code>AddTarget</code></td><td>prepend（既定 BackOfPrependList）</td><td>前に足す</td></tr>
<tr><td><code>AddReference(..., position=Usd.ListPositionBackOfAppendList)</code></td><td>append</td><td>後ろに足す（最弱のアーク）</td></tr>
<tr><td><code>ClearReferences()</code></td><td>何も書かない（このレイヤーの分を消す）</td><td>弱い側が<b>戻ってくる</b></td></tr>
<tr><td><code>RemoveReference(...)</code></td><td><code>delete references</code></td><td>その項目を<b>ブロック</b></td></tr>
<tr><td><code>SetReferences([])</code></td><td><code>references = None</code></td><td><b>全部</b>ブロック</td></tr>
<tr><td><code>prim.GetMetadata("references")</code></td><td colspan="2">Sdf.ReferenceListOp を読む（Usd.References に getter はない）</td></tr>
</table></div>
<p class="small">位置は Usd.ListPositionFrontOfPrependList / BackOfPrependList（既定）/ FrontOfAppendList / BackOfAppendList の4つ。リファレンスとペイロードでは、パスの次の引数は <code>layerOffset</code> なので、位置は必ず <code>position=</code> のキーワードで渡す（位置引数で渡すとエラー）。</p></div>""",
    widgets=[
        dict(kind="raw", title="🧪 リスト編集シミュレーター", desc="弱いレイヤーは [A, B, C]。強いレイヤーの操作を選ぶと、合成後のリストが変わります（先頭＝最強）。",
             html="""<div class="chips" id="leM"><button type="button" data-v="pre">prepend D</button><button type="button" data-v="app">append E</button><button type="button" data-v="del">delete B</button><button type="button" data-v="exp">明示 [X, Y]</button><button type="button" data-v="clr">Clear</button><button type="button" data-v="dup">prepend C</button></div>
<div id="leL" style="display:flex;gap:6px;flex-wrap:wrap;margin:10px 0"></div><pre class="code"><code id="leU"></code></pre><div class="log" id="leO"></div>""",
             js="""{let m='pre';const L=document.getElementById('leL'),U=document.getElementById('leU'),O=document.getElementById('leO');
const R={pre:[['D','A','B','C'],'prepend rel members = </D>','D は弱い側の<b>前</b>へ。アークなら最強'],
app:[['A','B','C','E'],'append rel members = </E>','E は<b>後ろ</b>へ。アークなら強いレイヤーが書いても<b>最弱</b>'],
del:[['A','C'],'delete rel members = </B>','弱い側の B を<b>ブロック</b>（RemoveTarget / RemoveReference）'],
exp:[['X','Y'],'rel members = [</X>, </Y>]','弱い側を<b>全部捨てる</b>（SetTargets）。ただしさらに強い層の編集は効く'],
clr:[['A','B','C'],'（何も書かない）','このレイヤーの自分のオピニオンを消すだけ→弱い側が<b>そのまま見える</b>（ClearTargets / ClearReferences）'],
dup:[['C','A','B'],'prepend rel members = </C>','既にある C を prepend すると<b>先頭に移る</b>（重複はしない・補足）']};
const d=()=>{document.querySelectorAll('#leM button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===m));const r=R[m];
L.innerHTML=r[0].map((x,i)=>'<span style="padding:6px 12px;border-radius:8px;border:2px solid '+(['A','B','C'].includes(x)?'#adb5bd':'#1c7ed6')+';font-weight:700">'+x+(i===0?' ★':'')+'</span>').join('');U.textContent=r[1];O.innerHTML=r[2]};
document.getElementById('leM').addEventListener('click',e=>{const b=e.target.closest('button');if(b){m=b.dataset.v;d()}});d();}"""),
    ],
    cards=[
        ["List Editing", "リスト編集", "リストの値を操作の積み重ねで合成するしくみ。"],
        ["List op", "リスト操作（list op）", "prepend / append / delete / explicit を持つ値。"],
        ["prepend", "prepend", "前に足す。AddReference の既定。"],
        ["append", "append", "後ろに足す。アークなら最弱。"],
        ["delete", "delete", "弱いレイヤーの項目を消す。上には届かない。"],
        ["Explicit list", "明示リスト（リセット）", "キーワードなし。弱い側を全部捨てる。ロックではない。"],
        ["reorder", "reorder（非推奨）", "相対順序の制約。先頭へ移動ではない。"],
        ["UsdListPosition", "Usd.ListPosition", "Front/BackOfPrependList、Front/BackOfAppendList。"],
    ],
    traps=[
        ("Add は prepend", "AddReference / AddTarget の既定は BackOfPrependList → prepend が書かれる。"),
        ("append は最弱のアーク", "強いレイヤーの append でも、合成アークのリストでは最後＝最弱。"),
        ("Clear ≠ Remove ≠ Set([])", "Clear は弱い側が戻る、Remove は1項目ブロック、Set([]) は全部ブロック。"),
        ("delete は値全体で照合", "リファレンスに書いたオフセットが違うと一致せず、エラーなしで消えない。"),
        ("明示はロックではない", "さらに強いレイヤーの prepend/append/delete は効く。"),
        ("subLayers はリスト編集されない", "prepend subLayers はパースエラー。delete もできない→ミュートか元のレイヤーを編集。"),
        ("position はキーワードで", "AddReference の第3引数は layerOffset。"),
    ],
    quiz=[
        dict(d="Composition", en="A weak layer has references [A, B]. A stronger layer authors 'append references = @C.usda@'. Which reference is the strongest arc on the prim?", ja="弱い側 [A, B]、強い側が append C。そのプリムで最強のリファレンスは？", o=[["C", ""], ["A", ""], ["B", ""], ["They are equally strong", "同じ"]], a=1, x="合成結果 [A, B, C]。リストの先頭が最強なので A。C は最弱。"),
        dict(d="Composition", en="Which field is NOT list-edited?", ja="リスト編集されないフィールドは？", o=[["subLayers", ""], ["references", ""], ["apiSchemas", ""], ["relationship targets", "リレーションシップのターゲット"]], a=0, x="subLayers は文字列のベクター。"),
        dict(d="Pipeline Development", en="What list op does prim.GetReferences().AddReference('a.usda') author by default?", ja="AddReference('a.usda') が既定で書く操作は？", o=[["append", ""], ["explicit", ""], ["prepend", ""], ["add", ""]], a=2, x="既定は BackOfPrependList。"),
        dict(d="Debugging and Troubleshooting", en="In a strong layer you call ClearReferences(), expecting the weak layer's reference to disappear, but it is still there. Why?", ja="強い側で ClearReferences() したのに弱い側のリファレンスが残る。なぜ？", o=[["ClearReferences is broken for sublayered layers", "サブレイヤー構成では ClearReferences が壊れている"], ["References can never be removed once authored", "一度書いたリファレンスは消せない"], ["The edit needs Save() before it can affect composition", "合成に反映するには先に Save() が必要"], ["Clear erases only this layer's opinion, not weaker ones", "Clear はこのレイヤーの分だけ消し、弱い層は残る"]], a=3, x="3つの「消す」の違い。"),
        dict(d="Composition", en="A strong layer authors an explicit list 'rel members = [</X>]'. An even stronger layer prepends </Z>. What is the result?", ja="強い側が明示 [X]、さらに強い側が prepend Z。結果は？", o=[["[X, Z, X]", ""], ["[Z, X]", ""], ["[Z, Z, X]", ""], ["[X, Z]", ""]], a=1, x="明示はリセットであってロックではない。"),
        dict(d="Debugging and Troubleshooting", en="A 'delete references' in a stronger layer does not remove a weaker reference with layerOffset (offset=10). Most likely cause?", ja="強い側の delete references が、offset=10 付きの弱いリファレンスを消さない。原因は？", o=[["delete never applies to reference lists", "delete はリファレンスには効かない"], ["delete only works on payload lists", "delete はペイロードにしか効かない"], ["The deleted item must match, offset included", "削除する値はオフセットまで一致が必要"], ["The sublayer order blocks the delete from applying", "サブレイヤーの順序が削除の適用を妨げる"]], a=2, x="A delete whose layer offset differs will silently fail to match."),
        dict(d="Composition", en="Base list [A, B, C, D]. What is the result of 'reorder [B, D]'?", ja="[A,B,C,D] に reorder [B, D]。結果は？", o=[["[B, D, A, C]", ""], ["[D, B, A, C]", ""], ["[B, A, C, D]", ""], ["[A, B, C, D]", ""]], a=3, x="reorder は相対順序の制約。すでに B は D の前。"),
        dict(d="Content Aggregation", en="A weaker layer sublayers an unwanted layer. How can a stronger layer remove it?", ja="弱いレイヤーが不要なレイヤーをサブレイヤーしている。強いレイヤーから消すには？", o=[["It cannot; fix the owning layer or mute it", "できない。持ち主を直すかミュートする"], ["Author delete subLayers = [...] in it", "delete subLayers = [...] を書く"], ["Prepend a None entry to the root's subLayers", "ルートの subLayers に None を prepend する"], ["Author reorder subLayers to drop it", "reorder subLayers で外す"]], a=0, x="delete subLayers は書けない（パースエラー）。"),
        dict(d="Pipeline Development", en="Which call correctly appends a reference to the back of the append list?", ja="append リストの最後にリファレンスを足す正しい呼び出しは？", o=[["AddReference('b.usda', '/X', Usd.ListPositionBackOfAppendList)", ""], ["AppendReference('b.usda', '/X', Usd.ListPositionBackOfAppendList)", ""], ["AddReference('b.usda', '/X', append=True, back=True, list='append')", ""], ["AddReference('b.usda', '/X', position=Usd.ListPositionBackOfAppendList)", ""]], a=3, x="第3引数は layerOffset なので位置引数ではエラー（実行確認済み：ArgumentError）。"),
        dict(d="Data Modeling", en="How is an explicit empty reference list serialized in usda?", ja="空の明示リファレンスリストは usda でどう書かれる？", o=[["references = []", ""], ["references = None", ""], ["delete references", ""], ["It is not written", "書かれない"]], a=1, x="[] と書いても None に戻る。"),
    ],
    summary=[
        "リストの値は操作を弱い順から適用して合成（最強が勝つだけではない）",
        "prepend / append / delete / 明示リセット。reorder は非推奨の相対順序制約",
        "アークではリスト順＝強さ。強いレイヤーの append は最弱のアーク",
        "Clear（弱い側が戻る）・Remove（1つブロック）・Set([])（全部ブロック）",
        "subLayers はリスト編集されない→持ち主を直すかミュート",
    ],
    new_terms="リスト操作（List op）／明示リスト（Explicit list）",
    next="<p>第4部の8章目。次は <b>4-9 アクティブ／非アクティブなプリム（Active and Inactive Prims）</b>です。</p>",
)
