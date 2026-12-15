---
name: textbook-ja style guide
description: 日本語テキストブック（Learn OpenUSD 教材化）の全章共通デザイン規約 v2
---
# スタイルガイド v2（全章共通）

2026-12-15 改訂。色・形・部品は **Material Design 3（M3）**、文字・コントラスト・フォーカス・リンクは
**デジタル庁デザインシステム（DADS）** に従う。実装は `assets/style.css`（トークン）、`assets/theme.js`、
`assets/app.js`、`build.py` のテンプレート。章の中身（src/ch*.py）は v1 のまま使える。

## ページ
- 1章 = 1ファイルの自己完結HTML（外部CSS/JS/フォントなし）。幅375pxで横スクロールが出ないこと。
- 上から：トップアプリバー（目次ボタン・章番号とタイトル・テーマ切り替え・読書進捗）→ 章内ナビのチップ（今いる項目にチェック）→ 章ヘッダー → 各セクション（M3 カード）→ 前後の章カード。
- 最大幅 720px。ライト／ダーク両対応。テーマは「自動→ライト→ダーク」をバーのボタンで切り替え、端末に保存。
- 目次ページ：前回の続きカード、学習の進み具合（解いた章・平均正答率）、ドメイン略称つきの章リスト。

## 色（M3 トークン）
シード #76b900（NVIDIA グリーン）から M3 Tonal Spot で生成。主な役割：

| トークン | ライト | ダーク | 用途 |
|---|---|---|---|
| --md-primary | #4c662b | #b2d189 | ボタン、進捗、見出しの線 |
| --md-primary-container | #ceeda3 | #354e15 | 章番号、正解、カード裏 |
| --md-secondary-container | #dce7c7 | #404a33 | 選択中のチップ・タブ |
| --md-tertiary-container | #bcece7 | #1f4e4b | たとえ・ヒント、触って確かめる |
| --md-error(-container) | #ba1a1a / #ffdad6 | #ffb4ab / #93000a | 不正解 |
| --md-surface 系 | #f9faef〜#e2e3d8 | #12140e〜#33362e | 背景と面の階層 |
| --c-info(-container) | #0060a9 / #d3e4ff | #a2c9ff / #004881 | 補足、Python、解説 |
| --c-warn(-container) | #a63b00 / #ffdbce | #ffb598 / #7f2b00 | ひっかけ、注意 |
| --c-usda(-container) | #663cdd / #e7deff | #ccbdff / #4d17c5 | usda |

- ドメインの色（tone50）：Comp #7f59f8 / DX #1079d1 / Pipe #108a33 / Model #cf4c00 / Debug #e13231 / Agg #b95d38 / Vis #008394 / Cust #707880。
  色だけで区別しない：タグには名前と比率、目次には略称（Comp, DX…）を必ず書く。
- 旧変数（--accent, --ink, --bg, --line など）は新トークンの別名として残す。章本文のインライン style はそのまま動く。
- 図（SVG）の決まった色（#1d2330, #1c7ed6, #e7f5ff など）は CSS で M3 トークンに置き換わる。ダークでも図は白い紙の上に描く。

## 文字（DADS）
- 本文 16px／行間 1.7／字間 0.02em（Std-16N-170）。見出し h1 26px・h2 22px・h3 18px、行間 1.5〜1.6、太さは 400 と 700 だけ。
- **14px 未満は使わない**（キャプション、ラベル、コードも 14px 以上）。SVG 内の文字は図の縮尺に従う。
- 和文に斜体を使わない。フォントは Noto Sans JP 優先、等幅は Noto Sans Mono 優先（端末にあれば）。

## 操作とアクセシビリティ（DADS＋M3）
- コントラスト：文字 4.5:1 以上、枠や図形 3:1 以上。
- リンク：青＋下線、訪問済みは赤紫、ホバーで下線を太く。
- フォーカス：黒 4px のアウトライン＋黄色（#ffd43d）のリング。変更しない。
- タップできるものは高さ 44px 以上（M3 推奨 48px に近づける）。
- 正誤・状態は色に加えて記号と文字で示す（✓ 正解／✗ あなたの回答、⚑、選択中）。
- 角丸は M3 の段階：4 / 8 / 12 / 16 / 28px。影はスクロール時のアプリバーと浮くもの（スコア）だけ。

## 部品
| 部品 | M3 の部品 | クラス |
|---|---|---|
| 各セクション | Outlined card | section |
| 章内ナビ | Filter chips | nav.toc |
| usda / Python 切り替え | Segmented button | .tabs |
| 主ボタン／副ボタン | Filled / Outlined button | .wbtn / .wbtn.sub |
| 選択肢チップ | Filter chip | .chips button |
| レイヤーのオンオフ | Switch | .sw |
| スコア | Snackbar 風の固定ピル | .score |
| 補足・ひっかけ・たとえ | アイコンつきコンテナ | .box.note / .box.trap(.warn) / .box.analogy(.tip) |

## 章の構成（順番固定）
0. ヘッダー：章番号チップ、部、日本語タイトル（English）、関係ドメインタグ、原典リンク
1. この章で分かること
2. 本文（SVG図つき）＋「usda で見る」＋「Python で書く」
3. 触って確かめる（インタラクティブ）
4. 用語カード（タップ／Enter で裏返し：表=English、裏=日本語と説明）
5. 試験対策：ドメイン比率、ひっかけポイント、4択問題（英語の問題文＋日本語訳、解説）
6. 要点まとめ
7. 用語集の追加候補 / 次の章とカリキュラム上の位置

## 書き方
- USD用語は初出で「日本語（English）」。API名（Usd.Stage, Sdf.Layer など）は英語のまま。
- 原典にない内容は「補足」ボックスに入れて明記。usd-core で実行確認したものは「実行確認済み」と書く。
- usda は短く、行ごとに `#` で日本語コメント。
- 問題数：通常 5問、Composition / Data Exchange / Pipeline 主体の章は 8〜10問。
- 章本文に新しくインライン style を書くときも 14px 未満の文字サイズと、色だけの区別は使わない。
