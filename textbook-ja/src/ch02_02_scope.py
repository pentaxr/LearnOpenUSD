"""2-2 スコープ（Scope）"""

BODY = r"""
<h3>何のためにあるのか</h3>
<p>シーンが大きくなると、マテリアルはここ、ライトはここ、と整理するフォルダが欲しくなります。整理のためだけに Xform を使うと、うっかり移動や回転を書いたとき、中のものが全部一緒に動いてしまいます。Scope は<b>トランスフォームを持てない、整理専用のフォルダ</b>なので、その心配がなく、計算も軽く済みます。</p>

<h3>Scope とは</h3>
<p>Scope は、シーングラフで主に<b class="k">グループ化のために使う特別なプリム</b>です。自分自身はジオメトリや描画できる内容を表さず、ほかのプリムを整理する入れ物として働きます。パソコンの<b>空のフォルダ</b>のように、プリムを整理して構造を作るものと考えましょう。</p>

<h3>しくみ：変換できない、軽い入れ物</h3>
<p>Scope は関連するプリムを論理的にまとめます（例：マテリアル用、アニメーション用、ジオメトリ用）。最大の特徴は、<b class="k">Scope は変換（transform）できない</b>ことです。だからこそ軽い整理用コンテナとして使われます。Scope の下にある変換可能な子（ジオメトリや Xform）は、階層の中で正しく評価されます。</p>

<figure class="diagram">
<svg viewBox="0 0 340 176" role="img" aria-label="Xform と Scope の違い">
 <g font-size="11">
  <rect x="10" y="10" width="150" height="156" rx="8" fill="#e7f5ff" stroke="#1c7ed6"/>
  <text x="85" y="30" text-anchor="middle" font-weight="700" fill="#1d2330">Xform</text>
  <text x="85" y="48" text-anchor="middle" fill="#5b6475">translate / rotate / scale</text>
  <text x="85" y="64" text-anchor="middle" fill="#5b6475">を持てる</text>
  <rect x="35" y="80" width="40" height="40" fill="#1c7ed6" opacity=".25" transform="rotate(20 55 100)"/><rect x="95" y="80" width="40" height="40" fill="#1c7ed6" opacity=".25" transform="rotate(20 115 100)"/>
  <text x="85" y="150" text-anchor="middle" fill="#1d2330">子がまとめて動く</text>
  <rect x="180" y="10" width="150" height="156" rx="8" fill="#ebfbee" stroke="#76b900"/>
  <text x="255" y="30" text-anchor="middle" font-weight="700" fill="#1d2330">Scope</text>
  <text x="255" y="48" text-anchor="middle" fill="#5b6475">変換を持たない</text>
  <text x="255" y="64" text-anchor="middle" fill="#5b6475">（フォルダ）</text>
  <path d="M210 82 h22 l6 8 h44 v34 h-72 z" fill="#ffe8a3" stroke="#e8a400"/>
  <text x="255" y="150" text-anchor="middle" fill="#1d2330">整理するだけ</text>
 </g>
</svg>
<figcaption>図1　動かしたいグループは Xform、整理だけなら Scope</figcaption>
</figure>

<h3>使いどころ</h3>
<ul>
<li>エントリーポイントの多い<b>ライブラリ</b>の整理</li>
<li><b>アクター（actors）と環境（environments）</b>を、区分け用の Scope の下にまとめる</li>
<li>ルートの Scope を<b class="k">非アクティブ（deactivate）</b>にするだけで、全アクターや全環境をまとめて外せる（4-9 で詳しく）</li>
<li>マテリアルを入れる <code>Looks</code> などのグループ（補足：慣習的によく使われる名前）</li>
</ul>
"""

CH = dict(
    id="2-2", part=2, title="スコープ", title_en="Scope",
    domains=["model", "agg"],
    sources=[("Scope", "scene-description-blueprints/scope.html")],
    learn=[
        "Scope＝ジオメトリを持たない、グループ化用のプリム",
        "Scope は変換できない（だから軽い）",
        "ライブラリ・アクター・環境の整理に使う理由",
        "<code>UsdGeom.Scope.Define</code> と <code>prim.IsA(UsdGeom.Scope)</code>",
        "Scope ごと非アクティブにしてまとめて外す",
    ],
    body=BODY,
    examples=[
        dict(title="例：Scope でグループを作り、片方を非アクティブにする", run=True, py='''
from pxr import Usd, UsdGeom, Gf

stage = Usd.Stage.CreateNew("scope.usda")
# World は変換できる入れ物（Xform）
world = UsdGeom.Xform.Define(stage, "/World")

# 整理用の Scope を2つ（変換は持たない）
a_scope = UsdGeom.Scope.Define(stage, "/World/A_Scope")
b_scope = UsdGeom.Scope.Define(stage, "/World/B_Scope")

for i in range(2):
    s = UsdGeom.Sphere.Define(stage, f"/World/A_Scope/A_Sphere_{i}")
    UsdGeom.XformCommonAPI(s).SetTranslate(Gf.Vec3d(i * 2.5, 0, 0))
    c = UsdGeom.Cube.Define(stage, f"/World/B_Scope/B_Cube_{i}")
    UsdGeom.XformCommonAPI(c).SetTranslate(Gf.Vec3d(i * 2.5, -2.5, 0))

# A_Scope をまるごと非アクティブに
a_scope.GetPrim().SetActive(False)
stage.Save()

print("IsA Scope:", a_scope.GetPrim().IsA(UsdGeom.Scope))
print("Scope is Xformable?", a_scope.GetPrim().IsA(UsdGeom.Xformable))
# 走査（Traverse）では非アクティブなプリムの下は訪れない
print([str(p.GetPath()) for p in stage.Traverse()])
''', usda_title="scope.usda（抜粋）", usda='''
def Xform "World"
{
    # active = false で配下ごと外す
    def Scope "A_Scope" (
        active = false
    )
    {
        def Sphere "A_Sphere_0"
        {
            double3 xformOp:translate = (0, 0, 0)
            uniform token[] xformOpOrder = ["xformOp:translate"]
        }
    }

    # Scope 自身には xformOp がない
    def Scope "B_Scope"
    {
        def Cube "B_Cube_0"
        {
        }
    }
}
''', note="<code>IsA(UsdGeom.Xformable)</code> が False になることで、Scope が変換できないことを確かめられます（補足・実行確認済み）。"),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>UsdGeom.Scope.Define(stage, path)</code></td><td>Scope を定義</td></tr>
<tr><td><code>prim.IsA(UsdGeom.Scope)</code></td><td>型が Scope か確認</td></tr>
<tr><td><code>prim.SetActive(False)</code></td><td>配下ごと非アクティブに</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="raw", title="🗂 Scope を非アクティブにすると？", desc="スイッチで Actors / Environment の Scope を切り替え、合成結果（走査されるプリム）を見ます。",
             html="""<label class="layer-row"><span class="nm">/World/Actors（Scope）active</span><span class="sw"><input type="checkbox" id="sa" checked><span></span></span></label>
<label class="layer-row"><span class="nm">/World/Environment（Scope）active</span><span class="sw"><input type="checkbox" id="se" checked><span></span></span></label>
<div class="tree" id="stree"></div>""",
             js="""{const T={'Actors':['Robot_A','Robot_B','Forklift'],'Environment':['Floor','Walls','Racks']};
const d=()=>{const a=document.getElementById('sa').checked,e=document.getElementById('se').checked;let h='<div class="small muted">stage.Traverse() で訪れるプリム</div><div>World</div>';
for(const[k,on]of[['Actors',a],['Environment',e]]){h+=on?`<details open><summary>${k} <span class="val">Scope</span></summary>${T[k].map(n=>`<div class="leaf">${n}</div>`).join('')}</details>`:`<div class="leaf" style="opacity:.45">${k} <span class="val">（非アクティブ：配下ごと除外）</span></div>`}
document.getElementById('stree').innerHTML=h};document.getElementById('sa').addEventListener('change',d);document.getElementById('se').addEventListener('change',d);d();}"""),
        dict(kind="choice", title="📁 Scope？ Xform？",
             prompt="グループの目的を選んでください。",
             options=[
                 dict(label="マテリアルを全部入れておく", html="<b>Scope</b>：位置を持たない整理用。"),
                 dict(label="部屋の家具を丸ごと回転させたい", html="<b>Xform</b>：親の変換が子すべてに効く。"),
                 dict(label="ロボットの腕の関節", html="<b>Xform</b>：階層的な変換が必要。"),
                 dict(label="全アクターをまとめて ON/OFF したい", html="<b>Scope</b>：ルートの Scope を非アクティブにすれば配下ごと外せる。"),
             ]),
    ],
    cards=[
        ["Scope", "スコープ", "変換を持たない、グループ化用のプリム。"],
        ["Grouping", "グループ化", "関連するプリムを論理的にまとめること。"],
        ["Transformable", "変換可能", "移動・回転・スケールを持てること（Xformable）。"],
        ["Deactivate", "非アクティブ化", "active=false で配下ごとステージから外す。"],
        ["Actors / Environments", "アクター／環境", "Scope で区分けすることが推奨されるグループ。"],
        ["Entry point", "エントリーポイント", "ライブラリで利用者が使う入口のプリム。"],
    ],
    traps=[
        ("Scope は変換できない", "Scope に translate を付けることはできない。動かすグループは Xform。"),
        ("Scope 自体は描画されない", "ジオメトリを表さない入れ物。子のジオメトリは正しく評価される。"),
        ("非アクティブは配下ごと", "Scope を非アクティブにすると子孫もすべて外れる。削除ではない（非破壊）。"),
    ],
    quiz=[
        dict(d="Data Modeling", en="What is the key characteristic that distinguishes a Scope from an Xform?", ja="Scope と Xform を分ける主な特徴は？", o=[["A Scope can hold geometry data itself", "Scope 自身がジオメトリを持つ"], ["A Scope cannot be transformed", "Scope は変換できない"], ["A Scope cannot have children", "Scope は子を持てない"], ["A Scope is always inactive", "Scope は常に非アクティブ"]], a=1, x="Scope は変換を持たない軽い整理用コンテナ。"),
        dict(d="Content Aggregation", en="A large scene groups all actors under /World/Actors. What is the easiest way to remove every actor from the composed stage without deleting data?", ja="全アクターを /World/Actors にまとめた。データを消さずに合成結果から全アクターを外す一番簡単な方法は？", o=[["Delete each actor prim from the layer", "レイヤーから各アクタープリムを削除する"], ["Set the Scope's scale to zero on all axes", "Scope のスケールを全軸 0 にする"], ["Convert the actors layer to a .usdz file", "アクターのレイヤーを .usdz 形式に変換する"], ["Deactivate the /World/Actors Scope", "Actors の Scope を非アクティブにする"]], a=3, x="原典：deactivating the root scope。Scope はそもそもスケールを持てません。"),
        dict(d="Pipeline Development", en="Which call confirms that a prim is a Scope?", ja="プリムが Scope か確かめる呼び出しは？", o=[["prim.IsA(UsdGeom.Scope)", ""], ["prim.HasAPI(UsdGeom.Scope)", ""], ["prim.GetMetadata('scope')", ""], ["UsdGeom.Scope.Apply(prim)", ""]], a=0, x="Scope は IsA スキーマ。HasAPI は API スキーマ用。"),
        dict(d="Data Modeling", en="Which group is a good fit for a Scope?", ja="Scope に向いているグループは？", o=[["A robot arm whose joints rotate", "関節が回転するロボットアーム"], ["A room whose furniture must be rotated together", "家具を一緒にまとめて回す部屋"], ["A folder-like group of materials", "マテリアルを入れるだけの入れ物"], ["An animated camera rig", "アニメーションするカメラリグ"]], a=2, x="変換が要らない整理目的なら Scope。"),
        dict(d="Debugging and Troubleshooting", en="A script calls UsdGeom.XformCommonAPI(scope_prim).SetTranslate(...) on a Scope and nothing moves. Why?", ja="Scope に XformCommonAPI で SetTranslate しても動かない。なぜ？", o=[["Scope is not Xformable, so it has no transform", "Scope は Xformable でなく変換を持たないから"], ["The Scope prim is currently inactive on the stage", "Scope がステージ上で非アクティブだから"], ["SetTranslate needs an explicit time code", "SetTranslate に時刻の指定が必要だから"], ["The layer is binary and cannot take edits", "バイナリのレイヤーは編集できないから"]], a=0, x="Scope は変換できない（IsA Xformable が False）。動かすなら Xform を使う。"),
    ],
    summary=[
        "Scope＝ジオメトリを持たないグループ用プリム（フォルダのようなもの）",
        "<b>変換できない</b>ので軽い。子の変換は正しく評価される",
        "ライブラリ・アクター・環境の区分けに使う",
        "ルートの Scope を非アクティブにすれば配下ごと外せる",
        "<code>UsdGeom.Scope.Define</code> / <code>prim.IsA(UsdGeom.Scope)</code>",
    ],
    new_terms="グループ化（Grouping）／非アクティブ化（Deactivate）／エントリーポイント（Entry point）",
    next="<p>第2部の2章目。次は <b>2-3 Xform</b> で、変換を持つグループを学びます。</p>",
)
