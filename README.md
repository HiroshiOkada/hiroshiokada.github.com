# Hiroshi Okada

Hiroshi Okada の GitHub Pages サイトです。公開ページの本文は Markdown で管理し、GitHub Actions で HTML に変換して公開します。

- 公開サイト: https://hiroshiokada.github.io/
- アイコン: [me.jpg](me.jpg)
- 公開ページの本文: [index.md](index.md)

## Markdown の編集と公開

1. `index.md` を編集します。見出し、プロジェクト名、リンク、説明は通常の Markdown で記述できます。
2. 変更を `main` に反映し、GitHub に push します。
3. GitHub の **Actions → GitHub Pages の公開** で成功を確認すると、公開サイトに変更が反映されます。

例:

```sh
git add index.md
git commit -m "Update homepage"
git push origin main
```

- 公開対象は `main` です。`master` や作業ブランチへの push では公開しません。
- 生成された `index.html` を編集・コミットする必要はありません。`_site/` は生成物の出力先で、Git の管理対象外です。
- `index.md` 先頭の `---` で囲まれた `layout`、`title`、`lang` は Jekyll の設定です。残したまま、その下の本文を編集してください。
- アイコンを差し替える場合は `me.jpg` を更新するか、Markdown 内の画像パスを変更してください。
- サイトの URL は従来と同じです。生成した HTML と画像が公開され、README などの管理用ファイルはアップロードされません。

## 初回の設定

このリポジトリの初回設定と公開確認は実施済みです。通常の公開は `main` への push だけで実行されます。再設定や別リポジトリで同じ構成を使う場合の手順は次のとおりです。

1. **公開する変更を含む `main` を GitHub に反映します**。ローカルに `main` がなければ `master` の内容を引き継いで `git switch -c main` で作成し、あれば `git switch main` で切り替えてから、次を実行します。この push により、GitHub 上に `main` が作成されます。
   ```sh
   git push -u origin main
   ```
2. リポジトリの **Settings → General → Default branch** を `main` にします。既存の `master` は履歴として残せます。
3. **Settings → Pages → Build and deployment → Source** を **GitHub Actions** に変更します。`master` ブランチからの公開設定から切り替えても、公開 URL は変わりません。
4. **Settings → Environments → github-pages → Deployment branches and tags** で、`main` からの公開を許可します。ブランチを限定する場合は `Selected branches and tags` を選び、`main` を追加して公開不要の `master` の許可を外します。`master` ブランチ自体は削除しません。
5. 公開権限が制限されている場合は、**Settings → Actions → General → Workflow permissions** などで、このワークフローに `contents: read`、`pages: write`、`id-token: write` の使用を許可します。個人リポジトリで制限していない場合、PAT や追加の secrets は不要です。
6. **Actions → GitHub Pages の公開 → Run workflow** から、ブランチ `main` を選んで実行します。以後は `main` への push で自動公開されます。

`github-pages` 環境で実行前の承認が必要な場合は、リポジトリの管理者が承認してください。ブランチ制限の設定が不足していると、変換に成功しても公開が拒否されます。

## ファイル構成

| ファイル | 役割 |
| --- | --- |
| `index.md` | 公開する本文と見出し |
| `_layouts/default.html` | HTML の外枠、タイトル、日本語設定、アイコンのスタイル |
| `me.jpg` | プロフィールアイコン |
| `_config.yml` | Markdown の変換方法と公開対象外の設定 |
| `Gemfile` / `Gemfile.lock` | Jekyll と実行用依存関係、解決済みのバージョン |
| `.ruby-version` | Ruby 3.4 系の指定 |
| `.github/workflows/pages.yml` | 変換、アップロード、公開を行う GitHub Actions |
| `.github/dependabot.yml` | 依存の更新候補を毎月確認する設定 |
| `tests/test_site.py` | 移行元の内容、生成 HTML、画像の HTTP 応答などのテスト |

## 安定した実行環境と更新方針

2026-12-31 に公式情報を確認し、次の安定した環境を採用しています。

- **ランナー**: GitHub が安定版として管理する `ubuntu-latest`。プレビュー版は使用しません。
- **Ruby**: 保守中の [3.4 系](https://www.ruby-lang.org/en/downloads/branches/)。`.ruby-version` では `3.4` と指定し、同じ系列の最新パッチを使用します。
- **Jekyll**: 現行安定版の [4.4.1](https://github.com/jekyll/jekyll/releases)。Gem の依存関係は `Gemfile.lock` に固定し、ビルドの再現性を保ちます。
- **公式 Actions**: `checkout@v7`、`ruby/setup-ruby@v1`、`configure-pages@v6`、`upload-pages-artifact@v5`、`deploy-pages@v5`。Node.js 24 対応の現行版で、同じメジャー系列の修正版を利用します。

Dependabot が Bundler と GitHub Actions の更新候補を毎月 PR で通知します。変更内容とビルド結果を確認してから手動でマージしてください。自動マージは設定していません。Ruby の系列や Jekyll 自体の更新は、公式のリリース情報とサポート状況を確認して判断します。

## ローカルで確認する

ローカル確認には Ruby 3.4 系と Bundler が必要です。日々の Markdown 編集と push による公開には、ローカルの Ruby 環境は不要です。

```sh
bundle install
JEKYLL_ENV=production bundle exec jekyll build --strict_front_matter
python3 -m unittest discover -s tests -v
bundle exec jekyll serve --host 127.0.0.1 --port 4000
```

プレビューは http://127.0.0.1:4000/ で確認できます。生成物は `_site/` に出力されます。

テストは、移行時の見出し・リンク・説明が変わっていないことも確認します。意図してリンクを変更した場合は、`tests/test_site.py` の期待値も更新してください。

## 困ったとき

- **変換に失敗する**: Actions の `build` ジョブを確認します。Markdown 先頭の設定や、Gem の依存エラーが原因でないか確認してください。変換に失敗した場合は公開されません。
- **公開に失敗する**: Actions の `deploy` ジョブを確認します。Pages の Source が GitHub Actions か、公開権限や環境の承認に問題がないか確認してください。
- **手動で再公開する**: **Actions → GitHub Pages の公開 → Run workflow** で `main` を選びます。
- **公開後に変更を取り消す**: GitHub で対象のコミットを revert し、`main` に反映して push します。

参考: [公開元の設定](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)、[GitHub Pages のワークフロー](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)、[Jekyll と GitHub Actions](https://jekyllrb.com/docs/continuous-integration/github-actions/)。

## プロジェクト

- [RGB カラー名変換ツール](https://hiroshiokada.github.io/color-name/) - RGB カラーを名前に変換するツール
- [ESP-IDF 日本語ドキュメント](https://hiroshiokada.github.io/esp-idf/) - Espressif Systems 社公式ドキュメントの日本語版フォーク
- [フローチャート作成ツール](https://hiroshiokada.github.io/flowchart-drawing-tool/) - ブラウザでフローチャートやダイアグラムを作成・編集・保存できる SPA
- [14分で学ぶ JavaScript（翻訳版）](https://hiroshiokada.github.io/javascript-in-14-minutes/) - JavaScript の基礎を学ぶ短時間チュートリアル
- [セキュリティインシデントニュース](https://hiroshiokada.github.io/security-incident-news/) - 日本と世界のセキュリティニュース
