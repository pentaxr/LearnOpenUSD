---
name: textbook-ja style guide
description: 日本語テキストブック（Learn OpenUSD 教材化）の全章共通デザイン規約
---
# スタイルガイド（全章共通）

## ページ
- 1章 = 1ファイルの自己完結HTML（外部CSS/JS/フォントなし）。幅375pxで崩れないこと。
- 最大幅 680px・中央寄せ。本文 16px / 行間 1.8。コードは 13px・横スクロール可。
- ライト/ダーク両対応（`prefers-color-scheme`）。

## 色（CSS変数）
| 変数 | ライト | 用途 |
|---|---|---|
| --accent | #76b900 | 章番号・進捗バー・正解 |
| --ink | #1d2330 | 本文 |
| --muted | #5b6475 | 補足文 |
| --card | #ffffff / bg #f4f6f8 | カード |
| --warn | #d9480f | ひっかけポイント・不正解 |
| --info | #1c7ed6 | 補足・Python |
| --usda | #7048e8 | usda コード見出し |

ドメインタグ色: Composition 紫 / Data Exchange 青 / Pipeline 緑 / Data Modeling 橙 /
Debugging 赤 / Content Aggregation 茶 / Visualization 水色 / Customizing 灰。

## 章の構成（順番固定）
0. ヘッダー：部・章番号、日本語タイトル（English）、関係ドメインタグ、原典リンク
1. この章で分かること
2. 本文（SVG図つき）＋「usda で見る」＋「Python で書く」
3. インタラクティブ（触って確かめる）
4. 用語カード（タップで裏返し：表=English、裏=日本語と説明）
5. 試験対策：ドメイン比率、ひっかけポイント、4択問題（英語の問題文＋日本語訳、解説）
6. 要点まとめ
7. 用語集の追加候補 / 次の章とカリキュラム上の位置

## 書き方
- USD用語は初出で「日本語（English）」。API名（Usd.Stage, Sdf.Layer など）は英語のまま。
- 原典にない内容は「補足」ボックスに入れて明記。usd-core で実行確認したものは「実行確認済み」と書く。
- usda は短く、行ごとに `#` で日本語コメント。
- 問題数：通常 5問、Composition / Data Exchange / Pipeline 主体の章は 8〜10問。
