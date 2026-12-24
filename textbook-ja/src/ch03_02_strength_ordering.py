"""3-2 合成アークと強さの順序（LIVERPS）"""

BODY = r"""
<h3>何に困っていたのか</h3>
<p>映画やゲームの1つのシーンには、何十人もの人と何百ものファイルが関わります。椅子1脚でも、モデリング担当がアセットを作り、ショット担当が配置し、ライティング担当が色を少し変える、といった具合です。すると、<b>同じ椅子の同じ色に、別々の人が別々のファイルで違う値を書く</b>ことがふつうに起きます。</p>
<p>ここで「最後に保存した人が勝つ」や「毎回手でまとめ直す」だと、誰かの作業が消えたり、結果が日によって変わったりします（補足：USD 以前の一般的な困りごと）。USD はこの問題を、<b>どこから来た値が勝つかを、来た道の種類で決める</b>ルールで解決します。そのルールが強さの順序で、どの順で調べても結果は同じになります。</p>

<h3>強さの順序（Strength Ordering）とは</h3>
<p>強さの順序は、複数のレイヤー（やシーンの部分階層）からの<b>オピニオン（opinions、意見＝あるファイルに書かれた値）</b>と名前空間を、合成の際にどう組み合わせ、衝突をどう解決するかを決めるルールです。オピニオンは強さの順に並べられ、<b class="k">最も強いオピニオンが優先</b>されます。</p>
<p>言いかえると、強さの順序は<b>合成アークを並べたリスト</b>で、合成時のデータの優先順位を決めます。値が衝突したら強いほうが勝つので、元データを変えずに<b>非破壊で上書き</b>できます。負けた値は消えずに下に隠れているだけです。</p>

<h3>全体の流れ：椅子の色を6つの道から指定する</h3>
<p>合成アーク（Composition Arc）は、どれも「別の場所に書いた意見を、このプリムに持ってくる道」です。1脚の椅子 <code>/World/Chair</code> の色（<code>primvars:displayColor</code>）を、6つの道から同時に指定してみます。</p>
<table>
<tr><th>道</th><th>どこに書いた意見か</th><th>色</th></tr>
<tr><td>L ローカル</td><td>ショットのファイルの <code>/World/Chair</code> に直接</td><td>赤</td></tr>
<tr><td>I inherits</td><td>同じファイルの <code>class "_class_Chair"</code>。「この作品の椅子は全部この色」用</td><td>オレンジ</td></tr>
<tr><td>V バリアント</td><td>椅子のバリアント <code>paint = "green"</code> の中</td><td>緑</td></tr>
<tr><td>R リファレンス</td><td>別ファイル chair.usda（アセット本体）</td><td>グレー</td></tr>
<tr><td>P ペイロード</td><td>chair.usda が読む chair_geo.usda（重いデータ）</td><td>白</td></tr>
<tr><td>S specializes</td><td><code>class "_base_Wood"</code>。「何もなければ木の色」</td><td>茶</td></tr>
</table>
<p>USD は、届いた6つの意見を強い順に並べ、<b>一番上の値</b>を答えにします。</p>
<div class="code"><div class="hd out">attr.GetPropertyStack() の結果（usd-core で実行確認済み）</div><pre><code>shot.usda       /World/Chair               赤      ← L
shot.usda       /_class_Chair              橙      ← I
shot.usda       /World/Chair{paint=green}  緑      ← V
chair.usda      /Chair                     灰      ← R
chair_geo.usda  /Chair                     白      ← P
shot.usda       /_base_Wood                茶      ← S
→ 最終的な色 = 赤</code></pre></div>
<p>赤の行を消せば橙が、橙も消せば緑が勝ちます。この並び順のルールに名前を付けたものが、次の LIVERPS です。</p>

<h3>LIVERPS：強い順に7つ</h3>
<figure class="diagram">
<svg viewBox="0 0 340 250" role="img" aria-label="LIVERPS の7つのアークを強い順に">
 <g font-size="11">
  <text x="12" y="16" fill="#5b6475">強い ▲</text>
  <g>
   <rect x="40" y="22" width="290" height="26" rx="5" fill="#7048e8"/><text x="56" y="40" fill="#fff" font-weight="800">L</text><text x="80" y="40" fill="#fff">Local（ローカル）</text>
   <rect x="40" y="52" width="290" height="26" rx="5" fill="#845ef7"/><text x="56" y="70" fill="#fff" font-weight="800">I</text><text x="80" y="70" fill="#fff">Inherits（継承）</text>
   <rect x="40" y="82" width="290" height="26" rx="5" fill="#9775fa"/><text x="56" y="100" fill="#fff" font-weight="800">V</text><text x="80" y="100" fill="#fff">Variant sets（バリアントセット）</text>
   <rect x="40" y="112" width="290" height="26" rx="5" fill="#b197fc"/><text x="56" y="130" fill="#1d2330" font-weight="800">E</text><text x="80" y="130" fill="#1d2330">rElocates（リロケート）</text>
   <rect x="40" y="142" width="290" height="26" rx="5" fill="#d0bfff"/><text x="56" y="160" fill="#1d2330" font-weight="800">R</text><text x="80" y="160" fill="#1d2330">References（リファレンス）</text>
   <rect x="40" y="172" width="290" height="26" rx="5" fill="#e5dbff"/><text x="56" y="190" fill="#1d2330" font-weight="800">P</text><text x="80" y="190" fill="#1d2330">Payloads（ペイロード）</text>
   <rect x="40" y="202" width="290" height="26" rx="5" fill="#f3f0ff" stroke="#d0bfff"/><text x="56" y="220" fill="#1d2330" font-weight="800">S</text><text x="80" y="220" fill="#1d2330">Specializes（特殊化）</text>
  </g>
  <text x="12" y="244" fill="#5b6475">弱い ▼</text>
 </g>
</svg>
<figcaption>図1　LIVERPS（リバーピーズ）。E は rElocates の E</figcaption>
</figure>
<div class="box trap"><span class="lbl">表記ゆれに注意</span>以前は Relocates を含まない <b>LIVRPS</b> と書かれていました。現在の原典は Relocates を加えた <b>LIVERPS</b> です。どちらで出題されても、<b>L &gt; I &gt; V &gt; (E) &gt; R &gt; P &gt; S</b> の順は同じです。</div>

<table>
<tr><th>アーク</th><th>中身（原典の要点）</th></tr>
<tr><td><b>Local</b></td><td>レイヤー（またはそのサブレイヤー）に<b>直接</b>書かれた、ほかの合成を経ていないオピニオン</td></tr>
<tr><td><b>Inherits</b></td><td>ある元プリムに書いたオピニオンが、そのプリムを inherits するすべてのプリムに効く。例：森の松の木すべてを、元の松を変えずに変更</td></tr>
<tr><td><b>Variant sets</b></td><td>プリムに複数のシーングラフ階層（バリアント）を定義し、1つを選んで合成。例：1つの物体に複数の形状表現</td></tr>
<tr><td><b>Relocates</b></td><td>別のアークで入ってきたプリムのパスを付け替える（改名・親の変更）。元のレイヤーは編集しない。プリムではなく<b>レイヤーのメタデータ</b>に書く</td></tr>
<tr><td><b>References</b></td><td>別のレイヤーの内容をシーングラフとして合成。例：部屋に家具をモジュールとして持ち込む</td></tr>
<tr><td><b>Payloads</b></td><td>リファレンスと似ているが、実行時にステージへ<b>ロード／アンロード</b>できる</td></tr>
<tr><td><b>Specializes</b></td><td>プロパティの<b>新しいフォールバック値</b>を書くようなもの。ほかの合成で値が何もないときに specializes の値が勝つ。例：Plastic を特殊化した RoughPlastic。RoughPlastic への後からのオピニオンはすべて勝つ（最弱のアークだから）</td></tr>
</table>

<h3>なぜこの順に強いのか</h3>
<p class="small muted">原典は順番を示すだけで理由は書いていません。以下は本書の補足で、「誰の意見を優先したいか」から考えると覚えやすくなります。</p>
<ol>
<li><b>L（ローカル）が最強</b>：今このファイルで作業している人の意見だからです。アセットを持ち込んだ側が、持ち込んだものを自由に上書きできないと、非破壊編集になりません</li>
<li><b>I（inherits）がアセットより強い</b>：inherits は「作品中の椅子を<b>全部まとめて</b>変えたい」ための道です。参照してきたアセットやそのバリアントに負けると、一括変更が効かない椅子が出てしまいます</li>
<li><b>V（バリアント）がリファレンスより強い</b>：バリアントは、そのプリムの上で選んだ「どの形・どの色にするか」の選択です。選んだ結果が、選ぶ前のアセット本体の値に負けては意味がありません</li>
<li><b>E（relocates）がリファレンスより強い</b>：relocates は、参照してきた子プリムを自分の側で改名・移動する道です。参照先より弱いと、付け替えた先の意見が効きません</li>
<li><b>R（リファレンス）と P（ペイロード）は隣どうし</b>：どちらも「別ファイルのアセットを持ち込む」道で、違いは後から読み込むかどうかだけです（5-4）。ペイロードは読み込まないこともあるデータなので、いつも読まれるリファレンスのすぐ下に置かれている、と覚えておけば十分です</li>
<li><b>S（specializes）が最弱</b>：specializes は「ほかに何もなければこの値」というデフォルトを足す道です。だから、アセット本体を含むほかのどの意見にも負けるように作られています</li>
</ol>
<p>まとめると、<b>近くで・後から・目的をもって書いた意見ほど強く、遠くの元データやデフォルトほど弱い</b>、という並びです。</p>

<h3>LIVERPS は再帰的に適用される</h3>
<p>各プリムとプロパティについて、エンジンは LIVERPS に従ってオピニオンを評価し、衝突したら強いほうを採ります。強いレイヤーは弱いレイヤーのデータを<b>上書きしたり、追加したり</b>できます。</p>
<p>さらに LIVERPS は<b class="k">再帰的</b>です。たとえばリファレンスを合成するとき、<b>そのリファレンスの中でも</b>ローカルのオピニオンが最強で、次に inherits、次にバリアントセット…と続きます。こうしてできた最終的な合成シーンが USD のステージです。</p>
"""

CH = dict(
    id="3-2", part=3, title="合成アークと強さの順序", title_en="Composition Arcs and Strength Ordering (LIVERPS)",
    domains=["comp", "dbg", "agg"],
    sources=[("Composition Arcs and Strength Ordering", "composition-basics/strength-ordering.html")],
    learn=[
        "強さの順序（Strength Ordering）＝衝突したときに勝つオピニオンを決めるルール",
        "LIVERPS の7つのアーク（Local / Inherits / Variant sets / Relocates / References / Payloads / Specializes）",
        "各アークの役割を一言で説明できる",
        "LIVERPS は再帰的に適用される",
        "旧表記 LIVRPS との関係",
    ],
    body=BODY,
    examples=[
        dict(title="例1：Local はリファレンスに勝つ", run=True, files={"chair.usda": '#usda 1.0\n(\n    defaultPrim = "Chair"\n)\ndef Xform "Chair"\n{\n    color3f[] primvars:displayColor = [(0, 0, 1)]\n}\n'}, py='''
from pxr import Usd, UsdGeom

stage = Usd.Stage.CreateInMemory()
chair = stage.DefinePrim("/Room/Chair")
# R：リファレンスで椅子アセット（青）を持ち込む
chair.GetReferences().AddReference("./chair.usda")
pv = UsdGeom.PrimvarsAPI(chair).GetPrimvar("displayColor")
print("reference only:", pv.Get())

# L：同じプリムにローカルのオピニオン（赤）を書く
pv.Set([(1, 0, 0)])
print("with local opinion:", pv.Get())

# どのオピニオンがどの順で並んでいるか（強い順）
attr = chair.GetAttribute("primvars:displayColor")
for spec in attr.GetPropertyStack(Usd.TimeCode.Default()):
    print("  ", spec.layer.identifier.split("/")[-1][:20], spec.default)
''', usda_title="ローカルのレイヤー（抜粋）", usda='''
def "Room"
{
    def "Chair" (
        # R：リファレンス（弱い）
        prepend references = @./chair.usda@
    )
    {
        # L：ローカルのオピニオン（強い）→ 赤が勝つ
        color3f[] primvars:displayColor = [(1, 0, 0)]
    }
}
''', note="<code>GetPropertyStack</code> は、値に寄与するスペックを強い順に返す補足 API です（4-2 値の解決でも使う）。"),
        dict(title="例2：Inherits はリファレンスより強い（補足）", run=True, files={"tree.usda": '#usda 1.0\n(\n    defaultPrim = "Tree"\n)\ndef Xform "Tree"\n{\n    double height = 5\n}\n'}, py='''
from pxr import Usd, Sdf

stage = Usd.Stage.CreateInMemory()
# クラス（継承元）：すべての松の高さを 8 に
cls = stage.CreateClassPrim("/_PineTrees")
cls.CreateAttribute("height", Sdf.ValueTypeNames.Double).Set(8.0)

for i in range(3):
    t = stage.DefinePrim(f"/Forest/Pine_{i}")
    t.GetReferences().AddReference("./tree.usda")   # R：高さ 5
    t.GetInherits().AddInherit("/_PineTrees")       # I：高さ 8
    print(t.GetPath(), "height =", t.GetAttribute("height").Get())
''', note="元アセット tree.usda は 5 のまま、継承元のクラスを1か所変えるだけで森のすべての松が変わります。"),
    ],
    widgets=[
        dict(kind="sorter", title="🏆 LIVERPS を強い順に並べる", desc="▲▼で並べ替えて「答え合わせ」。何度でも挑戦できます（毎回シャッフル）。",
             top="強い", bottom="弱い", ok="L > I > V > E > R > P > S",
             items=[["Local", "直接書かれたオピニオン"], ["Inherits", "継承元からのオピニオン"], ["Variant sets", "選ばれたバリアント"], ["Relocates", "パスの付け替え"], ["References", "別レイヤーの持ち込み"], ["Payloads", "ロード可能なリファレンス"], ["Specializes", "新しいフォールバック"]]),
        dict(kind="raw", title="⚔️ 勝つのはどっち？ 対戦表",
             desc="2つのアークを選ぶと、どちらのオピニオンが勝つか表示します。",
             html="""<div class="small">アーク A</div><div class="chips" id="vsA"></div><div class="small">アーク B</div><div class="chips" id="vsB"></div><div class="log" id="vsOut"></div>""",
             js="""{const N=['Local','Inherits','Variant sets','Relocates','References','Payloads','Specializes'];let a=0,b=4;
const mk=(id,set)=>{const el=document.getElementById(id);el.innerHTML=N.map((n,i)=>`<button type="button" data-i="${i}">${n}</button>`).join('');el.addEventListener('click',e=>{const t=e.target.closest('button');if(t){set(+t.dataset.i);draw()}})};
const draw=()=>{document.querySelectorAll('#vsA button').forEach((x,i)=>x.setAttribute('aria-pressed',i===a));document.querySelectorAll('#vsB button').forEach((x,i)=>x.setAttribute('aria-pressed',i===b));
document.getElementById('vsOut').innerHTML=a===b?'同じアーク同士は、そのアークの中の順序（例：リストの前のほう、強いレイヤー）で決まります。':`<b>${N[Math.min(a,b)]}</b> の勝ち（LIVERPS で ${'LIVERPS'[Math.min(a,b)]} が ${'LIVERPS'[Math.max(a,b)]} より前）。`};
mk('vsA',i=>a=i);mk('vsB',i=>b=i);draw();}"""),
    ],
    cards=[
        ["Strength Ordering", "強さの順序", "オピニオンの優先順位を決めるルール。"],
        ["LIVERPS", "リバーピーズ", "Local > Inherits > Variant sets > Relocates > References > Payloads > Specializes。"],
        ["Local opinion", "ローカルのオピニオン", "レイヤー（サブレイヤー含む）に直接書かれた意見。最強。"],
        ["Inherits", "継承", "元プリムへのオピニオンが、継承するすべてのプリムに効く。"],
        ["Variant Set", "バリアントセット", "複数のバリアントから1つを選んで合成する。"],
        ["Relocates", "リロケート", "合成で入ったプリムのパスを付け替える。レイヤーメタデータに書く。"],
        ["Reference", "リファレンス", "別レイヤーの内容をシーングラフとして合成。"],
        ["Payload", "ペイロード", "ロード／アンロードできるリファレンス。"],
        ["Specializes", "特殊化", "新しいフォールバックを与える最弱のアーク。"],
    ],
    traps=[
        ("順番を丸暗記", "L > I > V > E(Relocates) > R > P > S。References は Payloads より強い。"),
        ("Specializes は最弱", "Specializes の値は「ほかに何もないとき」だけ勝つ。継承（Inherits）と混同しない。"),
        ("Inherits は References より強い", "クラスへの1か所の変更が、リファレンスで持ち込んだ値に勝つ。"),
        ("Relocates はレイヤーメタデータ", "プリムではなくレイヤーのメタデータに書く。"),
        ("再帰的", "リファレンスの中身でも、またその中で LIVERPS が適用される。"),
        ("LIVRPS と LIVERPS", "旧表記は Relocates を含まない。順番の他の部分は同じ。"),
    ],
    quiz=[
        dict(d="Composition", en="What is the correct strength ordering of composition arcs from strongest to weakest?", ja="合成アークの強さの順序（強→弱）として正しいのは？", o=[["Local, References, Inherits, Variants, Payloads, Specializes", ""], ["Inherits, Local, Variant sets, References, Specializes, Payloads", ""], ["Local, Inherits, Variant sets, Relocates, References, Payloads, Specializes", ""], ["Local, Variant sets, Inherits, Payloads, References, Specializes", ""]], a=2, x="LIVERPS。"),
        dict(d="Composition", en="A prim references an asset that authors radius = 1, and the prim also inherits from a class that authors radius = 3. No local opinion exists. What is the resolved radius?", ja="リファレンス先は radius=1、継承元クラスは radius=3、ローカルなし。解決される radius は？", o=[["1", ""], ["3", ""], ["2 (averaged)", "2（平均）"], ["The schema fallback", "スキーマのフォールバック"]], a=1, x="Inherits（I）は References（R）より強い。"),
        dict(d="Composition", en="Which arc is the weakest and effectively authors a new fallback value?", ja="最も弱く、実質的に新しいフォールバック値を与えるアークは？", o=[["Specializes", ""], ["Payloads", ""], ["Inherits", ""], ["References", ""]], a=0, x="Specializes は最弱。ほかの合成で値がないときだけ勝つ。"),
        dict(d="Composition", en="What distinguishes payloads from references?", ja="ペイロードとリファレンスの違いは？", o=[["Payloads are stronger than references and load earlier", "ペイロードのほうがリファレンスより強く、先に読み込まれる"], ["Payloads can only target prims in the same layer", "同じレイヤーのプリムしか指せない"], ["Payloads are authored in layer metadata only", "レイヤーメタデータにしか書けない"], ["Payloads can be unloaded and are weaker than references", "アンロードでき、リファレンスより弱い"]], a=3, x="P は R の次。ロード制御ができる。"),
        dict(d="Composition", en="Where are relocates authored?", ja="リロケートはどこに書かれる？", o=[["On the prim itself, like references", "プリム自身"], ["In a variant", "バリアントの中"], ["In layer metadata", "レイヤーのメタデータ"], ["In customData", "customData"]], a=2, x="原典：Relocates are authored in layer metadata rather than on the prim itself."),
        dict(d="Composition", en="A layer sublayered into the root layer authors a value directly on /World/Car. How is this opinion classified in LIVERPS?", ja="ルートにサブレイヤーされたレイヤーが /World/Car に直接値を書いている。LIVERPS での分類は？", o=[["Reference", ""], ["Local", ""], ["Inherits", ""], ["Specializes", ""]], a=1, x="Local は、レイヤー「またはそのサブレイヤー」に直接書かれたオピニオン。"),
        dict(d="Debugging and Troubleshooting", en="An artist overrides a material's glossiness on RoughPlastic, which specializes Plastic. Plastic's glossiness is later changed. Which value does RoughPlastic show?", ja="Plastic を特殊化した RoughPlastic で glossiness を上書きした。後で Plastic の glossiness を変えた。RoughPlastic の値は？", o=[["Plastic's new value, because the base always wins", "Plastic の新しい値（基底が常に勝つ）"], ["An average of both glossiness values, blended evenly", "両方の glossiness を均等に混ぜた平均"], ["The schema fallback, because the values conflict", "値が衝突するのでフォールバック"], ["RoughPlastic's own value, since specializes is weakest", "RoughPlastic 自身の値（最弱アーク）"]], a=3, x="原典の Plastic / RoughPlastic の例。"),
        dict(d="Composition", en="What does it mean that LIVERPS is applied recursively?", ja="LIVERPS が「再帰的に」適用されるとは？", o=[["The same order also applies inside referenced assets", "リファレンス先の中でも同じ順序が適用される"], ["Each layer is composed twice to resolve any conflicts", "衝突を解決するため各レイヤーを2回合成する"], ["The stage is recomposed on every frame of playback", "再生中は毎フレーム合成し直す"], ["Only the root layer is resolved with LIVERPS", "ルートレイヤーだけが LIVERPS で解決される"]], a=0, x="原典の説明どおり。"),
        dict(d="Content Aggregation", en="You want to change all pine trees in a forest at once without editing the pine tree source asset. Which arc fits?", ja="元の松アセットを編集せずに、森の松すべてを一度に変えたい。適したアークは？", o=[["Specializes", ""], ["Payloads", ""], ["Inherits", ""], ["Sublayers", ""]], a=2, x="原典の Inherits の例。"),
    ],
    summary=[
        "強さの順序：衝突したら強いオピニオンが勝つ。非破壊の上書きを可能にする",
        "<b>LIVERPS</b>：Local > Inherits > Variant sets > Relocates > References > Payloads > Specializes",
        "Local＝直接書いた値（サブレイヤー含む）、Specializes＝最弱の新しいフォールバック",
        "Payload はロード／アンロード可、Relocates はレイヤーメタデータに書く",
        "LIVERPS は再帰的（リファレンスの中でも同じ順序）",
    ],
    new_terms="強さの順序（Strength Ordering）／ローカルのオピニオン（Local opinion）／継承（Inherits）／特殊化（Specializes）／リロケート（Relocates）",
    next="<p>第3部の2章目。次は <b>3-3 指定子（Specifiers）</b>：def / over / class を学びます。</p>",
)
