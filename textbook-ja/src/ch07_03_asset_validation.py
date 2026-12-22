"""7-3 アセット検証（Asset Validation）＋演習"""
import importlib.util
from pathlib import Path
_s = importlib.util.spec_from_file_location("_obj2usd", Path(__file__).with_name("_obj2usd.py"))
O = importlib.util.module_from_spec(_s); _s.loader.exec_module(O)

BODY = r"""
<h3>なぜ検証が必要か</h3>
<p>データ交換の実装には、通常のユニットテストや自動テストを用意すべきですが、それだけでは足りません。USD を学びながら開発していることもあるでしょう。<b>品質が良く、準拠した（compliant）USD</b> を書けているかをどう確かめるか — そこで <b class="k">usdchecker</b> の出番です。</p>
<ul>
<li>usdchecker は OpenUSD 付属のコマンドラインツール群（<b>USD Toolset</b>）の1つ</li>
<li>USD ステージや <b>USDZ パッケージ</b>を、定義されたルールで検証する</li>
<li>アセットが<b>正しく交換でき、Hydra で正しく描画できる</b>ことの最良の保証を与える</li>
</ul>

<h3>Omniverse Asset Validator</h3>
<p>usdchecker をベースに GUI を加えたもの。次を備えます：ユーザーインターフェース／コマンドラインインターフェース／Python API／<b>検証失敗の自動修正</b>／<b>新しいルールの追加</b>。</p>

<h3>演習：usdchecker で obj2usd を改善する</h3>
<figure class="diagram">
<svg viewBox="0 0 340 130" role="img" aria-label="エラーが減っていく流れ">
 <g font-size="11" text-anchor="middle">
  <rect x="6" y="10" width="100" height="70" rx="10" fill="#fff5f5" stroke="#e03131"/><text x="56" y="32" font-weight="700" fill="#e03131">3 errors</text><text x="56" y="50" fill="#1d2330" font-size="10">upAxis</text><text x="56" y="64" fill="#1d2330" font-size="10">metersPerUnit</text><text x="56" y="76" fill="#1d2330" font-size="10">defaultPrim</text>
  <rect x="120" y="10" width="100" height="70" rx="10" fill="#fff9db" stroke="#f08c00"/><text x="170" y="32" font-weight="700" fill="#f08c00">1 error</text><text x="170" y="56" fill="#1d2330" font-size="10">defaultPrim</text>
  <rect x="234" y="10" width="100" height="70" rx="10" fill="#ebfbee" stroke="#2f9e44"/><text x="284" y="32" font-weight="700" fill="#2f9e44">0 errors</text><text x="284" y="56" fill="#1d2330" font-size="10">準拠したアセット</text>
  <text x="113" y="104" fill="#5b6475" font-size="10">抽出で修正</text><text x="227" y="104" fill="#5b6475" font-size="10">変換で修正（7-4）</text>
  <path d="M106 45 L118 45 M220 45 L232 45" stroke="#495057" stroke-width="2"/>
 </g>
</svg>
<figcaption>図1　usdchecker の指摘を、抽出と変換のどちらで直すか</figcaption>
</figure>
<ol>
<li>新しく変換した shapes.usda に usdchecker をかけると、<b>ステージメタデータ</b>に関する3つのエラー：<code>upAxis</code> がない、<code>metersPerUnit</code> がない、<code>defaultPrim</code> がない</li>
<li><code>upAxis</code> と単位は<b>抽出フェーズの見落とし</b>なのでコンバーターで直す。OBJ の仕様では<b>Y が上</b>なのでそのまま写す。OBJ は<b>単位がない</b>ので、コンバーターの妥当な既定として<b>メートル</b>を選ぶ</li>
<li>このメタデータ用の API は <code>Usd.Stage</code> ではなく <b><code>UsdGeom</code></b> にある（<code>UsdGeom.SetStageUpAxis</code>, <code>UsdGeom.SetStageMetersPerUnit</code>）</li>
<li>再実行すると残りは1つ。<code>defaultPrim</code> は<b>変換フェーズ</b>で扱う方が良い（7-4）</li>
</ol>
<div class="box note"><span class="lbl">補足：usd-core で同じ検証をする</span>pip の usd-core には usdchecker コマンドが含まれていませんでした。代わりに、新しい OpenUSD が持つ検証フレームワーク <code>UsdValidation</code> を Python から使い、<code>usdGeomValidators:StageMetadataChecker</code> などのバリデーターで同じ3つのエラーが出ることを確かめています（下の実行例）。</div>
"""

SETUP = O.HEAD + O.transform() + O.MAIN + O.VALIDATE

CH = dict(
    id="7-3", part=7, title="アセット検証", title_en="Asset Validation",
    domains=["dx", "dbg", "pipe"],
    sources=[("Asset Validation", "data-exchange/asset-validation/index.html"), ("What Is Asset Validation?", "data-exchange/asset-validation/what-is-asset-validation.html"), ("Exercise: Asset Validation and Testing", "data-exchange/asset-validation/exercise-asset-validation-testing.html")],
    learn=[
        "usdchecker の役割（USD Toolset、USDZ、Hydra での描画の保証）",
        "Omniverse Asset Validator の機能",
        "演習：3つのメタデータエラーを、抽出と変換で直す",
        "upAxis・metersPerUnit の API は UsdGeom にある",
    ],
    body=BODY,
    examples=[
        dict(title="演習 1：変換したアセットを検証する（修正前）", run=True, files=O.FILES, setup=SETUP,
             py=O.extract(geometry=True, materials=True, metadata=False) + O.run() + '''
validate(stage)
''', note="usdchecker shapes.usda に相当する検証を UsdValidation で実行しています（補足）。",
             usda_title="usdchecker のコマンド", usda='''
# Linux（原典の演習フォルダ）
./scripts/usdchecker.sh ./data_exchange/shapes.usda
# Windows
.\\scripts\\usdchecker.bat .\\data_exchange\\shapes.usda
'''),
        dict(title="演習 2：抽出で upAxis と metersPerUnit を書く", run=True, files=O.FILES, setup=SETUP,
             py=O.extract(geometry=True, materials=True, metadata=True) + O.run() + '''
print("upAxis:", UsdGeom.GetStageUpAxis(stage), "metersPerUnit:", UsdGeom.GetStageMetersPerUnit(stage))
validate(stage)
''', usda_title="shapes.usda（レイヤーメタデータ）", usda='''
#usda 1.0
(
    # 単位のない OBJ → 妥当な既定としてメートル
    metersPerUnit = 1
    # OBJ の仕様は Y が上
    upAxis = "Y"
)
'''),
        dict(title="補足：どのバリデーターが用意されているか", run=True, py='''
from pxr import UsdValidation
registry = UsdValidation.ValidationRegistry()
names = sorted(m.name for m in registry.GetAllValidatorMetadata())
print(len(names), "validators, e.g.")
for n in names:
    if "Metadata" in n or "Binding" in n or "Encapsulation" in n:
        print(" ", n)
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API・ツール早見表</span><div class="scroll-x"><table>
<tr><th>API / ツール</th><th>何をする</th></tr>
<tr><td><code>usdchecker file.usda</code></td><td>ステージや USDZ をルールで検証（USD Toolset）</td></tr>
<tr><td><code>UsdGeom.SetStageUpAxis(stage, UsdGeom.Tokens.y)</code></td><td>upAxis を書く</td></tr>
<tr><td><code>UsdGeom.SetStageMetersPerUnit(stage, UsdGeom.LinearUnits.meters)</code></td><td>単位を書く</td></tr>
<tr><td><code>UsdValidation.ValidationRegistry()</code></td><td>バリデーターの登録簿（補足）</td></tr>
<tr><td><code>UsdValidation.ValidationContext(validators).Validate(stage)</code></td><td>Python から検証（補足）</td></tr>
<tr><td>Omniverse Asset Validator</td><td>GUI・CLI・Python API・自動修正・ルール追加</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="raw", title="🩺 usdchecker の指摘をどこで直す？", desc="エラーを選ぶと、どのフェーズで直すのが良いかを表示します。",
             html="""<div class="chips" id="vcM"><button type="button" data-v="0">MissingUpAxisMetadata</button><button type="button" data-v="1">MissingMetersPerUnitMetadata</button><button type="button" data-v="2">MissingDefaultPrim</button></div><div class="log" id="vcO"></div>""",
             js="""{const R=[['抽出フェーズ','OBJ の仕様は Y が上。ソースの事実なので直接写す：<code>UsdGeom.SetStageUpAxis(stage, UsdGeom.Tokens.y)</code>'],['抽出フェーズ','OBJ は単位なし。コンバーターの既定としてメートル：<code>UsdGeom.SetStageMetersPerUnit(stage, UsdGeom.LinearUnits.meters)</code>'],['変換フェーズ','OBJ にはシーンのルートがない。ソースと異なる構造（/World の下へまとめる）なので変換で：<code>set_default_prim(stage)</code>（7-4）']];
const O=document.getElementById('vcO');document.getElementById('vcM').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;document.querySelectorAll('#vcM button').forEach(x=>x.setAttribute('aria-pressed',x===b));const r=R[+b.dataset.v];O.innerHTML='<b>'+r[0]+'</b>：'+r[1]});}"""),
    ],
    cards=[
        ["usdchecker", "usdchecker", "USD Toolset の検証ツール。ステージや USDZ をルールで検査。"],
        ["USD Toolset", "USD ツールセット", "OpenUSD 付属のコマンドラインツール群（usdcat, usdchecker など）。"],
        ["Compliant", "準拠した", "交換・Hydra での描画に問題がないこと。"],
        ["Omniverse Asset Validator", "アセットバリデーター", "usdchecker ベース。GUI・自動修正・ルール追加。"],
        ["Stage metadata", "ステージメタデータ", "upAxis・metersPerUnit・defaultPrim など。"],
        ["UsdValidation", "UsdValidation", "新しい検証フレームワーク（補足）。"],
    ],
    traps=[
        ("API の場所", "upAxis・metersPerUnit の設定は <code>Usd.Stage</code> ではなく <code>UsdGeom</code> の関数。"),
        ("OBJ は Y-up・単位なし", "Y-up はそのまま写す。単位はメートルを既定に。"),
        ("defaultPrim は変換で", "OBJ にないルートを作るのは構造の変更なので変換フェーズ。"),
        ("テストだけでは不十分", "ユニットテストに加えて usdchecker で準拠を確かめる。"),
        ("USDZ も検証できる", "usdchecker はステージだけでなく USDZ パッケージも検証する。"),
    ],
    quiz=[
        dict(d="Debugging and Troubleshooting", en="What does usdchecker do?", ja="usdchecker は何をする？", o=[["Checks a stage or USDZ against interchange rules", "ステージや USDZ を交換性のルールで検査する"], ["Converts OBJ and other formats into USD layers", "OBJ などの形式を USD のレイヤーに変換する"], ["Flattens a stage's layer stack into one file", "ステージのレイヤースタックを1ファイルにまとめる"], ["Renders thumbnail images for every asset it finds", "見つけたアセットごとにサムネイル画像を描く"]], a=0, x=""),
        dict(d="Debugging and Troubleshooting", en="usdchecker reports missing upAxis, metersPerUnit, and defaultPrim for an obj2usd output. Which are best fixed in the extraction phase?", ja="obj2usd の出力に upAxis・metersPerUnit・defaultPrim の欠落。抽出フェーズで直すべきは？", o=[["defaultPrim, but neither unit", "defaultPrim だけ（単位は除く）"], ["All three of them together", "3つすべて"], ["None; fix all in transform", "どれも違う（すべて変換で）"], ["upAxis and metersPerUnit", "upAxis と metersPerUnit"]], a=3, x="defaultPrim は変換フェーズで。"),
        dict(d="Pipeline Development", en="Where is the API for setting upAxis and metersPerUnit found?", ja="upAxis と metersPerUnit を設定する API はどこにある？", o=[["Usd.Stage (stage.SetUpAxis, stage.SetUnits)", "Usd.Stage（stage.SetUpAxis など）"], ["Sdf.Layer (layer.SetUpAxis, layer.SetUnits)", "Sdf.Layer（layer.SetUpAxis など）"], ["UsdGeom (SetStageUpAxis, SetStageMetersPerUnit)", "UsdGeom（SetStageUpAxis など）"], ["UsdShade (SetStageUpAxis, SetStageUnits)", "UsdShade（SetStageUpAxis など）"]], a=2, x=""),
        dict(d="Data Exchange", en="OBJ is unitless. What linear unit does the obj2usd exercise choose?", ja="OBJ は単位なし。obj2usd の演習が選ぶ単位は？", o=[["Centimeters, as in most DCCs", "センチ（多くの DCC と同じ）"], ["Meters, as a sensible default", "メートル（妥当な既定）"], ["Inches, as in the OBJ spec", "インチ（OBJ 仕様どおり）"], ["None; it is left unset", "なし（設定しない）"]], a=1, x=""),
        dict(d="Data Exchange", en="Which axis does the OBJ specification state is up?", ja="OBJ の仕様で上方向の軸は？", o=[["Z", ""], ["X", ""], ["Y", ""], ["Undefined", "未定義"]], a=2, x=""),
        dict(d="Debugging and Troubleshooting", en="Which features does Omniverse Asset Validator add on top of usdchecker?", ja="Omniverse Asset Validator が usdchecker に加える機能は？", o=[["A UI, CLI, Python API, auto-fixes and custom rules", "UI・CLI・Python・自動修正・独自ルール"], ["Path-traced rendering of each validated asset", "検証したアセットのパストレース描画"], ["Conversion between formats, and nothing else", "形式の変換だけ（ほかの機能はない）"], ["Version control and a history view for each layer", "レイヤーごとのバージョン管理と履歴表示"]], a=0, x=""),
        dict(d="Debugging and Troubleshooting", en="usdchecker is part of which collection?", ja="usdchecker はどれに含まれる？", o=[["The Hydra render delegate plugins", "Hydra のレンダーデリゲートのプラグイン"], ["The USD Toolset of command-line tools", "コマンドラインツールの USD Toolset"], ["The UsdShade schema domain module", "UsdShade スキーマドメインのモジュール"], ["The Kind registry plugin set for usdview", "usdview 用の Kind レジストリのプラグイン群"]], a=1, x=""),
        dict(d="Pipeline Development", en="Besides unit tests, why run usdchecker in a data exchange pipeline?", ja="ユニットテストに加えて usdchecker を使う理由は？", o=[["To make the conversion itself run faster", "変換処理そのものを速くするため"], ["To generate documentation for the exporter", "エクスポーターの文書を生成するため"], ["To compress the output files on disk", "出力ファイルをディスク上で圧縮するため"], ["To verify the code writes good, compliant USD", "準拠した良い USD か確かめるため"]], a=3, x=""),
    ],
    summary=[
        "usdchecker（USD Toolset）でステージや USDZ を検証。交換性と Hydra での描画を保証",
        "Omniverse Asset Validator：GUI・CLI・Python API・自動修正・ルール追加",
        "upAxis（OBJ は Y）と metersPerUnit（OBJ は単位なし→メートル）は抽出で直す",
        "API は <code>UsdGeom.SetStageUpAxis / SetStageMetersPerUnit</code>",
        "defaultPrim は変換フェーズで（次章）",
    ],
    new_terms="準拠（Compliant）／USD ツールセット（USD Toolset）",
    next="<p>第7部の3章目。次は第7部の最後 <b>7-4 データ変換（Data Transformation）</b>です。</p>",
)
