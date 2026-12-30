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
- [ ] **テスト**: ローカルで Jekyll のビルドを実行し、生成 HTML、タイトル、日本語、見出し、全リンクと説明、アイコンを確認する。画像への HTTP アクセス、公開対象外のファイル、ワークフローの構文も検証する。
- [ ] **運用文書**: README に、Markdown の編集から push による公開までの手順、初回の GitHub Pages 設定、ローカル確認、依存の更新方法、障害時の確認先を記載する。
- [ ] **統合確認**: 全テストを再実行し、変更とコミットを確認して作業ブランチを `main` に統合する。
- [ ] **公開確認**: ユーザーの許可を得て `main` を GitHub に反映し、公開元を GitHub Actions に変更する。Actions の成功と公開ページの内容を確認し、結果をこの文書に記録する。

## 検証と変更の記録

- 作業開始: 未追跡の `AGENTS.md` を内容確認後にコミットする許可を得た。`master` の内容を引き継いで `main` を作成した。
- 既存の公開設定を確認: GitHub Pages は `master` ブランチの `/` を公開元とする `legacy` 設定。
- リモートへの push と公開設定の変更は、現時点では未実施。既存サイトの更新について別途許可を得る。
- ページの変換確認: Ruby 3.4.13 のコンテナで初回ビルドを実施。Liquid が使う `bigdecimal` が読み込めない問題を確認し、実行用の依存として明示した。再実行で Jekyll 4.4.1 が成功し、`_site/index.html` に日本語、既存の見出し・アイコン・全 5 件のリンクと説明が出力されることを確認した。
- 公開ワークフローを作成: `main` への push と手動実行に対応。Ruby の準備、Jekyll による変換、成果物のアップロード、公開を実行する公式 Actions を使用する。
- バージョン確認: `checkout@v7`、`configure-pages@v6`、`upload-pages-artifact@v5`、`deploy-pages@v5` の公式タグの存在を確認。Ruby の準備を含め、現在の実装が Node.js 24 対応であることを公式の定義で確認した。
- 依存の更新確認: `.github/dependabot.yml` に Bundler と GitHub Actions の月次確認を設定した。自動マージは設定していない。
