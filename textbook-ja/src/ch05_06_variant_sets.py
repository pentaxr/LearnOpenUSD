"""5-6 バリアントセット（Variant Sets）＋演習"""

BODY = r"""
<h3>バリアントセットの役割</h3>
<p>バリアントセット（Variant Sets）は、同じデータの<b>バリエーション（別の表現）</b>を定義し、<b>実行時に切り替えられる</b>ようにします。最も多い使い方は、<b>1つのアセット</b>を定義しつつ、その<b>複数の表現</b>を持たせることです。</p>
<p>例：複数の衣装を持つキャラクター。バリアントセットで「このショットではどの衣装か」を制御すれば、キャラクターと衣装を別々に管理して、組み合わせが必要になるたびに組み立てる手間がなくなります。</p>
<ul>
<li>バリアントセットはバリエーションの<b>コントローラー</b>。バリエーションを<b>バリアント（Variant）</b>と呼ぶ</li>
<li>ステージに合成されるのは、<b class="k">選択されたバリアントのオピニオンだけ</b></li>
<li>バリアントセットが何を制御するかは作者が決める。ルールはないが、<b>範囲を絞る</b>と、利用者が中身を知らずに選んでも結果が予測しやすい</li>
<li>バリアントセットはプリムに付け、バリアントはそのプリムと<b>子孫</b>を操作できる</li>
</ul>

<h3>バリアントができること</h3>
<table>
<tr><th>できること</th><th>例</th></tr>
<tr><td>プリムや子孫のプロパティを<b>疎に上書き</b></td><td>キューブのマテリアルの diffuseColor を青／緑に</td></tr>
<tr><td>新しい<b>子孫プリムを定義</b></td><td>あるバリアントは Cube 1つ、別のは2つ</td></tr>
<tr><td>そのバリアントの中だけにある<b>新しい合成アーク</b>を書く</td><td>マテリアルのレイヤーから青い／緑のマテリアルを参照</td></tr>
</table>

<h3>いつ・なぜ使う？</h3>
<ul>
<li>1つのバリアントセットで1組の選択肢（例：キューブのマテリアル）を制御する</li>
<li>目的の違う<b>複数のバリアントセット</b>を別々に制御して、多くの組み合わせを作る。よくあるのは<b>ジオメトリ用</b>と<b>シェーディング用</b>のバリアントセット</li>
<li>例：帽子「あり／なし」×「乾いた／濡れた」で4通り</li>
</ul>
<div class="box warn"><span class="lbl">組み合わせは「タダ」ではない</span>各組み合わせのデータを用意する必要がある。①使われない組み合わせ（帽子なしで濡れたキャラ）を作りすぎる、②一部の組み合わせのデータを作らず、利用者が動かない組み合わせを選んでしまう（悪い UX）、の2つのリスクがある。</div>

<h3>設計の考慮：切り替えの重さ</h3>
<div class="cols2">
<div class="box tip"><span class="lbl">軽い切り替え</span><b>値の解決だけ</b>に影響する：<br>・<b>属性の値</b>を変える（色、数値）<br>・<b>可視性（visibility）</b>を変える<br>合成インデックスは同じまま、最終値だけが変わる。</div>
<div class="box warn"><span class="lbl">重い切り替え</span><b>合成の構造</b>を変える：<br>・<b>リファレンスのパス</b>を変える<br>・<b>アクティブ化</b>のオピニオンを変える<br>合成インデックスの一部を作り直す必要がある。</div>
</div>
<p>頻繁に切り替える選択肢は属性の上書きや可視性で作り、構造の変更（参照の差し替え・アクティブ化）は切り替えが少ないときや柔軟さに見合うときに使います。<b>可視性は描画だけの概念で合成に影響しない</b>が、<b>アクティブ化はプリムを合成するかどうか</b>を決める——だから可視性の切り替えのほうが速いのです。</p>

<h3>演習のポイント</h3>
<ul>
<li>usdview で World を選び、<b>Meta Data</b> タブの「color variant」のドロップダウンで切り替える。Shader の <code>inputs:diffuseColor</code> が (0,0,1)↔(1,0,0) に変わる＝<b>疎な上書き</b></li>
<li>variant_sets_define.usd：CubeStack の「Count variant」で<b>プリムの数</b>が変わる（工場の棚の段数を変える用途）</li>
<li>variant_sets_add_arcs.usd：CubeMaterial が <code>materials.usd</code> の <code>/Looks/Red</code> などを<b>参照</b>していて、バリアントでその参照先が変わる</li>
<li>街灯の演習：<code>lights</code> バリアントセットに <code>on</code> / <code>off</code> を足し、各バリアントの編集コンテキストで <code>toggle_lights()</code>（ライトの強さとマテリアルの発光色を設定）を呼ぶ</li>
</ul>
<div class="box tip"><span class="lbl">usdview のコツ</span>マテリアルの色の変化を見やすくするには <b>Display &gt; Selection Highlighting &gt; Never</b> で選択のハイライトを消す。</div>
"""

CH = dict(
    id="5-6", part=5, title="バリアントセット", title_en="Variant Sets",
    domains=["comp", "agg", "model"],
    sources=[("What Are Variant Sets?", "creating-composition-arcs/variant-sets/what-are-variant-sets.html"), ("Exercise: Working With Variant Sets", "creating-composition-arcs/variant-sets/working-with-variant-sets.html")],
    learn=[
        "バリアントセット＝実行時に切り替えられるバリエーション。選択されたバリアントだけが合成される",
        "バリアントができる3つのこと（疎な上書き・プリム定義・新しいアーク）",
        "ジオメトリ用とシェーディング用など複数のセット。組み合わせのコスト",
        "軽い切り替え（値・可視性）と重い切り替え（参照・アクティブ化）",
        "演習：街灯に lights の on / off バリアントを作る",
    ],
    body=BODY,
    examples=[
        dict(title="演習：街灯の lights バリアント", run=True, py='''
from pxr import Usd, UsdGeom, UsdLux, UsdShade, Sdf, Gf

stage = Usd.Stage.CreateNew("street_lamp_dbl_vset.usda")
root = UsdGeom.Xform.Define(stage, "/World").GetPrim()
stage.SetDefaultPrim(root)
light = UsdLux.SphereLight.Define(stage, "/World/StreetLamp/Light")
mat = UsdShade.Material.Define(stage, "/World/StreetLamp/Looks/Bulb")
shader = UsdShade.Shader.Define(stage, "/World/StreetLamp/Looks/Bulb/Shader")
shader.CreateIdAttr("UsdPreviewSurface")

def toggle_lights(on):
    """ライトの強さとマテリアルの発光色を設定"""
    light.CreateIntensityAttr().Set(5000.0 if on else 0.0)
    shader.CreateInput("emissiveColor", Sdf.ValueTypeNames.Color3f).Set(
        Gf.Vec3f(1, 0.8, 0.5) if on else Gf.Vec3f(0, 0, 0))

# Part 1：空のバリアントセット
vset = root.GetVariantSets().AddVariantSet("lights")
vset.AddVariant("on")
vset.AddVariant("off")
# Part 2・3：各バリアントの中身
vset.SetVariantSelection("on")
with vset.GetVariantEditContext():
    toggle_lights(True)
vset.SetVariantSelection("off")
with vset.GetVariantEditContext():
    toggle_lights(False)
stage.Save()

for sel in ("on", "off"):
    vset.SetVariantSelection(sel)
    print(sel, "intensity:", light.GetIntensityAttr().Get(),
          "emissive:", shader.GetInput("emissiveColor").Get())
''', usda_title="street_lamp_dbl_vset.usda（抜粋）", usda='''
def Xform "World" (
    # 現在の選択
    variants = {
        string lights = "off"
    }
    prepend variantSets = "lights"
)
{
    variantSet "lights" = {
        "off" {
            # off のときだけの疎な上書き
            over "StreetLamp"
            {
                over "Light"
                {
                    float inputs:intensity = 0
                }
            }
        }
        "on" {
            over "StreetLamp"
            {
                over "Light"
                {
                    float inputs:intensity = 5000
                }
            }
        }
    }
}
'''),
        dict(title="プリムの定義とアークをバリアントに入れる", run=True, files={"materials.usda": '#usda 1.0\ndef Scope "Looks"\n{\n    def Material "Red"\n    {\n        custom color3f tint = (1, 0, 0)\n    }\n    def Material "Green"\n    {\n        custom color3f tint = (0, 1, 0)\n    }\n}\n'}, py='''
from pxr import Usd, UsdGeom

stage = Usd.Stage.CreateInMemory()
stack = UsdGeom.Xform.Define(stage, "/World/CubeStack").GetPrim()

# Count バリアント：プリムを定義する
count = stack.GetVariantSets().AddVariantSet("count")
for n in (1, 2, 3):
    count.AddVariant(str(n))
    count.SetVariantSelection(str(n))
    with count.GetVariantEditContext():
        for i in range(n):
            UsdGeom.Cube.Define(stage, f"/World/CubeStack/Cube_{i}")

# color バリアント：バリアントの中にリファレンスを書く
mat = stage.DefinePrim("/World/CubeStack/CubeMaterial")  # バリアントセットを持つプリムの子孫に
color = stack.GetVariantSets().AddVariantSet("color")
for c in ("Red", "Green"):
    color.AddVariant(c)
    color.SetVariantSelection(c)
    with color.GetVariantEditContext():
        mat.GetReferences().AddReference("./materials.usda", f"/Looks/{c}")

for n in ("1", "3"):
    count.SetVariantSelection(n)
    print("count", n, "->", [c.GetName() for c in stack.GetChildren() if c.GetName().startswith("Cube_")])
for c in ("Red", "Green"):
    color.SetVariantSelection(c)
    print("color", c, "-> tint", mat.GetAttribute("tint").Get())
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>prim.GetVariantSets().AddVariantSet(name)</code></td><td>バリアントセットを作る（Usd.VariantSet）</td></tr>
<tr><td><code>vset.AddVariant(name)</code></td><td>バリアントを足す</td></tr>
<tr><td><code>vset.SetVariantSelection(name)</code></td><td>選ぶ（編集コンテキストの対象にもなる）</td></tr>
<tr><td><code>with vset.GetVariantEditContext():</code></td><td>選択中のバリアントの中に書く</td></tr>
<tr><td>usdview の Meta Data タブ</td><td>バリアントのドロップダウンで切り替え</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="raw", title="⚖️ 軽い？重い？バリアントの切り替え", desc="バリアントで変える内容を選ぶと、合成インデックスを作り直すかどうかを表示します。",
             html="""<div class="chips" id="vwM"><button type="button" data-v="0">色（属性値）</button><button type="button" data-v="1">visibility</button><button type="button" data-v="2">参照先の差し替え</button><button type="button" data-v="3">active の切り替え</button></div><div class="log" id="vwO"></div>""",
             js="""{const R=[['軽い','値の解決だけ。合成インデックスはそのまま。'],['軽い','可視性は描画だけの概念で、合成に影響しない。'],['重い','何が参照されるかが変わる→合成インデックスの一部を作り直す。'],['重い','プリムを合成するかどうかが変わる→合成の構造が変わる。']];let m=0;const O=document.getElementById('vwO');
const d=()=>{document.querySelectorAll('#vwM button').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.v===m));O.innerHTML='<b style="color:'+(R[m][0]==='軽い'?'#2f9e44':'#e03131')+'">'+R[m][0]+'</b>：'+R[m][1]+(m>1?'<br><span class="small">頻繁な切り替えには不向き。</span>':'<br><span class="small">頻繁に切り替える選択肢に向く。</span>')};
document.getElementById('vwM').addEventListener('click',e=>{const b=e.target.closest('button');if(b){m=+b.dataset.v;d()}});d();}"""),
    ],
    cards=[
        ["Variant Set", "バリアントセット", "バリエーションのコントローラー。"],
        ["Variant", "バリアント", "1つのバリエーション。選ばれたものだけが合成される。"],
        ["Geometric variant set", "ジオメトリ用バリアントセット", "形の違いを制御するセット。"],
        ["Shading variant set", "シェーディング用バリアントセット", "マテリアルの違いを制御するセット。"],
        ["Lightweight switch", "軽い切り替え", "値の解決だけに影響（属性値・可視性）。"],
        ["Heavyweight switch", "重い切り替え", "合成の構造が変わる（参照・アクティブ化）。"],
        ["Visibility", "可視性", "描画だけの概念。合成には影響しない。"],
    ],
    traps=[
        ("選択されたものだけ", "選択されていないバリアントのオピニオンは合成されない。"),
        ("子孫まで操作できる", "バリアントセットを付けたプリムとその子孫を、上書き・定義・アーク追加できる。"),
        ("可視性 vs アクティブ化", "visibility は軽い（合成不変）、active は重い（合成が変わる）。"),
        ("組み合わせ爆発", "セットを増やしすぎると使われない組み合わせや動かない組み合わせが増える。"),
        ("範囲を絞る", "1つのセットが制御する内容を限定すると予測しやすい。"),
    ],
    quiz=[
        dict(d="Composition", en="Which opinions from a variant set are composed onto the stage?", ja="バリアントセットのどのオピニオンがステージに合成される？", o=[["All variants in the set, merged together", "セットの全バリアントを合わせたもの"], ["Only the selected variant's opinions", "選択されたバリアントのものだけ"], ["Always the first variant in the set", "常にセットの最初のバリアント"], ["None, until the stage is flattened", "フラット化するまで何もない"]], a=1, x="Only opinions of the selected variant are composed on the stage."),
        dict(d="Composition", en="Which is NOT something a variant can do?", ja="バリアントにできないことは？", o=[["Change the stage's root layer subLayers", "ルートレイヤーの subLayers を変える"], ["Sparsely override properties on descendants", "子孫のプロパティを疎に上書きする"], ["Define new descendant prims", "子孫のプリムを新しく定義する"], ["Author new composition arcs inside the variant", "バリアント内に新しいアーク"]], a=0, x="バリアントはプリムと子孫の範囲。"),
        dict(d="Visualization", en="Which variant switch is lightweight because it only affects value resolution?", ja="値の解決だけに影響する軽い切り替えは？", o=[["Swapping which file a reference points to", "参照先ファイルの差し替え"], ["Changing which prims are active", "どのプリムがアクティブかの変更"], ["Adding new payloads to the prim", "プリムへのペイロードの追加"], ["Changing attribute values or visibility", "属性値や可視性の変更"]], a=3, x="the stage's composition index remains the same."),
        dict(d="Composition", en="Why is toggling visibility faster than toggling activation in a variant?", ja="バリアントで visibility の切り替えが active より速いのは？", o=[["Visibility values are cached on disk", "可視性の値はディスクにキャッシュされる"], ["Activation always requires a payload", "アクティブ化には常にペイロードが要る"], ["Visibility doesn't change composition", "可視性は合成を変えない"], ["They cost the same, so neither is faster", "同じコストなので速さは変わらない"]], a=2, x="原典の note。"),
        dict(d="Content Aggregation", en="A character has 'hat/no hat' and 'dry/wet' variant sets. How many combinations?", ja="帽子あり／なし と 乾／濡れ のバリアントセット。組み合わせは？", o=[["2", ""], ["3", ""], ["8", ""], ["4", ""]], a=3, x="2 × 2。"),
        dict(d="Content Aggregation", en="What is a risk of adding many variant sets?", ja="バリアントセットを増やしすぎるリスクは？", o=[["Variants stop composing beyond a limit", "上限を超えると合成されなくなる"], ["Unused or broken combinations hurt usability", "不要・壊れた組み合わせで使いにくい"], ["The layer is forced into binary format", "レイヤーがバイナリ形式に強制される"], ["References inside the variants break on switching", "切り替えるとバリアント内のリファレンスが壊れる"]], a=1, x="combinations are not free."),
        dict(d="Pipeline Development", en="In the street lamp exercise, what must happen before calling toggle_lights(True) inside GetVariantEditContext()?", ja="街灯の演習で、GetVariantEditContext() 内で toggle_lights(True) を呼ぶ前に必要なことは？", o=[["vset.SetVariantSelection('on')", ""], ["stage.GetRootLayer().Save()", ""], ["vset.ClearVariantSelection()", ""], ["root.SetActive(False)", ""]], a=0, x="選んでから編集コンテキスト。"),
        dict(d="Debugging and Troubleshooting", en="In usdview, where do you switch a prim's variant selection?", ja="usdview でバリアント選択を切り替える場所は？", o=[["The Layer Stack tab of the prim", "プリムの Layer Stack タブ"], ["The Composition tab of the prim", "プリムの Composition タブ"], ["The Meta Data tab's variant dropdown", "Meta Data タブのドロップダウン"], ["The render settings dialog's variant list", "レンダー設定ダイアログのバリアント一覧"]], a=2, x="演習の手順 4。"),
        dict(d="Composition", en="In variant_sets_add_arcs.usd, how does the color variant change the material?", ja="variant_sets_add_arcs.usd で color バリアントはどうマテリアルを変える？", o=[["By overriding diffuseColor directly in each variant", "各バリアントで diffuseColor を直接上書きする"], ["By referencing a different material in each variant", "各バリアントで別のマテリアルを参照する"], ["By muting the layer that holds the other colors", "ほかの色を持つレイヤーをミュートする"], ["By inheriting from a different class per variant", "バリアントごとに別のクラスを継承する"]], a=1, x="アークをバリアントの中に書く例（重い切り替え）。"),
    ],
    summary=[
        "バリアントセット＝実行時に切り替えるバリエーション。選択されたものだけ合成",
        "疎な上書き・プリムの定義・新しいアークをバリアントの中に書ける",
        "ジオメトリ用・シェーディング用など複数のセット。組み合わせはタダではない",
        "軽い（属性値・可視性）／重い（参照・アクティブ化）切り替えを意識して設計",
        "AddVariantSet → AddVariant → SetVariantSelection → GetVariantEditContext",
    ],
    new_terms="軽い切り替え（Lightweight switch）／重い切り替え（Heavyweight switch）",
    next="<p>第5部の6章目。次は <b>5-7 inherits（継承）</b>です。</p>",
)
