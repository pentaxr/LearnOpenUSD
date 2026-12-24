"""5-7 inherits（Inherits）＋演習"""

BODY = r"""
<h3>何に困っていたのか</h3>
<p>森のシーンに松の木のアセットを100本リファレンスで置いたあと、監督が「このショットだけ、松の葉を少し黄色くして」と言ったとします。アセット本体を直すと、ほかのショットの松まで変わります。100本それぞれに上書きを書くのは手間で、1本忘れると色がそろいません（補足：例は原典の「森の松の木」をもとにしています）。</p>
<p>inherits は、<b>「このショットの松」全体の代表（クラス）を1つ作り、そこに書いた変更を全部の松に配る</b>しくみです。</p>
<h3>全体の流れ</h3>
<ol>
<li>松のアセットの中で、木のプリムに <code>inherits = &lt;/_class_Pine&gt;</code> を書いておく。<code>/_class_Pine</code> はデフォルトプリムの外に置く（カプセル化しない）</li>
<li>ショットで100本を参照する。どの木も <code>/_class_Pine</code> を継承したまま持ち込まれ、この名前はショットでも同じパスのまま</li>
<li>ショットのファイルで <code>over "_class_Pine"</code> に葉の色を書くと、継承している100本すべてに届く。ほかのショットには <code>_class_Pine</code> への上書きがないので、変わらない</li>
</ol>
<h3>なぜ inherits はバリアントやリファレンスより強いのか</h3>
<p>inherits は「まとめて変えたい」ための道です。参照してきたアセット本体（R）や、アセットの中で選ばれたバリアント（V）に負けると、一括変更が効かない木が出てしまいます。一方、ショットの人が1本だけに直接書いた値（L）は、一括変更より優先したいので、L よりは弱くなっています（理由づけは本書の補足）。</p>

<h3>inherits アークとは</h3>
<p>inherits（継承）アークは、プログラミングの継承と共通点があります。<code>/World</code> が <code>/_cube_asset</code> を継承すると、<code>/_cube_asset</code> の階層で定義・上書きされたプリムやプロパティが World に適用されます。LIVERPS の <b>I</b> です。</p>
<p>リファレンスに似ていますが、決定的な違いがあります。</p>
<div class="cols2">
<div class="box note"><span class="lbl">リファレンス</span>独立したインスタンスを作る（コピーのような接ぎ木）</div>
<div class="box tip"><span class="lbl">inherits</span>ソースプリムへの変更が、<b>レイヤースタックをまたいで</b>、継承しているすべてのプリムに<b class="k">ブロードキャスト（broadcast）</b>される</div>
</div>

<h3>いつ・なぜ使う？</h3>
<ul>
<li>再利用するアセットを作るとき、<b>カプセル化されていない（デフォルトプリムの外の）ソースプリム</b>への inherits を入れておくと、別のレイヤースタックからそのアセットの<b>すべての参照</b>に上書きを適用できる</li>
<li>inherits を張ったあとは、ソースプリムとその子孫を、<b>より強い任意のレイヤー</b>（参照＝レイヤースタックをまたいでも）で変更でき、継承しているすべてのプリムに届く</li>
<li>ソースプリムは、合成のどの強いレイヤーからでも編集できる<b>グローバルな名前空間</b>になる</li>
<li>ブロードキャスト後でも、個々のコピーは、さらに強いレイヤーでオピニオンを書けば調整できる</li>
<li>ブロードキャストは<b class="k">書いた文脈だけ</b>に効く：Scenario_A で書いた変更は Scenario_B に影響しない。これは <code>cube_asset</code> 自体を直す（参照するすべてのステージに影響する）のとは違う</li>
</ul>

<figure class="diagram">
<svg viewBox="0 0 340 170" role="img" aria-label="inherits のブロードキャスト">
 <g font-size="11">
  <rect x="110" y="6" width="120" height="40" rx="8" fill="#f8f9fa" stroke="#adb5bd"/>
  <text x="170" y="22" text-anchor="middle" font-weight="700" fill="#1d2330">street_lamp.usd</text>
  <text x="170" y="38" text-anchor="middle" fill="#7048e8" font-family="monospace" font-size="10">inherits &lt;/_street_lamp&gt;</text>
  <path d="M140 46 L75 70 M200 46 L265 70" stroke="#adb5bd"/>
  <rect x="10" y="70" width="140" height="92" rx="8" fill="#fff9db" stroke="#f08c00" stroke-width="2"/>
  <text x="80" y="88" text-anchor="middle" font-weight="700" fill="#1d2330">scenario_02.usd</text>
  <text x="80" y="104" text-anchor="middle" fill="#7048e8" font-family="monospace" font-size="9.5">over "_street_lamp"</text>
  <text x="80" y="118" text-anchor="middle" fill="#7048e8" font-family="monospace" font-size="9.5">  color = 黄</text>
  <text x="80" y="140" text-anchor="middle" fill="#1d2330">💡💡💡 全部 黄色</text>
  <text x="80" y="155" text-anchor="middle" fill="#5b6475" font-size="10">（ブロードキャスト）</text>
  <rect x="190" y="70" width="140" height="92" rx="8" fill="#f8f9fa" stroke="#adb5bd"/>
  <text x="260" y="88" text-anchor="middle" font-weight="700" fill="#1d2330">scenario_01.usd</text>
  <text x="260" y="118" text-anchor="middle" fill="#5b6475">上書きなし</text>
  <text x="260" y="140" text-anchor="middle" fill="#1d2330">💡💡💡 白のまま</text>
  <text x="260" y="155" text-anchor="middle" fill="#5b6475" font-size="10">（影響を受けない）</text>
 </g>
</svg>
<figcaption>図1　クラスへの over はその文脈の全インスタンスに届き、ほかの文脈には届かない</figcaption>
</figure>

<h3>class 指定子を使う理由</h3>
<ul>
<li>開発者や利用者に「これは inherits / specializes で使うためのプリム」だと伝える</li>
<li><b>Hydra は class 指定子のプリムとその子孫を描画しない</b>。他のプリムに使われるための純粋に抽象的なデータには、通常これが望ましい</li>
</ul>

<h3>演習のポイント</h3>
<ul>
<li>inherits_simple.usd は cube_pyramid.usd（色違いのキューブ3つ）を参照しているのに、全部同じ黄色になる → <code>_cube_asset</code> に <code>inputs:diffuseColor = (1,1,0)</code> のオピニオンがあり、継承している全キューブにブロードキャストされている</li>
<li>unaffected_scenario.usd は同じ cube_pyramid.usd を参照しても影響なし。cube_pyramid.usd 自体を黄色にすると両方が黄色になる</li>
<li>街灯の演習：監督「<b>このシーンだけ</b>街灯を黄色に。他の夜のシーンは白のまま」。アセットを直すと全シーンに波及、各ライトを1つずつ over するのは手間・ミス・余分なデータが増える → <b>inherits</b> で解決</li>
<li>usdview で class が見えないときは <b>Show &gt; Abstract Prims</b></li>
</ul>
"""

LAMP_SETUP = '''
from pxr import Usd, UsdGeom, UsdLux, UsdShade, Sdf

# 街灯アセット（原典では既存ファイル）
asset_stage = Usd.Stage.CreateNew("street_lamp_dbl.usda")
root = UsdGeom.Xform.Define(asset_stage, "/street_lamp_dbl").GetPrim()
asset_stage.SetDefaultPrim(root)
for i in (1, 2):
    UsdLux.SphereLight.Define(asset_stage, f"/street_lamp_dbl/Lights/sphere_light_0{i}")
UsdShade.Shader.Define(asset_stage, "/street_lamp_dbl/Looks/light/light")

# exercise 1：クラスを作り、デフォルトプリムに inherits
class_prim = asset_stage.CreateClassPrim("/_street_lamp_dbl")
root.GetInherits().AddInherit(class_prim.GetPath())
asset_stage.Save()

# 2つのシナリオが同じアセットを2本ずつ参照
def scenario(name):
    st = Usd.Stage.CreateNew(name)
    for i in (1, 2):
        st.DefinePrim(f"/World/lamp_0{i}").GetReferences().AddReference("./street_lamp_dbl.usda")
    return st
scenario1 = scenario("scenario_01.usda")
scenario2 = scenario("scenario_02.usda")
'''

CH = dict(
    id="5-7", part=5, title="inherits（継承）", title_en="Inherits",
    domains=["comp", "agg", "pipe"],
    sources=[("Inherits and Specializes", "creating-composition-arcs/inherits-specializes/index.html"), ("What Is Inherits?", "creating-composition-arcs/inherits-specializes/what-is-inherits.html"), ("Exercise: Experimenting With Inherits", "creating-composition-arcs/inherits-specializes/experimenting-with-inherits.html")],
    learn=[
        "inherits＝ソースプリムの変更を継承先すべてにブロードキャストするアーク（LIVERPS の I）",
        "リファレンス（独立したインスタンス）との違い",
        "ブロードキャストは書いた文脈だけに効く",
        "class 指定子を使う2つの理由",
        "演習：このシーンだけ街灯を黄色にする",
    ],
    body=BODY,
    examples=[
        dict(title="演習：scenario_02 だけ街灯を黄色に", run=True, py=LAMP_SETUP + '''
# exercise 2：scenario_02 でクラスを上書き → 継承している全ランプへ
class_prim = scenario2.OverridePrim("/_street_lamp_dbl")
for i in (1, 2):
    light_prim = scenario2.OverridePrim(class_prim.GetPath().AppendPath(f"Lights/sphere_light_0{i}"))
    UsdLux.LightAPI(light_prim).CreateColorAttr((0.5, 0.4, 0.1))
shader_prim = scenario2.OverridePrim(class_prim.GetPath().AppendPath("Looks/light/light"))
UsdShade.Shader(shader_prim).CreateInput("emissiveColor", Sdf.ValueTypeNames.Color3f).Set((0.5, 0.4, 0.1))
scenario2.Save()

for name, st in (("scenario_01", scenario1), ("scenario_02", scenario2)):
    colors = [UsdLux.SphereLight(st.GetPrimAtPath(f"/World/lamp_0{n}/Lights/sphere_light_01")).GetColorAttr().Get()
              for n in (1, 2)]
    print(name, colors)
''', usda_title="scenario_02.usda（抜粋）", usda='''
# クラス（グローバルな名前空間）を上書き
over "_street_lamp_dbl"
{
    over "Lights"
    {
        over "sphere_light_01"
        {
            # 継承している全ランプに届く
            color3f inputs:color = (0.5, 0.4, 0.1)
        }
    }
}

def "World"
{
    # 参照された街灯は /_street_lamp_dbl を継承
    def "lamp_01" (
        prepend references = @./street_lamp_dbl.usda@
    )
    {
    }
}
'''),
        dict(title="補足：個別のコピーはさらに強い意見で調整できる", run=True, py=LAMP_SETUP + '''
class_prim = scenario2.OverridePrim("/_street_lamp_dbl")
lp = scenario2.OverridePrim("/_street_lamp_dbl/Lights/sphere_light_01")
UsdLux.LightAPI(lp).CreateColorAttr((1, 1, 0))            # 全部黄色
# lamp_02 だけ、ローカルな意見で赤に（L > I）
own = scenario2.OverridePrim("/World/lamp_02/Lights/sphere_light_01")
UsdLux.LightAPI(own).CreateColorAttr((1, 0, 0))
for n in (1, 2):
    print(f"lamp_0{n}:", UsdLux.SphereLight(scenario2.GetPrimAtPath(f"/World/lamp_0{n}/Lights/sphere_light_01")).GetColorAttr().Get())
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>stage.CreateClassPrim(path)</code></td><td>class プリムを作る</td></tr>
<tr><td><code>prim.GetInherits().AddInherit(path)</code></td><td>inherits を追加（prepend）</td></tr>
<tr><td><code>stage.OverridePrim(classPath)</code></td><td>別の文脈でクラスを上書き＝ブロードキャスト</td></tr>
<tr><td><code>prim.GetInherits().GetAllDirectInherits()</code></td><td>直接の inherits の一覧（補足）</td></tr>
<tr><td>usdview：Show &gt; Abstract Prims</td><td>class をツリーに表示</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="raw", title="📡 ブロードキャストの届く範囲", desc="どこにオピニオンを書くかを選ぶと、2つのシナリオの街灯の色がどうなるかを表示します。",
             html="""<div class="chips" id="ihM"><button type="button" data-v="cls">scenario_02 でクラスを over</button><button type="button" data-v="asset">アセット自体を黄色に</button><button type="button" data-v="each">scenario_02 で各ライトを over</button><button type="button" data-v="none">何もしない</button></div><div id="ihS" style="display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:10px"></div><div class="log" id="ihO"></div>""",
             js="""{let m='cls';const S=document.getElementById('ihS'),O=document.getElementById('ihO');
const R={cls:[['🟡','🟡','🟡'],['⚪','⚪','⚪'],'クラスへの over は<b>その文脈の全ランプ</b>に届き、scenario_01 には影響しない。データも1か所だけ。'],
asset:[['🟡','🟡','🟡'],['🟡','🟡','🟡'],'アセットを直すと、参照する<b>全シーンに波及</b>。監督の要望（このシーンだけ）に合わない。'],
each:[['🟡','🟡','🟡'],['⚪','⚪','⚪'],'結果は同じだが、ランプの数だけ over が必要。<b>手間・ミス・余分なデータ</b>が増える。'],
none:[['⚪','⚪','⚪'],['⚪','⚪','⚪'],'既定の白いライト。']};
const d=()=>{document.querySelectorAll('#ihM button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===m));const r=R[m];
S.innerHTML=['scenario_02','scenario_01'].map((n,i)=>'<div style="border:1px solid #adb5bd;border-radius:8px;padding:8px;text-align:center"><div class="small">'+n+'</div><div style="font-size:22px">'+r[i].join('')+'</div></div>').join('');O.innerHTML=r[2]};
document.getElementById('ihM').addEventListener('click',e=>{const b=e.target.closest('button');if(b){m=b.dataset.v;d()}});d();}"""),
    ],
    cards=[
        ["Inherit", "inherits（継承）", "ソースの変更を継承先にブロードキャストするアーク。LIVERPS の I。"],
        ["Broadcast", "ブロードキャスト", "1か所の変更を、継承する全プリムに届けること。"],
        ["Source prim", "ソースプリム", "継承される側のプリム（通常 class）。"],
        ["Global namespace", "グローバルな名前空間", "どの強いレイヤーからでも編集できるソースプリムの場所。"],
        ["class", "class 指定子", "継承用の目印。Hydra は描画しない。"],
        ["Show > Abstract Prims", "Abstract Prims の表示", "usdview で class を表示するメニュー。"],
    ],
    traps=[
        ("リファレンスとの違い", "リファレンスは独立したインスタンス、inherits は変更がレイヤースタックをまたいで届く。"),
        ("文脈に限定", "Scenario_A でのクラスの上書きは Scenario_B に影響しない。アセット自体の変更は全部に影響。"),
        ("I は R より強い", "LIVERPS で inherits は references より強い。だから参照先の値をクラスで上書きできる。"),
        ("ローカルはさらに強い", "個々のコピーへのローカルなオピニオン（L）はクラスのブロードキャスト（I）に勝つ。"),
        ("class は描画されない", "Hydra は class とその子孫を描画しない。"),
    ],
    quiz=[
        dict(d="Composition", en="What is the key difference between inherits and references?", ja="inherits とリファレンスの決定的な違いは？", o=[["Inherits are weaker than references in LIVERPS", "LIVERPS で inherits はリファレンスより弱い"], ["References cannot target prims whose specifier is class", "リファレンスは指定子が class のプリムを指せない"], ["There is no practical difference between the arcs", "2つのアークに実用上の違いはない"], ["Inherits broadcast class edits; references don't", "inherits はクラスの変更を全継承先に届け、リファレンスは届けない"]], a=3, x="原典 What Are Inherit Arcs?"),
        dict(d="Composition", en="scenario_02.usd overrides /_street_lamp_dbl to make lights yellow. What happens in scenario_01.usd, which references the same asset?", ja="scenario_02 がクラスを上書きして黄色に。同じアセットを参照する scenario_01 は？", o=[["Its lights also turn yellow", "黄色になる"], ["It errors", "エラー"], ["It is unaffected", "影響を受けない"], ["Only the first lamp turns yellow", "最初だけ黄色"]], a=2, x="The broadcast only applies to the context in which it is authored."),
        dict(d="Visualization", en="Why use the class specifier for prims meant to be inherited?", ja="継承用のプリムに class を使う理由は？", o=[["It shows intent, and Hydra skips class prims", "意図を示し、Hydra は class のプリムを描画しない"], ["Class prims load faster than ordinary defined prims", "class のプリムは通常の def より速く読める"], ["The inherits arc only accepts class targets", "inherits は class のターゲットしか受け付けないから"], ["It is what enables payloads on the prim", "プリムのペイロードを有効にするから"]], a=0, x="two purposes."),
        dict(d="Pipeline Development", en="The director wants all street lights yellow in one scene only. What is the best approach?", ja="監督が1つのシーンだけ街灯を全部黄色にしたい。最善策は？", o=[["Edit the street lamp asset file itself", "街灯アセットのファイル自体を編集する"], ["Override the inherited class in that scene", "そのシーンで継承元のクラスを上書きする"], ["Override every light by hand in that scene", "そのシーンで全ライトを手で上書きする"], ["Load the lamps through a yellow payload", "黄色のペイロード経由でランプを読み込む"]], a=1, x="アセット編集は全シーンへ波及、手作業は手間とミスと余分なデータ。"),
        dict(d="Composition", en="After a class override broadcasts yellow to all lamps, how can one lamp be made red in the same scene?", ja="クラスで全ランプを黄色にした後、同じシーンで1つだけ赤にするには？", o=[["It is impossible once the class is overridden", "クラスを上書きしたらもう不可能"], ["Delete the inherits arc from every lamp", "全ランプから inherits を消す"], ["Author a local opinion on that one lamp", "その1つのランプにローカルなオピニオンを書く"], ["Mute the layer that holds the class", "クラスを持つレイヤーをミュートする"]], a=2, x="L > I。"),
        dict(d="Debugging and Troubleshooting", en="In usdview, the class prim _cube_asset does not appear in the tree view. What should you do?", ja="usdview のツリーに class の _cube_asset が出ない。どうする？", o=[["Reload the stage from disk", "ディスクからステージを開き直す"], ["Enable Show > Abstract Prims", "Show > Abstract Prims を有効に"], ["Unmute the layer holding the class", "クラスを持つレイヤーのミュートを解く"], ["Load all payloads in the stage", "ステージの全ペイロードをロードする"]], a=1, x="演習の note。"),
        dict(d="Composition", en="Where should the inherits source prim be placed in a reusable asset so that overrides can apply to all references of the asset from another layer stack?", ja="別のレイヤースタックから全参照に上書きを届けたい。継承元はアセットのどこに置く？", o=[["Outside the default prim (unencapsulated)", "デフォルトプリムの外（非カプセル化）"], ["Encapsulated under the default prim", "デフォルトプリムの下（カプセル化）"], ["Inside a variant of the default prim", "デフォルトプリムのバリアントの中"], ["In the session layer of the asset being opened", "開いたアセットのセッションレイヤー"]], a=0, x="include an inherit arc with an unencapsulated source prim."),
        dict(d="Composition", en="Which letter of LIVERPS is inherits, and is it stronger or weaker than references?", ja="inherits は LIVERPS のどの文字で、リファレンスより強い？弱い？", o=[["I, weaker than references", "I、リファレンスより弱い"], ["S, the weakest of all arcs", "S、すべてのアークで最弱"], ["E, the strongest of all arcs", "E、すべてのアークで最強"], ["I, stronger than references", "I、リファレンスより強い"]], a=3, x="L > I > V > E > R > P > S。"),
    ],
    summary=[
        "inherits＝ソースの変更を継承先すべてにブロードキャスト（LIVERPS の I）",
        "リファレンスは独立したインスタンス、inherits はレイヤースタックをまたいで届く",
        "ブロードキャストは書いた文脈だけ。アセット自体の変更は全シーンに波及",
        "class 指定子：意図を伝え、Hydra は描画しない",
        "<code>CreateClassPrim</code> + <code>GetInherits().AddInherit</code>、別文脈で <code>OverridePrim(class)</code>",
    ],
    new_terms="ブロードキャスト（Broadcast）／ソースプリム（Source prim）",
    next="<p>第5部の7章目。次は <b>5-8 specializes（特殊化）</b>です。</p>",
)
