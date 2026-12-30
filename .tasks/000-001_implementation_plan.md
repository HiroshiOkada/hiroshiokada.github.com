# Markdown 公開化の実装計画

上位のゴール: [000-000_markdown_pages.md](000-000_markdown_pages.md)

## 採用する構成

- GitHub が保守する Jekyll 4 系を使用し、解決済みの Gem は `Gemfile.lock` で固定する。
- Ruby は保守中の 3.4 系を指定し、同じ系列の最新パッチを使用する。`.ruby-version` で実行環境の指定を共有する。
- ランナーは GitHub が管理する `ubuntu-latest` とし、現行の安定したメジャー版の公式 Actions を使用する。
- `index.md` を GFM として変換し、`_layouts/default.html` はページの外枠と最小限のスタイルに限定する。
- GitHub Pages では生成済み HTML を公開し、リポジトリには生成物を保存しない。
- Dependabot で GitHub Actions と Bundler の更新を月次で確認する。自動マージは設定しない。
- 2026-12-31 に公式リリース情報を確認し、Node.js 24 対応の Actions を採用する。将来の互換性確認と更新手順も文書に残す。

## チェックリスト

- [x] **ページの Markdown 化**: 既存の見出し・アイコン・全リンク・説明を `index.md` に移し、最小限のレイアウト、Jekyll 設定、Ruby と Gem の依存定義、生成物の除外設定を整備する。
- [x] **公開ワークフロー**: `main` への push と手動実行に対応した GitHub Actions を作成する。変換、成果物のアップロード、公開を分離し、権限と同時実行数を必要最小限にする。
- [x] **テスト**: ローカルで Jekyll のビルドを実行し、生成 HTML、タイトル、日本語、見出し、全リンクと説明、アイコンを確認する。画像への HTTP アクセス、公開対象外のファイル、ワークフローの構文も検証する。
- [x] **運用文書**: README に、Markdown の編集から push による公開までの手順、初回の GitHub Pages 設定、ローカル確認、依存の更新方法、障害時の確認先を記載する。
- [x] **統合確認**: 全テストを再実行し、変更とコミットを確認して作業ブランチを `main` に統合する。
- [x] **公開確認**: ユーザーの許可を得て `main` を GitHub に反映し、公開元を GitHub Actions に変更する。Actions の成功と公開ページの内容を確認し、結果をこの文書に記録する。

## 検証と変更の記録

- 作業開始: 未追跡の `AGENTS.md` を内容確認後にコミットする許可を得た。`master` の内容を引き継いで `main` を作成した。
- 既存の公開設定を確認: GitHub Pages は `master` ブランチの `/` を公開元とする `legacy` 設定。
- リモートへの push と公開設定の変更は、ユーザーの許可を得て実施済み。
- 2026-12-31: ユーザーから、`main` の GitHub への push、既定ブランチの `main` への変更、Pages の公開元の GitHub Actions への変更、実際の公開確認まで許可を得た。
- 読み取り専用レビュー: ワークフロー、現行安定版の Actions、内容の維持、公開対象外の設定を確認し、大きな問題はなかった。README の初回設定にリモートの `main` を作成・push する手順が不足していたため、明記した。
- ページの変換確認: Ruby 3.4.13 のコンテナで初回ビルドを実施。Liquid が使う `bigdecimal` が読み込めない問題を確認し、実行用の依存として明示した。再実行で Jekyll 4.4.1 が成功し、`_site/index.html` に日本語、既存の見出し・アイコン・全 5 件のリンクと説明が出力されることを確認した。
- 公開ワークフローを作成: `main` への push と手動実行に対応。Ruby の準備、Jekyll による変換、成果物のアップロード、公開を実行する公式 Actions を使用する。
- バージョン確認: `checkout@v7`、`configure-pages@v6`、`upload-pages-artifact@v5`、`deploy-pages@v5` の公式タグの存在を確認。Ruby の準備を含め、現在の実装が Node.js 24 対応であることを公式の定義で確認した。
- 依存の更新確認: `.github/dependabot.yml` に Bundler と GitHub Actions の月次確認を設定した。自動マージは設定していない。
- テストを作成・実行: `tests/test_site.py` の 6 件がすべて成功した。UTF-8 と日本語、タイトル、見出し、アイコンのスタイル、移行元と同一のリンク・説明、HTML と画像のローカル HTTP 応答、管理用ファイルの非公開、生成 HTML をコミットしない構成を確認した。
- 既存ページとの照合: 移行元の `master` の `index.html` と生成した `_site/index.html` を比較し、タイトル、言語、見出し、画像、全リンクと説明が一致することを確認した。
- リンクの疎通確認: 公開先の既存プロジェクト 5 件に HTTP アクセスし、すべて HTTP 200 を確認した。
- 設定と構文の検証: actionlint 1.7.12 で公開ワークフローの検証に成功した。公式のチェックサムとダウンロードしたファイルの SHA-256 も照合した。Jekyll 設定、Dependabot 設定、ワークフローの構造も Ruby の YAML パーサーで確認した。
- 運用文書を更新: README に Markdown の編集、push による公開、初回の公開元と既定ブランチの設定、権限、安定した環境と更新方針、ローカル確認、障害時の対応を記載した。既存 README のプロジェクト一覧は保持した。
- Markdown 編集の統合確認: 一時的なテスト用コピーに文章を追記して同じ Jekyll コマンドで変換し、生成 HTML に追記した文章が反映されることを確認した。元の作業ツリーは変更していない。
- 最終統合確認: 公開用ビルド、テスト 6 件、actionlint、差分の空白チェックが再度すべて成功した。読み取り専用レビューの指摘を修正し、作業ブランチを `main` に統合した。
- GitHub への反映: ユーザーの許可を得て、`main`（コミット `047a67da710da5fb6902e48ef09bcf2b858def43`）を origin に push した。既定ブランチを `main`、Pages の `build_type` を `workflow` に変更した。`master` ブランチと既存の履歴は削除していない。
- 初回設定時の修正: Pages 設定の更新 API は `PATCH` ではなく `PUT` を使用して切り替えた。`github-pages` 環境の公開許可が `master` のみだったため、最初の公開が拒否された。`main` を許可し、`master` の公開許可を外して同じ実行を再試行した。ブランチ自体は保持した。README にも環境のブランチ許可手順を明記した。
- 実公開の成功: [GitHub Pages の公開（実行 52861862576）](https://github.com/HiroshiOkada/hiroshiokada.github.com/actions/runs/52861862576) が成功した。Ruby の準備、Markdown の変換、成果物のアップロード、Pages への公開がすべて成功した。
- 公開ページの確認: https://hiroshiokada.github.io/ の HTTP 200 と生成 HTML を確認した。日本語設定、タイトル、見出し、既存の全 5 件のリンクと説明、アイコンの内容が移行元と一致し、公開画像も HTTP 200 でリポジトリと同一の内容だった。
- 最終設定の確認: 既定ブランチは `main`、公開元は GitHub Actions、環境の公開許可は `main` のみ、HTTPS は有効、Pages の状態は `built` と確認した。
- push による自動公開の確認: 初回設定後に `main` へ記録を push し、[実行 52862277558](https://github.com/HiroshiOkada/hiroshiokada.github.com/actions/runs/52862277558) が手動の再実行や追加設定なしで成功した。`build` と `deploy` の両ジョブの成功を確認し、`main` への push だけで変換・アップロード・公開が行われることを確認した。
