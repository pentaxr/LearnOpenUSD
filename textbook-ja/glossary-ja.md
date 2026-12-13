---
name: textbook-ja glossary
description: 日本語テキストブックの訳語表（英語⇔日本語）。新語は章末候補から追加
---
# 訳語表（Glossary）

| English | 日本語訳（本書の表記） | メモ |
|---|---|---|
| Stage | ステージ | `Usd.Stage`。合成済みのシーングラフ |
| Scenegraph | シーングラフ | |
| Prim | プリム | `Usd.Prim` |
| Property | プロパティ | |
| Attribute | アトリビュート（属性） | |
| Relationship | リレーションシップ | |
| Layer | レイヤー | `Sdf.Layer` |
| Root Layer | ルートレイヤー | ステージを開いた起点のレイヤー |
| Session Layer | セッションレイヤー | ルートより強い一時レイヤー |
| Layer Stack / LayerStack | レイヤースタック | |
| Sublayer | サブレイヤー | LIVRPS の L |
| Composition | 合成（コンポジション） | |
| Composition Arc | 合成アーク | |
| Opinion | オピニオン（意見） | |
| Payload | ペイロード | |
| Reference | リファレンス（参照） | |
| Non-destructive editing | 非破壊編集 | |
| Anonymous layer | 匿名レイヤー | メモリ上のみ。Save されない |
| Flatten | フラット化 | 合成結果を1レイヤーに焼き込む |

## 各章の追加候補から採用（2026-12-13、全章完成時）

| English | 日本語訳（本書の表記） | 初出の章 |
|---|---|---|
| Scene Description | シーン記述 | 0-1 |
| Non-Destructive Collaboration | 非破壊コラボレーション | 0-1 |
| Interoperability | 相互運用性 | 0-1 |
| Digital Twin | デジタルツイン | 0-1 |
| Asset | アセット | 0-1 |
| Workstream | ワークストリーム | 0-2 |
| Alliance for OpenUSD | AOUSD | 0-2 |
| Pseudo-root | 疑似ルート | 1-2 |
| Root prim | ルートプリム | 1-2 |
| Typeless prim | 型なしプリム | 1-2 |
| Namespace hierarchy | 名前空間の階層 | 1-2 |
| Fallback Value | フォールバック値 | 1-3 |
| Authored | オーサリング | 1-3 |
| Extent | エクステント | 1-3 |
| displayColor | 表示色 | 1-3 |
| Target | ターゲット | 1-4 |
| Path Translation | パスの変換 | 1-4 |
| Attribute Connection | アトリビュート接続 | 1-4 |
| purpose | パーパス | 1-4 |
| Linear interpolation | 線形補間 | 1-5 |
| Default time | デフォルト時刻 | 1-5 |
| Baked | 焼き込み | 1-5 |
| Held | 保持 | 1-5 |
| Namespace | 名前空間 | 1-6 |
| Spec | スペック | 1-6 |
| Sdf.PathExpression | パス式 | 1-6 |
| Crate | クレート | 1-7 |
| File Format Plugin | ファイルフォーマットプラグイン | 1-7 |
| Interface layer | インターフェースレイヤー | 1-7 |
| Schema domain | スキーマドメイン | 1-8 |
| Serialize | シリアライズ | 1-8 |
| Core package | コアパッケージ | 1-8 |
| customData | カスタムデータ | 1-9 |
| assetInfo | アセット情報 | 1-9 |
| Layer metadata | レイヤーメタデータ | 1-9 |
| IsA Schema | IsA スキーマ | 2-1 |
| API Schema | API スキーマ | 2-1 |
| Codeless schema | コードレススキーマ | 2-1 |
| Grouping | グループ化 | 2-2 |
| Deactivate | 非アクティブ化 | 2-2 |
| Entry point | エントリーポイント | 2-2 |
| xformOp | 変換オペレーション | 2-3 |
| xformOpOrder | 変換の適用順 | 2-3 |
| Local-to-world | ローカル→ワールド変換 | 2-3 |
| Non-applied API schema | 非適用 API スキーマ | 2-4 |
| Pivot | ピボット | 2-4 |
| Rotation order | 回転順 | 2-4 |
| DistantLight | 平行光 | 2-5 |
| Area light | エリアライト | 2-5 |
| DomeLight | ドームライト | 2-5 |
| Falloff | 減衰 | 2-5 |
| Light linking | ライトリンク | 2-5 |
| Shading network | シェーディングネットワーク | 2-6 |
| Terminal output | ターミナル出力 | 2-6 |
| NodeGraph | ノードグラフ | 2-6 |
| Primvar reader | プリムバーリーダー | 2-6 |
| Binding strength | バインディングの強さ | 2-6 |
| Strength Ordering | 強さの順序 | 3-2 |
| Local opinion | ローカルのオピニオン | 3-2 |
| Inherits | 継承 | 3-2 |
| Specializes | 特殊化 | 3-2 |
| Relocates | リロケート | 3-2 |
| Prim spec | プリムスペック | 3-3 |
| Resolved specifier | 解決された指定子 | 3-3 |
| Abstract prim | 抽象プリム | 3-3 |
| Prim stack | プリムスタック | 3-3 |
| External reference | 外部リファレンス | 3-4 |
| Internal reference | 内部リファレンス | 3-4 |
| Destination prim | 参照元プリム | 3-4 |
| Asset path | アセットパス | 3-4 |
| Variant edit context | バリアント編集コンテキスト | 3-6 |
| Look | ルック | 3-6 |
| Interpolation | 補間 | 4-1 |
| Indexed primvar | インデックス付きプリムバー | 4-1 |
| Gprim | ジオメトリプリム | 4-1 |
| Index | インデックス | 4-2 |
| Fallback | フォールバック値 | 4-2 |
| Animation Spline | アニメーションスプライン | 4-2 |
| Layer Offset | レイヤーオフセット | 4-2 |
| Clip set | クリップセット | 4-3 |
| Manifest | マニフェスト | 4-3 |
| Template clips | テンプレートクリップ | 4-3 |
| Retiming | リタイム | 4-3 |
| Knot | ノット | 4-4 |
| Tangent | 接線 | 4-4 |
| Inner loop | インナーループ | 4-4 |
| Extrapolation | 外挿 | 4-4 |
| Namespace prefix | 名前空間の接頭辞 | 4-5 |
| Provenance | 来歴 | 4-6 |
| Lofting | ロフティング | 4-6 |
| Layer identifier | レイヤー識別子 | 4-7 |
| Bisecting | 二分探索 | 4-7 |
| List op | リスト操作 | 4-8 |
| Explicit list | 明示リスト | 4-8 |
| Prune | 剪定 | 4-9 |
| Default predicate | デフォルト述語 | 4-9 |
| Kind | kind | 4-10 |
| Model Hierarchy | モデル階層 | 4-10 |
| Component | コンポーネント | 4-10 |
| Assembly | アセンブリ | 4-10 |
| Depth-first | 深さ優先 | 4-11 |
| Predicate | 述語 | 4-11 |
| Scene delegate | シーンデリゲート | 4-12 |
| Render index | レンダーインデックス | 4-12 |
| Render delegate | レンダーデリゲート | 4-12 |
| Corrective transform | 補正トランスフォーム | 4-13 |
| Property spec | プロパティスペック | 5-1 |
| Include | インクルード | 5-2 |
| Graft | 接ぎ木 | 5-3 |
| Deferred loading | 遅延読み込み | 5-4 |
| Load set | ロードセット | 5-4 |
| Encapsulation | カプセル化 | 5-5 |
| Reference scope | 参照のスコープ | 5-5 |
| Lightweight switch | 軽い切り替え | 5-6 |
| Heavyweight switch | 重い切り替え | 5-6 |
| Broadcast | ブロードキャスト | 5-7 |
| Source prim | ソースプリム | 5-7 |
| Refine | 特殊化 | 5-8 |
| Global refinement | グローバル リファインメント | 5-9 |
| Local refinement | ローカル リファインメント | 5-9 |
| Re-path | パスの付け替え | 5-9 |
| Relocate | 再配置 | 5-10 |
| Reparent | 親の付け替え | 5-10 |
| Empty path | 空パス | 5-10 |
| Property Stack | プロパティスタック | 5-11 |
| Asset structure | アセット構造 | 6-1 |
| Anchored path | アンカー付きパス | 6-1 |
| Asset interface | アセットインターフェース | 6-2 |
| Library asset | ライブラリアセット | 6-2 |
| Computational workstream | 計算ワークストリーム | 6-3 |
| Sparse authoring | 疎な書き込み | 6-3 |
| Parameterization | パラメーター化 | 6-4 |
| Inherited property | 継承されたプロパティ | 6-4 |
| Practical lights | 実物照明 | 6-4 |
| Contents layer | コンテンツレイヤー | 6-5 |
| Pruning | 刈り込み | 6-6 |
| Aggregate asset | 集約アセット | 6-6 |
| Data exchange | データ交換 | 7-1 |
| Standalone converter | スタンドアロンコンバーター | 7-1 |
| Lossy | 損失がある | 7-1 |
| Transient data | 一時データ | 7-2 |
| Conceptual data mapping | 概念的データマッピング | 7-2 |
| Schema gap | スキーマのギャップ | 7-2 |
| Sidecar file | サイドカーファイル | 7-2 |
| Compliant | 準拠 | 7-3 |
| USD Toolset | USD ツールセット | 7-3 |
| Export option | エクスポートオプション | 7-4 |
| Content restructuring | コンテンツの再構成 | 7-4 |
| Modularity | モジュール性 | 8-1 |
| Declarative deduplication | 宣言的な重複排除 | 8-1 |
| Instance proxy | インスタンスプロキシ | 8-2 |
| Nested instancing | 入れ子のインスタンシング | 8-2 |
| Deinstancing | 非インスタンス化 | 8-3 |
| Hierarchical refinement | 階層的リファインメント | 8-3 |
| Dangling override | 宙に浮いた上書き | 8-3 |
| Speculative over | 推測的な over | 8-4 |
| Ad hoc arc | アドホックなアーク | 8-4 |
| PointInstancer | ポイントインスタンサー | 8-5 |
| protoIndices | プロトタイプ番号 | 8-5 |
| VtArrayEdit | 配列の疎な編集 | 8-5 |
| inactiveIds | 非アクティブ id | 8-6 |
| invisibleIds | 非表示 id | 8-6 |
| Promotion | プロモーション | 8-6 |
| Invasive deinstancing | 侵襲的な非インスタンス化 | 8-6 |
