"""0-2 認定試験ガイド"""

BODY = r"""
<h3>2つの OpenUSD 認定</h3>
<p>NVIDIA は世界中の USD の専門家と協力して、2つの認定試験を作りました。どちらかがもう一方の前提条件になることはありません。<b class="k">自分の役割に合うほう</b>を選びます。</p>
<div class="scroll-x"><table>
<tr><th></th><th>Associate<br><span class="en">OpenUSD Foundations and Workflows</span></th><th>Professional<br><span class="en">OpenUSD Development</span></th></tr>
<tr><td>コード</td><td>NCA-OFW（NCA-OUSD とも表記）</td><td>NCP-OUSD</td></tr>
<tr><td>対象</td><td>ワークフロー設計者：要件を定め、ツール・データ・チームを調整する</td><td>パイプライン構築者：ソフトを書いてツールをつなぎ、データを動かし、自動化する</td></tr>
<tr><td>証明するもの</td><td>ワークフローを計画し、開発者と協働するための知識</td><td>パイプラインを構築・統合・トラブルシュートする技能</td></tr>
<tr><td>準備</td><td>基本を学んで応用。プログラミング経験は不要（Python 演習は省略可）</td><td>OpenUSD と Python/C++ の経験2〜3年、または NVIDIA の学習ガイド修了相当</td></tr>
<tr><td>形式</td><td>1時間・50〜60問・多肢選択</td><td>120分・60〜70問</td></tr>
<tr><td>受験</td><td colspan="2">英語。Certiverse アカウントで受験。有効期間は2年（再受験で更新）。※価格などは試験ページで最新を確認</td></tr>
</table></div>
<p class="small muted">出典：原典「Choose Your OpenUSD Certification Path」と NVIDIA の各試験ページ（2026-12 取得）。</p>

<h3>NCP-OUSD（Professional）の出題ドメイン</h3>
<p>本書の各章の冒頭にあるタグは、この8ドメインに対応しています。比率の高い上位3つ（Composition・Data Exchange・Pipeline Development）で<b class="k">半分以上（52%）</b>を占めます。</p>
<div id="ncpdom"></div>

<h3>NCA-OFW（Associate）の出題ドメイン</h3>
<div class="scroll-x"><table>
<tr><th>ドメイン</th><th>比率</th><th>主な中身（原典の学習ガイドより）</th></tr>
<tr><td>OpenUSD Fundamentals</td><td>27%</td><td>ステージ、レイヤー、プリムとプロパティ、アトリビュートとリレーションシップ、ファイル形式、スキーマ、デフォルト値とタイムサンプル、メタデータ</td></tr>
<tr><td>Composition and Scene Assembly</td><td>26%</td><td>合成の仕組み、強さの順序、要件からのアーク選択、リファレンスとペイロード、非破壊コラボ、バリアントセット、オピニオンが見えない原因の診断</td></tr>
<tr><td>Workflow Architecture</td><td>24%</td><td>ワークストリーム、ワークフロー図、命名、バージョニング、カスタムプロパティとカスタムスキーマ、依存と受け渡し、アセットのガイドライン</td></tr>
<tr><td>OpenUSD Value and Ecosystem</td><td>23%</td><td>関係者にとっての利点、Hydra、可視化、ツール互換、相互運用、大規模シーン、導入事例、AOUSD</td></tr>
</table></div>

<h3>なぜ認定が大事なのか（原典の要点）</h3>
<ul>
<li>USD は自由度が高いぶん、<b>間違ったやり方</b>も多い。チームに共通の基準がないと、非効率や雑な構造が生まれる</li>
<li>ワークフロー設計者とパイプライン開発者は不可欠。USD の構造・拡張性・共同作業の力を引き出すには、計画が必要</li>
<li>理想はチームの<b>約10%（少なくともプロジェクトごとに1〜2人）</b>が Development 認定を持つこと</li>
<li>認定は「ゴール」ではなく<b>共通の土台</b>：同じ基準で作る／達成可能な目標／効率的なワークフローと新人の立ち上がり／技術の進化に合わせて更新</li>
</ul>

<h3>本書での学び方</h3>
<div class="box analogy"><span class="lbl">本書の方針</span>
<ol style="margin:4px 0;padding-left:20px">
<li>第0〜8部を順に読む（Learn OpenUSD の目次順）</li>
<li>各章の「⑤試験対策」で、英語の問題文に慣れる</li>
<li>比率の高いドメインの章（合成・データ交換・パイプライン）は問題が多め</li>
<li>最後に本番形式の模擬試験（英語・60〜70問・120分想定）</li>
</ol></div>
<div class="box note"><span class="lbl">補足：Associate 志望の場合</span>原典は「Associate の受験者は Python 演習を飛ばしてよい」としています。本書の「Python で書く」タブは読み飛ばしても、「usda で見る」と図で概念はつかめます。</div>
"""

JS = r"""
const D=[['Composition',23,'#7048e8'],['Data Exchange',15,'#1c7ed6'],['Pipeline Development',14,'#2f9e44'],['Data Modeling',13,'#e8590c'],['Debugging and Troubleshooting',11,'#e03131'],['Content Aggregation',10,'#8d6e63'],['Visualization',8,'#15aabf'],['Customizing USD',6,'#868e96']];
document.getElementById('ncpdom').innerHTML=D.map(d=>`<div class="dom rel"><span>${d[0]}</span><div class="bar"><i style="width:${d[1]/23*100}%;background:${d[2]}"></i></div><span>${d[1]}%</span></div>`).join('');
"""

CH = dict(
    id="0-2", part=0, title="認定試験ガイド", title_en="Why Get Certified / Certification Paths",
    domains=["comp", "dx", "pipe", "model", "dbg", "agg", "vis", "cust"],
    sources=[("Why Get Certified", "why-openusd-developer-certification.html"), ("Certification Paths", "certification-paths.html")],
    learn=[
        "Associate（NCA-OFW）と Professional（NCP-OUSD）の違いと選び方",
        "試験の形式（時間・問題数・言語）",
        "NCP-OUSD の8つの出題ドメインと比率",
        "認定がチームにとってなぜ重要か",
        "環境確認：usd-core が動くか、Python で確かめる",
    ],
    body=BODY, js=JS,
    code_lead="<p>試験そのものにコードはありませんが、本書の Python 例は <code>pip install usd-core</code> で入る公式パッケージで動かせます。まず環境を確認しましょう（補足）。</p>",
    examples=[
        dict(title="補足：環境確認（usd-core のバージョン）", run=True, py='''
# pip install usd-core で入る pxr パッケージ
from pxr import Usd, Sdf, UsdGeom

# OpenUSD のバージョン（タプル）
print("USD version:", Usd.GetVersion())

# メモリ上で最小のステージを作って中身を表示
stage = Usd.Stage.CreateInMemory()
UsdGeom.Xform.Define(stage, "/World")
print(stage.GetRootLayer().ExportToString())
''', usda_title="最小の usda", usda='''
#usda 1.0          # すべての usda はこの行で始まる

def Xform "World"  # Xform 型のプリム World
{
}
'''),
    ],
    widgets=[
        dict(kind="choice", title="🎯 どっちの試験？ 役割から選ぶ",
             prompt="あなたの仕事に近いものをタップ。",
             options=[
                 dict(label="デジタルツインで何を再現すべきか決める", html="<b>Associate（NCA-OFW）</b>：要件を定め、ワークフローが要件を満たすか検証する役割。"),
                 dict(label="Python で変換ツールやパイプラインを書く", html="<b>Professional（NCP-OUSD）</b>：要件を動くパイプラインに落とし込み、問題を解決する役割。"),
                 dict(label="ロボットのワークセルのシミュレーション基盤を作る", html="<b>Professional（NCP-OUSD）</b>：原典の例「シミュレーション開発者がロボットのワークセル用パイプラインを作る」。"),
                 dict(label="製造エンジニアとしてシミュレーション対象を定義", html="<b>Associate（NCA-OFW）</b>：原典の例「製造エンジニアがシミュレーションするワークセルを定義する」。"),
             ]),
        dict(kind="sorter", title="📊 NCP-OUSD ドメインを比率の高い順に並べる",
             desc="▲▼で並べ替えて「答え合わせ」。",
             top="比率が高い", bottom="比率が低い",
             items=[["Composition", "23%"], ["Data Exchange", "15%"], ["Pipeline Development", "14%"], ["Data Modeling", "13%"], ["Debugging and Troubleshooting", "11%"], ["Content Aggregation", "10%"], ["Visualization", "8%"], ["Customizing USD", "6%"]]),
    ],
    cards=[
        ["NCP-OUSD", "OpenUSD Development（Professional）", "パイプライン構築者向け。120分・60〜70問。"],
        ["NCA-OFW", "OpenUSD Foundations and Workflows（Associate）", "ワークフロー設計者向け。1時間・50〜60問。"],
        ["Composition", "合成", "NCP で最大比率 23%。"],
        ["Data Exchange", "データ交換", "変換・抽出・検証など。15%。"],
        ["Pipeline Development", "パイプライン開発", "Python/C++ での自動化。14%。"],
        ["Data Modeling", "データモデリング", "プリム・プロパティ・スキーマの設計。13%。"],
        ["Debugging and Troubleshooting", "デバッグとトラブルシュート", "合成結果の診断など。11%。"],
        ["Content Aggregation", "コンテンツ集約", "アセットを組み合わせてシーンにする。10%。"],
    ],
    traps=[
        ("前提条件はない", "Associate は Professional の前提条件ではありません。役割で選びます。"),
        ("形式の取り違え", "Professional は120分・60〜70問、Associate は1時間・50〜60問。"),
        ("ドメイン順位", "NCP の1位は Composition（23%）、2位 Data Exchange（15%）、3位 Pipeline Development（14%）。最小は Customizing USD（6%）。"),
    ],
    quiz=[
        dict(d="General", en="Which NVIDIA OpenUSD certification targets pipeline builders who write software to connect tools and automate workflows?", ja="ツールをつなぎワークフローを自動化するソフトを書く、パイプライン構築者向けの認定は？", o=[["OpenUSD Development (professional)", "Professional"], ["OpenUSD Foundations and Workflows (associate)", "Associate"], ["Both equally", "両方"], ["Neither; it is covered by a separate Omniverse exam", "どちらでもない"]], a=0, x="Professional＝パイプライン構築者。Associate はワークフロー設計者。"),
        dict(d="General", en="Which domain carries the highest weight on the NCP-OUSD exam?", ja="NCP-OUSD で比率が最も高いドメインは？", o=[["Data Exchange", "データ交換"], ["Composition", "合成"], ["Pipeline Development", "パイプライン開発"], ["Data Modeling", "データモデリング"]], a=1, x="Composition 23%。本書でも合成の章は問題を多めにしています。"),
        dict(d="General", en="Is the associate exam a prerequisite for the professional exam?", ja="Associate は Professional の前提条件？", o=[["Yes, the associate exam must always be passed first", "はい、常に先に合格が必要"], ["Only for candidates who have no Python experience", "Python 未経験者だけ必要"], ["No, neither exam is a prerequisite for the other", "どちらも前提条件ではない"], ["Yes, if the associate exam was passed within two years", "2年以内の合格が必要"]], a=2, x="原典に「Neither exam is a prerequisite for the other」とあります。"),
        dict(d="General", en="What is the format of the NCP-OUSD exam?", ja="NCP-OUSD の形式は？", o=[["60 minutes, 50–60 questions", "60分・50〜60問"], ["90 minutes, 40 questions plus a lab", "90分・40問＋実技"], ["180 minutes, 100 questions", "180分・100問"], ["120 minutes, 60–70 questions", "120分・60〜70問"]], a=3, x="Professional は 120分・60〜70問。A は Associate。"),
        dict(d="General", en="According to Learn OpenUSD, roughly what share of a team should ideally hold the USD Development certification?", ja="原典によると、理想的にはチームのどのくらいが Development 認定を持つべき？", o=[["Everyone on the team who touches 3D data", "3Dデータに触れるチームの全員"], ["Only the pipeline lead and the technical director", "パイプラインのリードとTDだけ"], ["About 10%, or at least one or two people per project", "約10%（プロジェクトごとに1〜2人）"], ["About half of the team, spread across departments", "部門をまたいでチームの約半分"]], a=2, x="原典の記述どおり「約10%、少なくとも1〜2人」。"),
    ],
    summary=[
        "Associate（NCA-OFW）＝ワークフロー設計者、Professional（NCP-OUSD）＝パイプライン構築者",
        "NCP-OUSD：120分・60〜70問・英語。NCA-OFW：1時間・50〜60問",
        "NCP の比率：Composition 23 / Data Exchange 15 / Pipeline 14 / Data Modeling 13 / Debugging 11 / Content Aggregation 10 / Visualization 8 / Customizing 6",
        "認定はチームの共通の土台。理想はチームの約10%が Development 認定",
    ],
    new_terms="ワークストリーム（Workstream）／AOUSD（Alliance for OpenUSD）",
    next="<p>次は第1部 <b>1-1 ステージ（Stage）</b>から本格的に始めます。</p>",
)
