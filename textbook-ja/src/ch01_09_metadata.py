"""1-9 メタデータ（Metadata）"""

BODY = r"""
<h3>何のためにあるのか</h3>
<p>「誰が作ったか」「このプリムはどの種類のモデルか」「このファイルの上方向はどちらか」のように、<b>時間で変わらない付帯情報</b>をシーンに添えたいことがあります。これをアトリビュートにすると、アニメーションの仕組みや描画の処理に巻き込まれ、読むのも遅くなります。メタデータは、こうした情報を<b>値1つだけ（時間サンプルなし）</b>で軽く持つための専用の置き場です。</p>

<h3>メタデータとは</h3>
<p>メタデータ（Metadata）は、プリム・プロパティ・レイヤーに付ける<b class="k">アニメーションできない（non-animatable）</b>追加情報の、名前と値の組の集まりです。プロパティに似ていますが、<b>スキーマやデータモデルを変えずに</b>、辞書（dictionary）の形で独自の情報や注釈を付けられます。</p>
<p>メタデータは主データとは別に保存され、独立して読み書きできます。ジオメトリやレンダリングに直接関係しない、次のような情報によく使います。</p>
<ul>
<li>作者の情報</li><li>作成・更新日</li><li>プロジェクト固有のデータ</li><li>注釈・メモ</li><li>レンダリングのヒントやフラグ</li>
</ul>
<p>シーン階層のさまざまなレベル（レイヤー・プリム・プロパティ）に付けられるので、全体に効くものも局所的なものも表せます。</p>

<figure class="diagram">
<svg viewBox="0 0 340 170" role="img" aria-label="レイヤー・プリム・プロパティのメタデータの位置">
 <g font-size="10.5" font-family="monospace">
  <rect x="8" y="8" width="324" height="154" rx="8" fill="#f8f9fa" stroke="#adb5bd"/>
  <text x="18" y="26" fill="#1d2330">#usda 1.0</text>
  <text x="18" y="42" fill="#7048e8">(  metersPerUnit = 0.01  )</text><text x="230" y="42" fill="#7048e8" font-family="sans-serif">← レイヤー</text>
  <text x="18" y="62" fill="#1d2330">def Xform "Robot" (</text>
  <text x="34" y="78" fill="#e8590c">customData = {...}</text><text x="230" y="78" fill="#e8590c" font-family="sans-serif">← プリム</text>
  <text x="18" y="94" fill="#1d2330">)</text><text x="18" y="110" fill="#1d2330">{</text>
  <text x="34" y="126" fill="#1d2330">double mass = 5 (</text>
  <text x="50" y="142" fill="#1c7ed6">doc = "kg"  )</text><text x="230" y="142" fill="#1c7ed6" font-family="sans-serif">← プロパティ</text>
  <text x="18" y="158" fill="#1d2330">}</text>
 </g>
</svg>
<figcaption>図1　メタデータは名前のあとの ( ) の中に書かれる</figcaption>
</figure>

<h3>メタデータ と アトリビュート の違い</h3>
<table>
<tr><th></th><th>メタデータ</th><th>アトリビュート</th></tr>
<tr><td>スキーマとの関係</td><td>コアのスキーマ・データモデルとは<b>別</b></td><td>スキーマ定義の<b>一部</b></td></tr>
<tr><td>主な用途</td><td>補足的な情報</td><td>オブジェクトの性質・振る舞いに直結するデータ</td></tr>
<tr><td>時間変化</td><td><b class="k">タイムサンプルを持てない</b>（そのぶん効率よく評価・保存できる）</td><td>タイムサンプルを持てる</td></tr>
</table>

<h3>よく使うキー：assetInfo と customData</h3>
<p><code>GetMetadata('key')</code> / <code>SetMetadata('key', value)</code> のキーは、たいてい次のどちらかです。</p>
<table>
<tr><th>キー</th><th>使い道</th></tr>
<tr><td><code>assetInfo</code></td><td><b>アセット</b>に関する情報（名前・バージョンなど。4-6 で詳しく）</td></tr>
<tr><td><code>customData</code></td><td><b>それ以外すべて</b>のユーザー独自データ</td></tr>
</table>
<p>新しい<b>スキーマ</b>を追加すれば、メタデータのキー自体を増やすこともできます。</p>
<div class="box note"><span class="lbl">補足（原典外・実行確認済み）</span>登録されていないキーで <code>SetMetadata('foo', 1)</code> を呼ぶと <code>Unregistered metadata key</code> エラーになります。独自の情報は <code>customData</code> に入れましょう。<code>SetCustomDataByKey('studio:dept', 'fx')</code> のように <code>:</code> を使うと入れ子の辞書になります。</div>
"""

CH = dict(
    id="1-9", part=1, title="メタデータ", title_en="Metadata",
    domains=["model", "pipe", "cust"],
    sources=[("Metadata", "stage-setting/metadata.html")],
    learn=[
        "メタデータ（Metadata）＝アニメーションできない追加情報の名前と値の組",
        "付けられる場所：レイヤー・プリム・プロパティ",
        "アトリビュートとの3つの違い（スキーマ・用途・時間変化）",
        "<code>assetInfo</code> と <code>customData</code> の使い分け",
        "<code>GetMetadata</code> / <code>SetMetadata</code> / <code>GetMetadataByDictKey</code> の使い方",
    ],
    body=BODY,
    examples=[
        dict(title="例：ステージ・プリムにメタデータを書いて読む", run=True, py='''
from pxr import Usd

stage = Usd.Stage.CreateInMemory()
prim = stage.DefinePrim("/Robot", "Xform")

# レイヤー（ステージ）のメタデータ：コメント
stage.SetMetadata("comment", "factory layout v2")

# プリムの customData（独自データは基本ここへ）
prim.SetMetadata("customData", {"author": "yuki", "reviewed": True})
# : で区切ると入れ子の辞書に
prim.SetCustomDataByKey("studio:dept", "robotics")

# アセット情報は assetInfo
prim.SetAssetInfoByKey("version", "1.2")

print(prim.GetMetadata("customData"))
print(prim.GetMetadataByDictKey("customData", "studio:dept"))
print(stage.GetRootLayer().ExportToString())
''', usda_title="出力（抜粋）", usda='''
#usda 1.0
(
    # ステージ（ルートレイヤー）の comment
    "factory layout v2"
)

def Xform "Robot" (
    # アセットの情報
    assetInfo = {
        string version = "1.2"
    }
    # 独自データ（入れ子の辞書も可）
    customData = {
        string author = "yuki"
        bool reviewed = 1
        dictionary studio = {
            string dept = "robotics"
        }
    }
)
{
}
''', note="comment はレイヤーの先頭に文字列だけで書かれます（usda の書式）。"),
        dict(title="補足：登録されていないキーはエラー", run=True, py='''
from pxr import Usd

stage = Usd.Stage.CreateInMemory()
prim = stage.DefinePrim("/A")
try:
    prim.SetMetadata("foo", 1)
except Exception as e:
    print("Error:", str(e).strip().splitlines()[-1][-40:])

# 正しくは customData へ
prim.SetCustomDataByKey("foo", 1)
print(prim.GetCustomData())
'''),
    ],
    api_table="""<div class="box note"><span class="lbl">API 早見表</span><div class="scroll-x"><table>
<tr><th>API</th><th>何をする</th></tr>
<tr><td><code>obj.GetMetadata(key)</code> / <code>SetMetadata(key, v)</code></td><td>プリム・プロパティのメタデータ</td></tr>
<tr><td><code>stage.GetMetadata(key)</code> / <code>SetMetadata(key, v)</code></td><td>ステージ（ルートレイヤー）のメタデータ</td></tr>
<tr><td><code>obj.GetMetadataByDictKey(key, keyPath)</code></td><td>辞書型メタデータの一部を取得</td></tr>
<tr><td><code>prim.SetCustomDataByKey</code> / <code>GetCustomData</code></td><td>customData の便利 API</td></tr>
<tr><td><code>prim.SetAssetInfoByKey</code> / <code>GetAssetInfo</code></td><td>assetInfo の便利 API</td></tr>
</table></div></div>""",
    widgets=[
        dict(kind="choice", title="🏷 メタデータ？ アトリビュート？",
             prompt="保存したい情報を選んでください。",
             options=[
                 dict(label="作成者の名前", html="<b>メタデータ（customData）</b>：補足情報。時間で変わらない。"),
                 dict(label="ロボットアームの関節角度（アニメーション）", html="<b>アトリビュート</b>：時間で変わる → タイムサンプルが必要。メタデータは不可。"),
                 dict(label="アセットのバージョン番号", html="<b>メタデータ（assetInfo）</b>：アセットに関する情報は assetInfo。"),
                 dict(label="球の半径", html="<b>アトリビュート</b>：オブジェクトの性質そのもの。スキーマの一部（radius）。"),
                 dict(label="レビュー済みフラグ", html="<b>メタデータ（customData）</b>：パイプライン用の補足フラグ。"),
             ]),
    ],
    cards=[
        ["Metadata", "メタデータ", "アニメーションできない追加情報の名前と値の組。"],
        ["customData", "カスタムデータ", "独自情報を入れる辞書型メタデータ。"],
        ["assetInfo", "アセット情報", "アセットに関する情報の辞書型メタデータ。"],
        ["Non-animatable", "アニメーション不可", "タイムサンプルを持てないこと。"],
        ["Dictionary", "辞書", "キーと値の入れ子構造。customData などの型。"],
        ["GetMetadataByDictKey", "GetMetadataByDictKey", "辞書型メタデータの一部をキーパスで取得。"],
        ["Layer metadata", "レイヤーメタデータ", "レイヤー先頭の ( ) に書く。timeCodesPerSecond など。"],
        ["doc / comment", "ドキュメント／コメント", "説明文を付けるメタデータ。"],
    ],
    traps=[
        ("メタデータはアニメーションできない", "メタデータはタイムサンプルを持てない。時間で変わる値はアトリビュート。"),
        ("assetInfo と customData", "アセット関連は assetInfo、それ以外は customData。"),
        ("スキーマを変えずに追加できる", "メタデータはコアのスキーマ・データモデルとは別。新しいキー自体を増やすにはスキーマ（登録）が必要。"),
        ("どこにでも付く", "レイヤー・プリム・プロパティのどれにも付けられる。"),
    ],
    quiz=[
        dict(d="Data Modeling", en="Which statement distinguishes metadata from attributes?", ja="メタデータとアトリビュートを区別する記述は？", o=[["Metadata cannot be time-sampled, so it is cheaper to evaluate", "メタデータはタイムサンプル不可で、そのぶん評価が軽い"], ["Metadata can be time-sampled, but attributes cannot", "メタデータはタイムサンプル可、アトリビュートは不可"], ["Metadata is always part of the prim's schema definition", "メタデータは常にスキーマ定義の一部"], ["Attributes can be set on layers, but never directly on prims", "アトリビュートはレイヤーに付き、プリムには直接付かない"]], a=0, x="原典の3つの違いのうち「時間変化」。"),
        dict(d="Data Modeling", en="A pipeline needs to store the asset's version on a prim. Which metadata key is intended for this?", ja="プリムにアセットのバージョンを保存したい。どのキー？", o=[["customData", ""], ["assetInfo", ""], ["kind", ""], ["documentation", ""]], a=1, x="アセット関連は assetInfo、それ以外は customData。"),
        dict(d="Pipeline Development", en="Where can metadata be authored?", ja="メタデータを書ける場所は？", o=[["Only on layers", "レイヤーだけ"], ["Only on prims", "プリムだけ"], ["Only on attributes with time samples", "タイムサンプルのあるアトリビュートだけ"], ["On prims, properties, and layers", "プリム・プロパティ・レイヤー"]], a=3, x="原典：attached to prims, properties, or layers."),
        dict(d="Debugging and Troubleshooting", en="prim.SetMetadata('reviewedBy', 'kim') raises an 'Unregistered metadata key' error. What is the simplest fix?", ja="SetMetadata('reviewedBy', ...) が Unregistered metadata key エラー。最も簡単な直し方は？", o=[["Convert the layer to .usdc, which accepts any key", "任意のキーを受け付ける .usdc 形式に変換する"], ["Author the value as a time sample instead", "値をタイムサンプルとして書く"], ["Store it in customData with SetCustomDataByKey", "SetCustomDataByKey で customData に書く"], ["Record it as a relationship targeting the prim", "プリムを指すリレーションシップにする"]], a=2, x="補足（実行確認済み）。独自キーは customData に。キー自体を増やすならスキーマで登録。"),
        dict(d="Customizing USD", en="How can you add entirely new metadata keys (fields) to USD?", ja="まったく新しいメタデータのキー（フィールド）を USD に追加するには？", o=[["By writing them into customData only", "customData に書くだけ"], ["By packaging the layer as .usdz", "レイヤーを .usdz に梱包する"], ["It cannot be done in any way", "どうやってもできない"], ["By registering them in a schema", "スキーマで登録する"]], a=3, x="原典：We can also create additional metadata keys by adding a new schema."),
    ],
    summary=[
        "メタデータ＝アニメーションできない追加情報。レイヤー・プリム・プロパティに付く",
        "スキーマとは別に保存され、独立して読み書きできる",
        "アトリビュートと違い、タイムサンプルを持てない（効率がよい）",
        "キーは主に <code>assetInfo</code>（アセット）と <code>customData</code>（それ以外）",
        "新しいキー自体はスキーマで追加できる",
    ],
    new_terms="カスタムデータ（customData）／アセット情報（assetInfo）／レイヤーメタデータ（Layer metadata）",
    next="<p>第1部 Setting the Stage はここまで。次は第2部 <b>2-1 スキーマ（Schemas）</b>で、プリムの「型」の正体を学びます。</p>",
)
