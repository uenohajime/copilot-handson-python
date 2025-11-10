# TODO 管理アプリケーション

シンプルなコマンドライン TODO 管理ツール

## 機能

- TODO の追加
- TODO の一覧表示
- TODO の削除
- 優先度管理（low, medium, high）

## 使用方法

```bash
# TODO を一覧表示
python main.py list

# TODO を追加
python main.py add "買い物に行く" medium

# TODO を削除
python main.py delete 1
```

## ファイル構成

- `todo_app/` - メインパッケージ
  - `models.py` - データモデル
  - `storage.py` - データ永続化
  - `cli.py` - CLI インターフェース
- `main.py` - エントリーポイント
