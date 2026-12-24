"""5-11 LIVERPS の強さの順序（What Is LIVERPS? / Tracing Through LIVERPS）"""

BODY = r"""
<h3>この章で振り返ること</h3>
<p>第5部では、サブレイヤー・リファレンス・ペイロード・バリアント・inherits・specializes・relocates を1つずつ見てきました。実際のシーンでは、これらが同時に、しかも何段にも入れ子になって使われます。すると「この値はどこから来たのか」「なぜ自分の書いた値が効かないのか」が分からなくなります。そのときの答えを出す手順が LIVERPS です。この章では、強さの順序をもう一度まとめ、入れ子になったときの並び方を1つの例で確かめます。</p>

<h3>LIVERPS とは</h3>
<p>この部で見てきた合成アークは、強さの順序（strength ordering）のルールに従います。それを頭文字で表したのが <b class="k">LIVERPS</b>（「リバー・ピーズ」と発音）です。<b>ローカル（Local）</b>のオピニオンが最も強く、<b>specializes</b> が最も弱い。LIVERPS は、レイヤーのデータをステージへ合成する操作すべてを、<b>適用される順</b>に並べたものです。</p>

<div class="liverps" style="display:flex;gap:4px;flex-wrap:wrap;margin:10px 0">
<span class="chip" style="background:#1c7ed6;color:#fff">L Local</span><span class="chip" style="background:#4263eb;color:#fff">I Inherits</span><span class="chip" style="background:#7048e8;color:#fff">V VariantSets</span><span class="chip" style="background:#ae3ec9;color:#fff">E rElocates</span><span class="chip" style="background:#d6336c;color:#fff">R References</span><span class="chip" style="background:#e8590c;color:#fff">P Payloads</span><span class="chip" style="background:#868e96;color:#fff">S Specializes</span>
</div>
<p class="small">左ほど強い。</p>

<h3>なぜ強さの順序が要るのか</h3>
<p>OpenUSD では、複数の<b>レイヤースタック</b>とそのオピニオンが合成されて、最終的なステージができます。どのオピニオンが勝つかを決めるために、強さの順序が必要です。</p>

<h3>レイヤースタック（Layer Stack）とローカル</h3>
<ul>
<li><b>レイヤースタック</b>：あるレイヤー自身（最初で最強）と、そのサブレイヤーを再帰的に集めた順序つきの集合。内部リファレンス・内部ペイロード・バリアントセット・inherits・specializes といった<b>ローカルな合成アーク</b>も含む</li>
<li>複数のレイヤースタックは、<b>リファレンスとペイロード</b>で合成される</li>
<li><b>ローカルなオピニオン</b>：ほかの合成操作を介さず、レイヤーかその（再帰的な）サブレイヤーに直接書かれたもの。サブレイヤーがあれば、ルートとサブレイヤーの両方の直接のオピニオンが「ローカル」</li>
<li>同じレイヤースタックでは<b>ルートレイヤーが最強</b>、次にサブレイヤーの順</li>
<li>サブレイヤーのサブレイヤーは<b>深さ優先（depth-first）</b>で集める。sublayer1 が sublayer2 より上なら、sublayer1 の子（1A, 1B）は sublayer2 より強い</li>
<li>リファレンスやペイロードなどの合成操作は、個々のレイヤーではなく<b>レイヤースタックの文脈</b>で考える</li>
</ul>

<figure class="diagram">
<svg viewBox="0 0 340 150" role="img" aria-label="深さ優先のサブレイヤー順">
 <g font-size="11">
  <rect x="120" y="6" width="100" height="26" rx="6" fill="#e7f5ff" stroke="#1c7ed6"/><text x="170" y="23" text-anchor="middle" fill="#1d2330">root ①</text>
  <rect x="40" y="52" width="110" height="26" rx="6" fill="#fff" stroke="#adb5bd"/><text x="95" y="69" text-anchor="middle" fill="#1d2330">sublayer1 ②</text>
  <rect x="190" y="52" width="110" height="26" rx="6" fill="#fff" stroke="#adb5bd"/><text x="245" y="69" text-anchor="middle" fill="#1d2330">sublayer2 ⑤</text>
  <rect x="6" y="104" width="100" height="26" rx="6" fill="#fff" stroke="#adb5bd"/><text x="56" y="121" text-anchor="middle" fill="#1d2330">sublayer1A ③</text>
  <rect x="112" y="104" width="100" height="26" rx="6" fill="#fff" stroke="#adb5bd"/><text x="162" y="121" text-anchor="middle" fill="#1d2330">sublayer1B ④</text>
  <path d="M150 32 L95 52 M190 32 L245 52 M80 78 L56 104 M110 78 L162 104" stroke="#adb5bd"/>
  <text x="256" y="121" text-anchor="middle" fill="#5b6475" font-size="10">①が最強…⑤が最弱</text>
 </g>
</svg>
<figcaption>図1　サブレイヤーは深さ優先で強さ順に並ぶ</figcaption>
</figure>

<h3>全体の流れ：入れ子になったレイヤースタックを1つの例で通す</h3>
<p>3-2 では、1つのプリムに6つの道から意見が届く例を見ました。実際のシーンでは、参照した先のファイルも、それ自身のサブレイヤーやバリアントを持っています。そこで、椅子の <code>height</code> を4か所に書いた例で、再帰（入れ子）の意味を確かめます。</p>
<ul>
<li><b>ショット側のレイヤースタック</b>：<code>shot.usda</code>（ルート）に 1.0、そのサブレイヤー <code>shot_light.usda</code> に 2.0。<code>/World/Chair</code> は asset.usda をリファレンスしている</li>
<li><b>アセット側のレイヤースタック</b>：<code>asset.usda</code> のバリアント <code>size = "tall"</code> の中に 4.0、asset.usda のサブレイヤー <code>asset_mtl.usda</code> に直接 3.0</li>
</ul>
<div class="code"><div class="hd out">GetPropertyStack() の結果（usd-core で実行確認済み）</div><pre><code>shot.usda        /World/Chair.height           1.0  ← ショットの L（ルート）
shot_light.usda  /World/Chair.height           2.0  ← ショットの L（サブレイヤー）
asset_mtl.usda   /Chair.height                 3.0  ← リファレンス先の L
asset.usda       /Chair{size=tall}.height      4.0  ← リファレンス先の V</code></pre></div>
<p>USD はこう並べています。</p>
<ol>
<li>まずショット側のレイヤースタックで LIVERPS を当てはめる。L はルート → サブレイヤーの順。次に来るのは R（リファレンス）なので、ここで<b>アセット側のスタック全体</b>がまとめて入る</li>
<li>アセット側のスタックの中でも、<b>もう一度 LIVERPS を当てはめる</b>。だから、アセットのサブレイヤーに直接書いた 3.0（L）が、同じアセットのバリアントの 4.0（V）より上に来る</li>
</ol>
<p>注目点は、<code>asset_mtl.usda</code> がアセットのバリアントより強いことです。「バリアントはリファレンスより強い」と覚えていると逆に思えますが、比べているのは<b>同じアセットの中の</b> L と V だからです。ショットから見れば、どちらも R の道で来た意見です。</p>

<h3>なぜ再帰的に適用するのか</h3>
<p class="small muted">理由は原典に書かれていないので、以下は本書の補足です。</p>
<p>アセットを作る人は、自分のファイルを開いたとき、自分のレイヤースタックの中で LIVERPS どおりに見えるようにアセットを組み立てます。ショットに持ち込んだとたんにアセットの中の順番が変わると、アセット担当が確かめた見た目が崩れます。<b>中身の順番はそのまま、外側から丸ごと1つの道（R や P）として扱う</b>から、アセットは単体で正しく作れて、どこに持ち込んでも同じに見えます。上書きしたい側は、外側の強い道（L など）から書き足せばよいわけです。</p>

<h3>LIVERPS が答える問い</h3>
<p>「ステージ上のあるプリムについて、それを表す<b>プリムスタック（Prim Stack）</b>をどう作るか？そのプロパティの<b>プロパティスタック（Property Stack）</b>をどう作るか？」です。レイヤースタックの中でオピニオンを並べるとき：</p>
<ol>
<li>ローカル（最強）</li><li>inherits</li><li>variant sets</li><li>relocates</li><li>references</li><li>payloads</li><li>specializes（最弱）</li>
</ol>
<p>そして LIVERPS は<b>各合成の文脈（レイヤースタック）の中で再帰的に</b>適用されます。参照先のレイヤースタックの中でも、また LIVERPS で並べるということです。</p>

<h3>LIVERPS をたどる（原典の動画のポイント）</h3>
<ul>
<li><b>単一レイヤー</b>：プリムスペックもプロパティスペックも1つなので自明</li>
<li><b>サブレイヤー</b>：workstreamA.usd は workstreamB.usd より<b>後ろ（弱い）</b>なのに勝つことがある。ルートや他のサブレイヤーにオピニオンがなく、A だけがローカルなオピニオンを持っているから</li>
<li><b>リファレンスでつながる2つのレイヤースタック</b>、<b>さらに入れ子のレイヤースタック</b>：各スタックの中で LIVERPS を再帰的に当てはめる</li>
<li>これは<b>1つのプロパティ</b>の話。数千プリム×数十プロパティ×さまざまなアークの組み合わせになると、合成のデバッグがどれほど複雑になるか想像できるはず</li>
</ul>
<div class="box tip"><span class="lbl">補足：デバッグの道具</span><code>attr.GetPropertyStack()</code> で強い順のスペックを、<code>prim.GetPrimStack()</code> でプリムスペックを、usdview の <b>Layer Stack</b> / <b>Composition</b> タブで同じ情報を見られます（3-2 も参照）。</div>
"""

CH = dict(
    id="5-11", part=5, title="LIVERPS の強さの順序", title_en="LIVERPS Strength Ordering",
    domains=["comp", "dbg"],
    sources=[("LIVERPS Strength Ordering", "creating-composition-arcs/strength-ordering/index.html"), ("What Is LIVERPS?", "creating-composition-arcs/strength-ordering/what-is-liverps.html"), ("Tracing Through LIVERPS", "creating-composition-arcs/strength-ordering/tracing-through-liverps.html")],
    learn=[
        "LIVERPS の各文字と、強い順の並び",
        "レイヤースタックの定義と「ローカル」の意味",
        "サブレイヤーは深さ優先で集める",
        "LIVERPS はレイヤースタックごとに再帰的に適用される",
        "プロパティスタックで実際の順序を確かめる",
    ],
    body=BODY,
    examples=[
        dict(title="補足：6種類のアークを1つのプリムに重ねる（sprvil の再現）", run=True, py='''
from pxr import Usd, Sdf

def asset(name, val):
    l = Sdf.Layer.CreateNew(name)
    l.ImportFromString(f"""#usda 1.0
(
    defaultPrim = "Ball"
)
def "Ball"
{{
    custom string winner = "{val}"
}}
""")
    l.Save()
asset("ball_r.usda", "R reference")
asset("ball_p.usda", "P payload")

root = Sdf.Layer.CreateNew("sprvil.usda")
root.ImportFromString("""#usda 1.0
def "World"
{
    def "Ball" (
        prepend inherits = </_inh>
        prepend specializes = </_spec>
        prepend references = @./ball_r.usda@
        prepend payload = @./ball_p.usda@
        variants = {
            string v = "a"
        }
        prepend variantSets = "v"
    )
    {
        custom string winner = "L local"
        variantSet "v" = {
            "a" {
                custom string winner = "V variant"
            }
        }
    }
}
class "_inh"
{
    custom string winner = "I inherits"
}
class "_spec"
{
    custom string winner = "S specializes"
}
""")
root.Save()

stage = Usd.Stage.Open("sprvil.usda")
attr = stage.GetPrimAtPath("/World/Ball").GetAttribute("winner")
print("resolved:", attr.Get())
print("property stack (strong -> weak):")
for spec in attr.GetPropertyStack():
    print(" ", spec.default, "|", spec.layer.GetDisplayName(), spec.path)
''', usda_title="sprvil.usda（抜粋）", usda='''
def "Ball" (
    prepend inherits = </_inh>        # I
    prepend specializes = </_spec>    # S（最弱）
    prepend references = @./ball_r.usda@   # R
    prepend payload = @./ball_p.usda@      # P
    variants = {
        string v = "a"                # V の選択
    }
    prepend variantSets = "v"
)
{
    # L：ローカルのオピニオンが最強
    custom string winner = "L local"
}
'''),
        dict(title="補足：サブレイヤーの深さ優先と「弱くても唯一なら勝つ」", run=True, py='''
from pxr import Usd, Sdf

def layer(name, subs=(), radius=None):
    l = Sdf.Layer.CreateNew(name)
    l.subLayerPaths = list(subs)
    if radius is not None:
        spec = Sdf.CreatePrimInLayer(l, "/Sphere")
        spec.specifier = Sdf.SpecifierOver
        Sdf.AttributeSpec(spec, "radius", Sdf.ValueTypeNames.Double).default = radius
    l.Save()
    return l

layer("sublayer1A.usda"); layer("sublayer1B.usda")
layer("sublayer1.usda", ["./sublayer1A.usda", "./sublayer1B.usda"])
layer("sublayer2.usda", radius=5.0)          # 一番弱いが、唯一のオピニオン
root = layer("root.usda", ["./sublayer1.usda", "./sublayer2.usda"])

stage = Usd.Stage.Open(root)
print([l.GetDisplayName() for l in stage.GetLayerStack(includeSessionLayers=False)])
print("radius:", stage.GetPrimAtPath("/Sphere").GetAttribute("radius").Get())
'''),
        dict(title="補足：2つのレイヤースタック（ルートのローカルが参照先に勝つ）", run=True, py='''
from pxr import Usd, Sdf

shapes = Sdf.Layer.CreateNew("shapes_library.usda")
shapes.ImportFromString("""#usda 1.0
(
    defaultPrim = "Sphere"
)
def Sphere "Sphere" (
    prepend inherits = </_shape>
)
{
    double radius = 1
}
class "_shape"
{
    double radius = 9
}
""")
shapes.Save()

stage = Usd.Stage.CreateNew("root_layer.usda")
s = stage.DefinePrim("/World/Sphere")
s.GetReferences().AddReference("./shapes_library.usda")
attr = s.GetAttribute("radius")
print("before:", attr.Get())          # 参照先スタックの中で L(1) > I(9)
attr.Set(2.0)                          # ルートのスタックでローカルに書く
print("after: ", attr.Get())
for spec in attr.GetPropertyStack():
    print(" ", spec.default, "|", spec.layer.GetDisplayName(), spec.path)
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>attr.GetPropertyStack()</code></td><td>強い順のプロパティスペック</td></tr>
<tr><td><code>prim.GetPrimStack()</code></td><td>強い順のプリムスペック</td></tr>
<tr><td><code>stage.GetLayerStack()</code></td><td>ルートのレイヤースタック（深さ優先）</td></tr>
<tr><td><code>prim.GetPrimIndex()</code></td><td>合成ノードの木（Pcp）</td></tr>
<tr><td><code>attr.GetResolveInfo().GetSource()</code></td><td>値の出どころ（4-2 参照）</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="sorter", title="🧩 LIVERPS を並べ替える", desc="強い順（上が最強）に並べ替えてください。",
             items=[["L Local", "ローカル（最強）"], ["I Inherits", "継承"], ["V VariantSets", "バリアントセット"], ["E rElocates", "再配置"], ["R References", "リファレンス"], ["P Payloads", "ペイロード"], ["S Specializes", "特殊化（最弱）"]], top="最強", bottom="最弱", ok="正解！ L > I > V > E > R > P > S"),
        dict(kind="raw", title="🏆 どれが勝つ？", desc="オピニオンを持つアークを ON/OFF すると、勝つ値が変わります（1つのレイヤースタック内）。",
             html="""<div class="chips" id="lvC"></div><div class="log" id="lvO"></div>""",
             js="""{const A=[['L','Local'],['I','Inherits'],['V','VariantSets'],['E','rElocates'],['R','References'],['P','Payloads'],['S','Specializes']];const on={L:false,I:true,V:false,E:false,R:true,P:true,S:true};const C=document.getElementById('lvC'),O=document.getElementById('lvO');
const d=()=>{C.innerHTML=A.map(a=>'<button type="button" data-v="'+a[0]+'" aria-pressed="'+on[a[0]]+'">'+a[0]+' '+a[1]+'</button>').join('');const w=A.find(a=>on[a[0]]);
O.innerHTML=w?'勝つのは <b>'+w[0]+'（'+w[1]+'）</b> のオピニオン。<br><span class="small">ON のうち最も左（強い）もの。'+(w[0]==='E'?'※E は値ではなく名前空間の付け替えだが、順序の位置として表示':'')+'</span>':'どれもオピニオンなし → スキーマのフォールバック値'};
C.addEventListener('click',e=>{const b=e.target.closest('button');if(b){on[b.dataset.v]=!on[b.dataset.v];d()}});d();}"""),
    ],
    cards=[
        ["LIVERPS", "LIVERPS（リバー・ピーズ）", "Local, Inherits, VariantSets, rElocates, References, Payloads, Specializes の強い順。"],
        ["Layer Stack", "レイヤースタック", "レイヤー自身＋再帰的サブレイヤー（＋ローカルな合成アーク）。"],
        ["Local opinion", "ローカルなオピニオン", "ほかの合成操作を介さず直接書かれたオピニオン。"],
        ["Depth-first", "深さ優先", "サブレイヤーのサブレイヤーを集める順序。"],
        ["Prim Stack", "プリムスタック", "1つのプリムを表す、強い順のプリムスペック。"],
        ["Property Stack", "プロパティスタック", "1つのプロパティの、強い順のプロパティスペック。"],
    ],
    traps=[
        ("E は V と R の間", "LIVRPS の旧称と混同しない。L I V E R P S。"),
        ("弱いサブレイヤーでも勝つ", "強いレイヤーにオピニオンがなければ、弱いレイヤーの唯一のオピニオンが勝つ。"),
        ("深さ優先", "sublayer1 の子（1A,1B）は sublayer2 より強い。"),
        ("再帰的", "参照先のレイヤースタックの中でも LIVERPS。参照先内のローカル（L）も、参照元から見れば R 経由。"),
        ("合成はレイヤースタック単位", "リファレンスやペイロードは個々のレイヤーではなくレイヤースタックの文脈で考える。"),
    ],
    quiz=[
        dict(d="Composition", en="Which is the correct LIVERPS order from strongest to weakest?", ja="LIVERPS の強い順として正しいのは？", o=[["Local, Inherits, VariantSets, Relocates, References, Payloads, Specializes", ""], ["Local, Inherits, VariantSets, References, Relocates, Payloads, Specializes", ""], ["Local, VariantSets, Inherits, Relocates, References, Payloads, Specializes", ""], ["Specializes, Payloads, References, Relocates, VariantSets, Inherits, Local", ""]], a=0, x="L I V E R P S。"),
        dict(d="Composition", en="What is a layer stack?", ja="レイヤースタックとは？", o=[["Every layer that is currently loaded into memory", "今メモリに読み込まれているすべてのレイヤー"], ["Every file brought in through references", "リファレンスで持ち込まれた全ファイル"], ["A layer plus all its sublayers, in strength order", "自身と全サブレイヤーを強さ順に並べたもの"], ["Just the session layer and the root layer", "セッションレイヤーとルートレイヤーだけ"]], a=2, x="原典 What is Layer Stack?"),
        dict(d="Composition", en="Root sublayers [sublayer1, sublayer2]; sublayer1 sublayers [sublayer1A, sublayer1B]. Which is stronger: sublayer1B or sublayer2?", ja="root の subLayers [1, 2]、1 の subLayers [1A, 1B]。1B と 2 はどちらが強い？", o=[["sublayer2", ""], ["sublayer1B", ""], ["Equal", "同じ"], ["Depends on file size", "ファイルサイズ次第"]], a=1, x="深さ優先。"),
        dict(d="Composition", en="workstreamA.usd is a weaker sublayer than workstreamB.usd, yet its value wins. Why?", ja="workstreamA は B より弱いのに値が勝つ。なぜ？", o=[["A was saved more recently than B", "A のほうが新しく保存されたから"], ["Sublayer order is reversed in a stack", "スタックではサブレイヤーの順が逆だから"], ["A is the root layer of the stage", "A がステージのルートレイヤーだから"], ["Only A has an opinion for that property", "そのプロパティの値を持つのが A だけだから"]], a=3, x="Tracing Through LIVERPS の sublayer の例。"),
        dict(d="Composition", en="Within a single layer stack, which arc's opinions are ordered immediately after inherits?", ja="1つのレイヤースタック内で、inherits の直後に並ぶのは？", o=[["References", ""], ["VariantSets", ""], ["Relocates", ""], ["Payloads", ""]], a=1, x="L I V…"),
        dict(d="Composition", en="How are multiple layer stacks composed together?", ja="複数のレイヤースタックは何で合成される？", o=[["References and payloads", "リファレンスとペイロード"], ["Sublayers in one stack", "1つのスタックのサブレイヤー"], ["Variant set selections", "バリアントセットの選択"], ["Relocates on each prim", "各プリムの relocates"]], a=0, x="原典 What is Layer Stack?"),
        dict(d="Debugging and Troubleshooting", en="Which API lists a property's specs from strongest to weakest to diagnose which opinion wins?", ja="どのオピニオンが勝つか調べるため、プロパティのスペックを強い順に列挙する API は？", o=[["attr.GetConnections()", ""], ["stage.Traverse()", ""], ["attr.GetPropertyStack()", ""], ["layer.ExportToString()", ""]], a=2, x="補足・実行確認済み。"),
        dict(d="Composition", en="A referenced asset authors radius = 1 locally and inherits a class with radius = 9. The referencing root layer authors radius = 2 on the prim. What is the resolved radius?", ja="参照先でローカル radius=1、継承クラスは 9。参照元ルートでプリムに 2。結果は？", o=[["1", ""], ["9", ""], ["Error", "エラー"], ["2", ""]], a=3, x="ルートスタックのローカルが最強。参照先の中だけなら L(1) > I(9)。"),
        dict(d="Composition", en="What does it mean that LIVERPS is applied recursively?", ja="LIVERPS が再帰的に適用されるとは？", o=[["The order applies inside every layer stack", "各レイヤースタックの中で同じ順序が使われる"], ["It runs several times on every single frame", "毎フレーム何度も実行される"], ["Only the root layer stack is ordered by it", "ルートのレイヤースタックだけが順序づけされる"], ["Sublayers are ignored after the first pass", "最初の処理の後はサブレイヤーが無視される"]], a=0, x="applies recursively within each composition context."),
        dict(d="Composition", en="Which component of LIVERPS includes opinions from all sublayers of sublayers?", ja="サブレイヤーのサブレイヤーのオピニオンは LIVERPS のどこに含まれる？", o=[["R (References)", ""], ["L (Local)", ""], ["S (Specializes)", ""], ["E (Relocates)", ""]], a=1, x="同じレイヤースタックなのでローカル。"),
    ],
    summary=[
        "LIVERPS：Local > Inherits > VariantSets > rElocates > References > Payloads > Specializes",
        "レイヤースタック＝レイヤー自身（最強）＋再帰的サブレイヤー（深さ優先）",
        "同じスタックの直接のオピニオンは全部ローカル（L）",
        "複数スタックはリファレンス・ペイロードで合成、LIVERPS は各スタックで再帰的に適用",
        "<code>GetPropertyStack()</code> / <code>GetPrimStack()</code> で順序を確かめる",
    ],
    new_terms="深さ優先（Depth-first）／プリムスタック（Prim Stack）／プロパティスタック（Property Stack）",
    next="<p>第5部（合成アークを作る）はここまで。次は第6部 <b>6-1 アセット構造の原則</b>です。合成アークを組み合わせて、再利用しやすいアセットを設計します。</p>",
)
