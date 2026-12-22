"""4-6 アセット情報（Asset Info）"""

BODY = r"""
<h3>アセット情報とは</h3>
<p>アセット情報（Asset Info）は、シーン記述が<b>どこから来たか（来歴・provenance）</b>を記録する<b>メタデータの辞書</b> <code>assetInfo</code> です。アセット管理システムからプリムを公開するとき、名前・リビジョン・見つけ方を刻印します。</p>
<div class="box warn"><span class="lbl">最重要ポイント</span>assetInfo は<b class="k">記述的（descriptive）であって機能的（functional）ではない</b>。書いてもリファレンスが動くようになるわけでも、USD が何かを読み込むわけでもない。各パイプラインが同じ情報のために独自の決まりを作らなくて済む、標準の置き場所。</div>
<p>合成されたステージは「データが何か」は教えてくれますが、「どのアセットのどの公開リビジョンか」は教えてくれません。チームや組織をまたいでアセットが動くとき、アセット情報がその答えをデータと一緒に運びます。</p>

<h3>しくみ</h3>
<ul>
<li><code>UsdObject</code> で定義されている → <b>プリムにもプロパティにも</b>書ける</li>
<li>ほかの辞書メタデータと同じく、任意のキーを入れられ、プリムと一緒に合成される</li>
</ul>
<table>
<tr><th>キー</th><th>型</th><th>意味</th></tr>
<tr><td><code>identifier</code></td><td>asset</td><td>このコンテンツの出どころのアセットパス</td></tr>
<tr><td><code>name</code></td><td>string</td><td>アセットデータベースでの名前</td></tr>
<tr><td><code>version</code></td><td>string</td><td>公開されたリビジョン</td></tr>
<tr><td><code>payloadAssetDependencies</code></td><td>asset[]</td><td>事前計算した依存関係。ペイロードを読まずに調べられる</td></tr>
</table>
<ul>
<li>この4つには <b><code>Usd.ModelAPI</code></b> から型つきでアクセスできる</li>
<li><code>identifier</code> は本物の asset 型なので、リファレンスのパスと同じく<b>アセット解決</b>に参加し、相対パスは書いたレイヤー基準になる</li>
<li><code>payloadAssetDependencies</code> は性能の問題を解く：依存関係をたどるには普通ペイロードを読む必要があるが、インターフェースのプリムに依存リストを持ち上げておけば読まずに済む（第6部の<b>ロフティング</b>と同じ考え方）</li>
</ul>

<h3>合成のされ方</h3>
<p>辞書メタデータは<b class="k">キーごとに合成</b>されます。下流のレイヤーが <code>version</code> だけを書けば、<code>version</code> だけが上書きされ、参照先のほかのキーは残ります。だからショットのレイヤーで、アセットの身元を書き直さずにバージョンだけを上げられます。</p>
<figure class="diagram">
<svg viewBox="0 0 340 140" role="img" aria-label="assetInfo のキーごとの合成">
 <g font-size="11">
  <rect x="10" y="10" width="150" height="80" rx="8" fill="#f8f9fa" stroke="#adb5bd"/>
  <text x="85" y="27" text-anchor="middle" font-weight="700" fill="#1d2330">chair_a.usda（弱）</text>
  <text x="20" y="45" fill="#1d2330" font-family="monospace" font-size="10">name = chair_a</text>
  <text x="20" y="60" fill="#1d2330" font-family="monospace" font-size="10">version = v003</text>
  <text x="20" y="75" fill="#1d2330" font-family="monospace" font-size="10">department = set_dress</text>
  <rect x="180" y="10" width="150" height="80" rx="8" fill="#e7f5ff" stroke="#1c7ed6"/>
  <text x="255" y="27" text-anchor="middle" font-weight="700" fill="#1d2330">scene.usda（強）</text>
  <text x="190" y="60" fill="#1c7ed6" font-family="monospace" font-size="10">version = v004</text>
  <rect x="60" y="100" width="220" height="34" rx="8" fill="#ebfbee" stroke="#76b900" stroke-width="2"/>
  <text x="170" y="114" text-anchor="middle" fill="#1d2330" font-size="10">合成結果：name=chair_a, version=<tspan fill="#1c7ed6" font-weight="700">v004</tspan>,</text>
  <text x="170" y="128" text-anchor="middle" fill="#1d2330" font-size="10">department=set_dress（残る）</text>
 </g>
</svg>
<figcaption>図1　version だけを上書きしても、ほかのキーは残る</figcaption>
</figure>
<div class="box note"><span class="lbl">注意</span>キーごとの合成は便利だが無料ではない。合成できる辞書メタデータは通常の属性より合成コストが高い（4-5）。assetInfo は本来の目的（アセットの身元）に使い、一般のユーザーデータにはカスタムプロパティを使う。</div>

<h3>Python での2つの入り口</h3>
<ul>
<li><code>Usd.ModelAPI</code>：4つの決まったキーの型つきアクセサー（<code>SetAssetIdentifier</code> / <code>SetAssetName</code> / <code>SetAssetVersion</code> …）</li>
<li><code>UsdObject</code>：辞書としての生アクセス。独自キーを書くときに使う</li>
<li><code>SetAssetInfoByKey</code> は<b>1つのキーだけ</b>を設定し、<code>SetAssetInfo</code> は<b>辞書全体を置き換える</b></li>
</ul>
<div class="box note"><span class="lbl">補足（実行確認済み）</span><code>SetAssetInfo({"version": "v004"})</code> で置き換わるのは<b>そのレイヤーの辞書</b>です。参照先の弱いレイヤーのキーは合成で引き続き見えました。同じレイヤー内に書いてあったほかのキーは消えるので、上書きには ByKey を使うのが安全です。</div>
"""

CHAIR = '''
from pxr import Usd, UsdGeom, Sdf

stage = Usd.Stage.CreateNew("chair_a.usda")
chair = UsdGeom.Xform.Define(stage, "/chair_a")
stage.SetDefaultPrim(chair.GetPrim())
UsdGeom.Cube.Define(stage, "/chair_a/Geometry")

# 決まった4キーは ModelAPI で
model = Usd.ModelAPI(chair.GetPrim())
model.SetAssetIdentifier(Sdf.AssetPath("asset://chairs/chair_a.usd"))
model.SetAssetName("chair_a")
model.SetAssetVersion("v003")
# 独自キーは辞書として
chair.GetPrim().SetAssetInfoByKey("department", "set_dress")
stage.Save()
'''

CH = dict(
    id="4-6", part=4, title="アセット情報", title_en="Asset Info",
    domains=["pipe", "agg", "model"],
    sources=[("Asset Info", "beyond-basics/asset-info.html")],
    learn=[
        "アセット情報（assetInfo）＝来歴を記録するメタデータ辞書",
        "記述的であって機能的ではない（何も読み込まない）",
        "決まったキー：identifier / name / version / payloadAssetDependencies",
        "辞書はキーごとに合成される → version だけ上書きできる",
        "<code>Usd.ModelAPI</code> と <code>SetAssetInfoByKey</code> / <code>SetAssetInfo</code> の違い",
    ],
    body=BODY,
    examples=[
        dict(title="例1：公開アセットにアセット情報を刻印", run=True, py=CHAIR + '''
print(chair.GetPrim().GetAssetInfo())
''', usda_title="chair_a.usda（抜粋）", usda='''
#usda 1.0
(
    defaultPrim = "chair_a"
)

def Xform "chair_a" (
    # assetInfo はプリムの辞書メタデータ
    assetInfo = {
        # 独自キー
        string department = "set_dress"
        # identifier は asset 型（@...@）
        asset identifier = @asset://chairs/chair_a.usd@
        string name = "chair_a"
        string version = "v003"
    }
)
{
    def Cube "Geometry"
    {
    }
}
'''),
        dict(title="例2・3：参照で運ばれ、version だけ上書きする", run=True, py=CHAIR + '''
scene = Usd.Stage.CreateNew("asset_info_scene.usda")
chair_1 = scene.DefinePrim("/World/Chair_1", "Xform")
chair_1.GetReferences().AddReference("./chair_a.usda")
print("Composed:", chair_1.GetAssetInfo())
print("HasAuthoredAssetInfo:", chair_1.HasAuthoredAssetInfo())

# version だけを上書き
chair_1.SetAssetInfoByKey("version", "v004")
composed = chair_1.GetAssetInfo()
print("version:", composed["version"], "| name:", composed["name"],
      "| department:", composed["department"])
print(scene.GetRootLayer().ExportToString())
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>Usd.ModelAPI(prim).SetAssetIdentifier(Sdf.AssetPath(...))</code></td><td>identifier</td></tr>
<tr><td><code>SetAssetName</code> / <code>SetAssetVersion</code></td><td>name / version</td></tr>
<tr><td><code>SetPayloadAssetDependencies</code></td><td>依存関係のリスト（補足）</td></tr>
<tr><td><code>prim.SetAssetInfoByKey(key, value)</code></td><td>1キーだけ設定</td></tr>
<tr><td><code>prim.SetAssetInfo(dict)</code></td><td>辞書全体を置き換え</td></tr>
<tr><td><code>prim.GetAssetInfo()</code> / <code>HasAuthoredAssetInfo()</code></td><td>合成結果／書かれているか</td></tr>
<tr><td><code>prim.ClearAssetInfoByKey(key)</code></td><td>キーを消す</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="layers", title="🏷️ assetInfo のキーごとの合成", desc="強いショットレイヤーの上書きを ON/OFF して、合成結果の辞書を見ます。",
             root="/World/Chair_1 の assetInfo（強い順）", rootFile="asset_info_scene.usda", base={"/World": "Xform", "/World/Chair_1": "Xform"},
             overCreates=False,
             layers=[
                 dict(file="asset_info_scene.usda（Local）", vals={"/World/Chair_1": {"version": "v004"}}),
                 dict(file="chair_a.usda（Reference）", vals={"/World/Chair_1": {"name": "chair_a", "version": "v003", "department": "set_dress"}}),
             ],
             note="version だけが強い側から来て、name と department は参照先から残ります。"),
    ],
    cards=[
        ["Asset Info", "アセット情報（assetInfo）", "来歴を記録する辞書メタデータ。記述的。"],
        ["Provenance", "来歴", "どのアセットのどのリビジョンから来たか。"],
        ["identifier", "identifier", "出どころのアセットパス。asset 型でアセット解決に参加。"],
        ["payloadAssetDependencies", "payloadAssetDependencies", "ペイロードを読まずに依存を調べるためのヒント。"],
        ["UsdModelAPI", "Usd.ModelAPI", "4キーの型つきアクセサーを持つ API。"],
        ["SetAssetInfoByKey", "SetAssetInfoByKey", "1キーだけ設定。ほかのキーを壊さない。"],
    ],
    traps=[
        ("記述的で機能的でない", "assetInfo を書いても参照は動かないし、何も読み込まれない。"),
        ("検証されない", "記録された version が実際に合成されたものと一致するかを USD は確かめない。書いたプロセス次第。"),
        ("キーごとに合成", "下流で version だけ書けば他のキーは残る。"),
        ("ByKey と全体置換", "SetAssetInfo はそのレイヤーの辞書を丸ごと置き換える。"),
        ("HasAuthoredAssetInfo の意味", "参照先で書かれていても True。「このレイヤーで書いたか」の判定ではない。"),
        ("プロパティにも書ける", "UsdObject で定義されているので、属性にも付けられる。"),
    ],
    quiz=[
        dict(d="Pipeline Development", en="What happens when you author assetInfo identifier on a prim?", ja="プリムに assetInfo の identifier を書くと何が起きる？", o=[["USD loads the asset named by the identifier", "識別子のアセットを USD が読み込む"], ["A reference arc to that asset is created", "そのアセットへのリファレンスが作られる"], ["Nothing functional; it only records provenance", "機能的には何も起きず、来歴を記録するだけ"], ["The prim is converted into a payload", "プリムがペイロードに変わる"]], a=2, x="assetInfo is descriptive, not functional."),
        dict(d="Content Aggregation", en="A shot layer authors only assetInfo version = 'v004' on a referenced chair with name and version. What is the composed result?", ja="ショットで version='v004' だけを書いた。参照先は name と version を持つ。合成結果は？", o=[["Only version = v004; name is dropped", "version=v004 だけ（name は消える）"], ["version = v003, since the asset is stronger", "version=v003（参照先が強い）"], ["An error, since the dictionaries conflict", "辞書が衝突してエラー"], ["version = v004, with name from the asset", "version=v004、name は参照先から"]], a=3, x="Dictionary metadata composes per key."),
        dict(d="Pipeline Development", en="Which assetInfo field lets tools inspect dependencies without loading payloads?", ja="ペイロードを読まずに依存関係を調べられる assetInfo のキーは？", o=[["payloadAssetDependencies", "payloadAssetDependencies"], ["identifier", "identifier"], ["version", "version"], ["name", "name"]], a=0, x="ロフティングと同じ考え方。"),
        dict(d="Pipeline Development", en="What is the difference between SetAssetInfoByKey and SetAssetInfo?", ja="SetAssetInfoByKey と SetAssetInfo の違いは？", o=[["None; the two calls are aliases", "違いはない（同じ関数の別名）"], ["ByKey sets one key; SetAssetInfo replaces all", "ByKey は1キー、もう一方は全体を置換"], ["ByKey works on properties only, not on prims", "ByKey はプロパティ専用でプリムには使えない"], ["SetAssetInfo merges; ByKey replaces all", "SetAssetInfo は統合、ByKey は全置換"]], a=1, x="原典 Working With Python。"),
        dict(d="Data Modeling", en="On which objects can assetInfo be authored?", ja="assetInfo を書けるのは？", o=[["Only on prims, never properties", "プリムだけ（プロパティは不可）"], ["Only on layers, as layer metadata", "レイヤーだけ（レイヤーメタデータ）"], ["Only on prims whose kind is a model", "kind がモデルのプリムだけ"], ["On prims and properties (UsdObject)", "プリムとプロパティ（UsdObject）"]], a=3, x="UsdObject はプリムとプロパティの基底。"),
        dict(d="Debugging and Troubleshooting", en="chair_1.HasAuthoredAssetInfo() returns True although the current layer authored nothing. Why?", ja="現在のレイヤーで何も書いていないのに HasAuthoredAssetInfo() が True。なぜ？", o=[["It is a known bug in HasAuthoredAssetInfo()", "HasAuthoredAssetInfo() の既知のバグ"], ["assetInfo is authored on every prim", "assetInfo は全プリムに書かれているから"], ["The check sees the referenced layer's opinion", "判定は参照先レイヤーの値も見るから"], ["The session layer authored it silently", "セッションレイヤーが黙って書いたから"]], a=2, x="このレイヤーが書いたかの判定には使えない。"),
        dict(d="Content Aggregation", en="How is a relative identifier path in assetInfo resolved?", ja="assetInfo の相対パスの identifier はどう解決される？", o=[["Relative to the current working directory", "カレントディレクトリ基準"], ["Anchored to the layer that authored it", "それを書いたレイヤー基準"], ["It is stored as text and never resolved", "文字列のまま保存され解決されない"], ["Relative to the stage's session layer", "ステージのセッションレイヤー基準"]], a=1, x="identifier は asset 型でアセット解決に参加する。"),
        dict(d="Pipeline Development", en="Does USD validate that the assetInfo version matches what actually composed?", ja="assetInfo の version が実際に合成されたものと一致するか USD は検証する？", o=[["No; it is only as reliable as its writer", "いいえ。書いたプロセス次第"], ["Yes, each time the stage is opened", "はい、ステージを開くたびに"], ["Only after usdchecker has been run on it", "usdchecker を実行した後だけ"], ["Only for prims that have payloads", "ペイロードを持つプリムだけ"]], a=0, x="It records a version, but it does not manage one."),
    ],
    summary=[
        "assetInfo＝来歴を記録する辞書メタデータ。記述的で機能的ではない",
        "identifier / name / version / payloadAssetDependencies（ModelAPI で型つき）",
        "キーごとに合成 → 下流で version だけ上げられる",
        "ByKey は1キー、SetAssetInfo は辞書全体を置換",
        "一般のユーザーデータはカスタムプロパティへ",
    ],
    new_terms="来歴（Provenance）／ロフティング（Lofting）",
    next="<p>第4部の6章目。次は <b>4-7 編集ターゲットとレイヤーミュート（Edit Targets &amp; Layer Muting）</b>です。</p>",
)
