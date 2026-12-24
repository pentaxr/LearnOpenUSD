"""8-4 アドホックなアークとブロードキャストによるリファインメント"""
import importlib.util
from pathlib import Path
_s = importlib.util.spec_from_file_location("_warehouse", Path(__file__).with_name("_warehouse.py"))
W = importlib.util.module_from_spec(_s); _s.loader.exec_module(W)

BODY = r"""
<h3>何をする章か</h3>
<p>8-3 の続きです。インスタンスの中身は個別に編集できませんが、「この棚の箱だけ」「全部の箱に同じラベルを」のように、<b>まとまりごと</b>に変えたいことはよくあります。この章では、インスタンスに合成アークを足す方法と、inherits / specializes で同じ変更を多くのインスタンスに一度に届ける方法（ブロードキャスト）を見ます。同じ変更を受けた箱どうしは、新しいプロトタイプを共有するので、インスタンシングの利点は残ります。</p>

<h3>④ アドホックなアークによるリファインメント（Ad hoc arcs refinement）</h3>
<p>ローカルレイヤースタックで、instanceable プリムに<b>新しい合成アーク</b>を追加できます。その追加アークの中で新しいオピニオンを持ち込めます。結果として、そのインスタンスと、<b>同じ新しいアークを共有するコピー</b>のための<b>新しいプロトタイプ</b>ができます。</p>
<ul>
<li>例：4本のロボットアームのうち1本に、別のポーズを持つ<b>内部リファレンス</b>を追加 → 3本は元のプロトタイプ、1本は新しいプロトタイプ</li>
<li>同じアークを適用するインスタンスが<b>多いほど</b>有利（同じポーズの腕が十数本など）</li>
<li>使うインスタンスが少ないなら、<b>非インスタンス化の方が簡単</b>で良いこともある。インスタンシングを何が何でも守る必要はない。USD にはインスタンシングなしでも性能を得る方法がたくさんある</li>
</ul>
<p>演習：<code>MiscDecals.usd</code> の <code>/_MixinOverrides/DamagedStamp</code> は、「Damaged」スタンプのメッシュとマテリアルを持ち込む<b>推測的な over（speculative over）</b>。2つの箱の instanceable プリムに、このパスへのリファレンスを追加すると、スタンプが付き、新しいプロトタイプが1つ増えて2つの箱で共有されます。</p>

<h3>⑤ ブロードキャストによるリファインメント（Broadcasted refinement）</h3>
<p><b>inherits</b> と <b>specializes</b> の特別な「ブロードキャスト」能力を使います（5-7〜5-9）。これらは下流でのリファインメントのために作られたアークで、継承／特殊化される名前空間に<b>どの下流のレイヤースタックからでも</b>新しいオピニオンを書け、そこをターゲットにするすべてのプリムが LIVERPS に従ってそれを受け取ります。<b>インスタンスにも効きます</b>。</p>
<ul>
<li>原典の図：WorkCell_02 の2本の腕だけが <code>/Warehouse/WorkCell_02/_shared/RobotArm</code> を inherit。そこに新しいポーズのオピニオンを書くと WorkCell_02 の腕だけに届き、WorkCell_01 は元のまま。受け取ったインスタンスは<b>新しいプロトタイプを共有</b></li>
<li>演習：BoxPallet_A01 の中の class <code>_PalletBox</code> は、そのパレットの<b>全部の箱の specializes のターゲット</b>。そこにスタンプへのリファレンスを1つ書くだけで、<b>パレットの全部の箱</b>に「Damaged」が付く</li>
<li>usdview のショートカット：<b>\</b> キーで包含するモデル（1つ上のモデル）を選択、ツリー上で <b>F</b> キーで選択をフレーム</li>
</ul>
<div class="scroll-x"><table>
<tr><th>原典の統計</th><th>Prims</th><th>Instances</th><th>Prototypes</th></tr>
<tr><td>Instancing</td><td>1711</td><td>1450</td><td>3</td></tr>
<tr><td>Ad-hoc Arc Refinement（2箱）</td><td>1741</td><td>1450</td><td>4</td></tr>
<tr><td>Broadcasted Refinement（パレットの全箱）</td><td>1747</td><td>1450</td><td>4</td></tr>
</table></div>
<p>1つのオピニオンで多くのインスタンスへ波及させられるので、<b>共通の specialize / inherit のターゲットを持つ</b>多数のインスタンスに同じ変更をしたいときに最も有効です。</p>

<h3>手法の選び方（まとめ）</h3>
<div class="scroll-x"><table>
<tr><th>手法</th><th>向いている場面</th><th>新プロトタイプ</th></tr>
<tr><td>非インスタンス化</td><td>1つだけ特別扱い</td><td>なし（インスタンス減）</td></tr>
<tr><td>階層的（primvar 等）</td><td>色・汚れ・位置・可視性の多様さ</td><td>なし</td></tr>
<tr><td>バリアント</td><td>確立したワークフローの状態（open/closed、allocated）</td><td>選択ごと</td></tr>
<tr><td>アドホックなアーク</td><td>想定外の変更を、多くのインスタンスで共有</td><td>アークの組ごと</td></tr>
<tr><td>ブロードキャスト</td><td>共通のターゲットを持つ一群へ一括で</td><td>受け取った一群で1つ</td></tr>
</table></div>
"""

CH = dict(
    id="8-4", part=8, title="アドホックなアークとブロードキャスト", title_en="Ad Hoc Arcs and Broadcasted Refinement",
    domains=["agg", "comp"],
    sources=[("Ad Hoc Arcs Refinement", "asset-modularity-instancing/refining-scenegraph-instances/scenegraph-ad-hoc-arcs-refinement.html"), ("Broadcasted Refinement", "asset-modularity-instancing/refining-scenegraph-instances/scenegraph-broadcasted-refinement.html")],
    learn=[
        "アドホックなアーク：instanceable プリムに新しいアークを足し、新しいプロトタイプを作る",
        "共有するインスタンスが少ないなら非インスタンス化の方が良いこともある",
        "ブロードキャスト：inherits / specializes のターゲットに書いて一群へ届ける",
        "5つのリファインメント手法の使い分け",
    ],
    body=BODY,
    examples=[
        dict(title="演習：2つの箱にアドホックなリファレンスを足す", run=True, setup=W.BUILD, py='''
instance_components(True)
stats("Instancing")
for path in (BOX, BOX2):
    box = stage.GetPrimAtPath(path)
    # 推測的な over を、instanceable プリムへの追加アークとして持ち込む
    box.GetReferences().AddReference("./MiscDecals.usda", "/_MixinOverrides/DamagedStamp")
stats("Ad-hoc arc refinement")
b1, b2 = stage.GetPrimAtPath(BOX), stage.GetPrimAtPath(BOX2)
print("same prototype:", b1.GetPrototype() == b2.GetPrototype(),
      "| has stamp:", b1.GetChild("SM_DamagedStamp").IsValid())
''', usda_title="MiscDecals.usda と追加アーク", usda='''
#usda 1.0
# 推測的な over：対象にスタンプを足すだけ
over "_MixinOverrides"
{
    over "DamagedStamp"
    {
        def Mesh "SM_DamagedStamp" { }
    }
}

# Scenario 側：instanceable プリムに追加
over "CubeBox_18" (
    prepend references = @./MiscDecals.usda@</_MixinOverrides/DamagedStamp>
)
{
}
'''),
        dict(title="演習：パレットの class にブロードキャストする", run=True, setup=W.BUILD, py='''
instance_components(True)
stats("Instancing")
pallet = "/World/Warehouse/Rack_BoxPallet_01/BoxPallet_03"
cls = stage.OverridePrim(pallet + "/_PalletBox")     # 全部の箱の specializes のターゲット
cls.GetReferences().AddReference("./MiscDecals.usda", "/_MixinOverrides/DamagedStamp")
stats("Broadcasted refinement")

def stamped(p):
    return sum(1 for b in stage.GetPrimAtPath(p).GetChildren()
               if b.GetName().startswith("CubeBox") and b.GetChild("SM_DamagedStamp").IsValid())
print("stamped boxes on BoxPallet_03:", stamped(pallet))
print("stamped boxes on BoxPallet_02:", stamped(pallet.replace("_03", "_02")))
''', usda_title="BoxPallet.usda の仕組み（抜粋）", usda='''
def Xform "BoxPallet" (
    kind = "assembly"
)
{
    # カプセル化された class：パレットごとに付け替えられる
    class "_PalletBox" { }

    def Xform "CubeBox_01" (
        prepend references = @./CubeBox.usda@
        # 全部の箱がこの class を specializes
        prepend specializes = </BoxPallet/_PalletBox>
    )
    {
    }
}
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>prim.GetReferences().AddReference(asset, primPath)</code></td><td>アドホックなアーク（推測的な over を持ち込む）</td></tr>
<tr><td><code>stage.OverridePrim(classPath)</code></td><td>ブロードキャスト先の名前空間に書く</td></tr>
<tr><td><code>prim.GetPrototype()</code></td><td>どのプロトタイプを共有しているか</td></tr>
<tr><td><code>prim.GetSpecializes().AddSpecialize(path)</code></td><td>ターゲットを用意する（アセット側）</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="raw", title="🧭 どのリファインメントを使う？", desc="要望を選ぶと、おすすめの手法を表示します。",
             html="""<div class="chips" id="rfQ"><button type="button" data-v="0">1つの箱だけデカールを消したい</button><button type="button" data-v="1">箱ごとに汚れ具合を変えたい</button><button type="button" data-v="2">出荷準備の箱にラベル（定番の状態）</button><button type="button" data-v="3">想定外の「Damaged」を十数個の箱に</button><button type="button" data-v="4">あるパレットの箱を全部「Damaged」に</button></div><div class="log" id="rfA"></div>""",
             js="""{const R=[['非インスタンス化','1つだけなら最も簡単。インスタンシングを守ること自体が目的ではない'],['階層的リファインメント（primvar）','プロトタイプもプリム数も増えない最軽量の手段'],['バリアントセット','アセットに状態を用意しておけば、選択で新プロトタイプを共有。スケールする'],['アドホックなアーク','同じ追加アークを共有するインスタンスが多いほど有利'],['ブロードキャスト（specializes の class）','共通のターゲットに1つ書けば一群に届く']];
const O=document.getElementById('rfA');document.getElementById('rfQ').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;document.querySelectorAll('#rfQ button').forEach(x=>x.setAttribute('aria-pressed',x===b));const r=R[+b.dataset.v];O.innerHTML='おすすめ：<b>'+r[0]+'</b><br>'+r[1]});}"""),
    ],
    cards=[
        ["Ad hoc arcs refinement", "アドホックなアークによるリファインメント", "instanceable プリムに新しいアークを足し、新プロトタイプを作る。"],
        ["Broadcasted refinement", "ブロードキャストによるリファインメント", "inherits/specializes のターゲットに書いて一群へ届ける。"],
        ["Speculative over", "推測的な over", "対象に足すためだけの over（MiscDecals の DamagedStamp）。"],
        ["Internal reference", "内部リファレンス", "同じレイヤー内のプリムへのリファレンス。"],
        ["Enclosing model", "包含するモデル", "usdview の \\ キーで選ぶ1つ上のモデル。"],
    ],
    traps=[
        ("アークを足すと新プロトタイプ", "プロトタイプは合成アークから作られるので、アークの追加は合成の変更。"),
        ("少数なら非インスタンス化", "共有するインスタンスが少ないアドホックなアークはあまり得をしない。"),
        ("ブロードキャストは一群で1つ", "受け取ったインスタンスは新しいプロトタイプを共有する。"),
        ("ターゲットの置き場所", "パレットごとに効かせたいなら class をカプセル化（ローカル リファインメント、5-9）。"),
    ],
    quiz=[
        dict(d="Content Aggregation", en="What happens when you add a new reference to an instanceable prim?", ja="instanceable プリムに新しいリファレンスを足すと？", o=[["Instancing is turned off for the whole stage", "ステージ全体のインスタンシングが無効になる"], ["The new reference is silently ignored", "新しいリファレンスは黙って無視される"], ["A new prototype for copies sharing the new arc", "新しいアークを共有するコピー用の新しいプロトタイプ"], ["Every instance in the scene changes", "シーン内の全インスタンスが変わる"]], a=2, x=""),
        dict(d="Content Aggregation", en="When is ad hoc arcs refinement most beneficial?", ja="アドホックなアークが最も有利なのは？", o=[["When many instances will share the same arc", "多くのインスタンスがアークを共有するとき"], ["When only one single instance needs a change", "1つのインスタンスだけを変えたいとき"], ["Never; deinstancing is always preferred", "ない（常に非インスタンス化が良い）"], ["Only when using point instancers", "ポイントインスタンサーを使うときだけ"]], a=0, x=""),
        dict(d="Composition", en="Broadcasted refinement leverages which arcs?", ja="ブロードキャストによるリファインメントが使うアークは？", o=[["References and payloads", "リファレンスとペイロード"], ["Inherits and specializes", "inherits と specializes"], ["Sublayers and variants", "サブレイヤーとバリアント"], ["Relocates and payloads", "relocates とペイロード"]], a=1, x=""),
        dict(d="Content Aggregation", en="All boxes on a pallet specialize the class _PalletBox. Authoring one reference on that class does what?", ja="パレットの全部の箱が _PalletBox を specializes。その class に参照を1つ書くと？", o=[["Only the first box on the pallet changes", "パレットの最初の箱だけが変わる"], ["Every pallet in the whole scene changes", "シーン内にある全部のパレットが変わる"], ["Nothing happens, because the boxes are instanced", "箱はインスタンスなので何も起きない"], ["All boxes on that pallet share a new prototype", "全部の箱が新しいプロトタイプを共有"]], a=3, x="カプセル化された class なのでそのパレットだけ（補足・実行確認済み）。"),
        dict(d="Content Aggregation", en="In Learn OpenUSD's example, ad hoc arcs on two boxes changed stats from 1711/1450/3 to what?", ja="原典の例で、2つの箱へのアドホックなアークで統計 1711/1450/3 はどうなった？", o=[["1771 prims / 1448 instances / 3 prototypes", ""], ["1741 prims / 1450 instances / 4 prototypes", ""], ["1711 prims / 1450 instances / 3 prototypes", ""], ["1482 prims / 1450 instances / 5 prototypes", ""]], a=1, x="インスタンス数は変わらず、プロトタイプが1つ増える。"),
        dict(d="Pipeline Development", en="If few instances will share a new ad hoc arc, what does Learn OpenUSD suggest?", ja="新しいアークを共有するインスタンスが少ない場合、原典の提案は？", o=[["Always keep instancing whatever it costs", "どんなコストでもインスタンシングを守る"], ["Use relocates instead of an ad hoc arc", "アドホックなアークの代わりに relocates"], ["Deinstancing may be simpler and better", "非インスタンス化のほうが簡単で良いかもしれない"], ["Flatten the scene so arcs disappear", "アークが消えるようシーンをフラット化"]], a=2, x="Don't feel like you have to preserve instancing at all costs."),
        dict(d="Debugging and Troubleshooting", en="In usdview, which key selects the enclosing model of the current selection?", ja="usdview で現在の選択を包含するモデルを選ぶキーは？", o=[["\\ (backslash)", "\\（バックスラッシュ）"], ["F (frame view)", "F（フレーム表示）"], ["M (model key)", "M（モデル）"], ["Tab (next item)", "Tab（次へ）"]], a=0, x="F はツリーでフレーム。"),
        dict(d="Composition", en="Opinions authored on an inherited namespace are applied to instances according to what?", ja="継承される名前空間に書いたオピニオンは何に従ってインスタンスへ適用される？", o=[["Alphabetical order of prims", "プリム名のアルファベット順"], ["File size of each layer", "各レイヤーのファイルサイズ"], ["Creation time of each spec", "各スペックの作成時刻"], ["LIVERPS strength ordering", "LIVERPS の強さの順序"]], a=3, x=""),
    ],
    summary=[
        "アドホックなアーク：instanceable プリムに足すと新プロトタイプ。共有が多いほど有利",
        "少数なら非インスタンス化の方が簡単。インスタンシングを守るのが目的ではない",
        "ブロードキャスト：inherits / specializes のターゲットに1つ書けば一群に届く",
        "5手法：非インスタンス化／階層的／バリアント／アドホック／ブロードキャスト",
    ],
    new_terms="推測的な over（Speculative over）／アドホックなアーク（Ad hoc arc）",
    next="<p>第8部の4章目。次は <b>8-5 ポイントインスタンシング</b>です。</p>",
)
