# Markdown で管理する GitHub Pages

## ゴール

既存の https://hiroshiokada.github.io/ の内容を Markdown で管理し、GitHub Actions で HTML に変換して公開できるようにする。

## 公開後の動作

1. `index.md` などの Markdown を編集する。
2. 変更を `main` に反映し、GitHub に push する。
3. GitHub Actions が Jekyll で HTML に変換する。
4. 変換済みの HTML と画像を GitHub Pages に公開する。

公開用の HTML をリポジトリへコミットする必要はなく、サイトの URL も変更しない。

## 方針

- 既存の見出し、アイコン、5 件のリンク、リンク先、リンクの説明を引き継ぐ。
- 本文は `index.md`、HTML の外枠は最小限の Jekyll レイアウトで管理する。
- Jekyll 4 系の安定版と、保守中の Ruby 3.4 系を使用する。プレビュー版は使用しない。
- 依存関係を lock ファイルで固定し、Actions と Gem の更新を月次で確認できるようにする。
- 公開用ワークフローは公式 Actions を使い、変換成功後にのみ公開する。
- 初回の公開元を GitHub Actions に切り替える手順と、日々の編集・公開手順を README に記載する。

## 完了条件

- [x] 既存のページ内容を Markdown に移行している。
- [ ] `main` への push で変換・アップロード・公開が実行される。
- [ ] 現行の安定した Actions と保守中の実行環境を使用している。
- [ ] ローカルで HTML 変換と既存内容の維持を確認している。
- [ ] Markdown の編集方法と初回設定を README で確認できる。
- [ ] GitHub への反映と公開設定の変更は、既存サイトへの影響を説明して許可を得てから実施し、結果を記録する。
