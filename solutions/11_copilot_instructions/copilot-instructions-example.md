# GitHub Copilot カスタム指示

## コーディング規約

### Python スタイル

1. **型ヒント必須**
   - すべての関数に型ヒントを付ける
   - `from typing import` を使用

2. **Docstring スタイル**
   - Google スタイルの docstring を使用
   - 引数、戻り値、例外を記述

3. **命名規則**
   - 変数・関数: スネークケース (`my_variable`)
   - クラス: パスカルケース (`MyClass`)
   - 定数: 大文字スネークケース (`MAX_SIZE`)

### エラーハンドリング

1. **カスタム例外クラス**
   ```python
   class ApplicationError(Exception):
       """アプリケーション固有のエラー"""
       pass
   ```

2. **適切な例外処理**
   - ベア `except` を使用しない
   - 具体的な例外をキャッチ
   - エラーメッセージを明確に

### ロギング

1. **構造化ログ**
   - JSON 形式でログを出力
   - 適切なログレベルを使用

2. **ロガーの使用**
   ```python
   import logging
   
   logger = logging.getLogger(__name__)
   logger.info("処理を開始", extra={"user_id": user_id})
   ```

## セキュリティ要件

1. **入力検証**
   - すべてのユーザー入力を検証
   - Pydantic モデルを使用

2. **SQL インジェクション対策**
   - ORM（SQLAlchemy）を使用
   - パラメータ化クエリ

3. **認証・認可**
   - JWT トークンを使用
   - パーミッションチェックを実装

## 禁止事項

❌ `print` を使ったデバッグ（ロガーを使用）
❌ ベア `except` ブロック
❌ ハードコードされた認証情報
❌ SQL 文字列の直接構築
❌ 型ヒントなしの関数

## 推奨事項

✅ Pydantic V2 を使用
✅ 非同期処理（async/await）
✅ 包括的なエラーハンドリング
✅ ユニットテスト（pytest）
✅ コードカバレッジ 80% 以上

## コード例

### Good ✅

```python
from typing import Optional
import logging

logger = logging.getLogger(__name__)

async def get_user_by_id(user_id: int) -> Optional[User]:
    """
    ID でユーザーを取得
    
    Args:
        user_id: ユーザーID
    
    Returns:
        ユーザーオブジェクト、見つからない場合は None
    
    Raises:
        DatabaseError: データベースエラーが発生した場合
    """
    try:
        user = await db.query(User).filter(User.id == user_id).first()
        logger.info("ユーザー取得", extra={"user_id": user_id})
        return user
    except DatabaseError as e:
        logger.error("ユーザー取得エラー", extra={"error": str(e)})
        raise
```

### Bad ❌

```python
def get_user(id):  # 型ヒントなし、docstring なし
    try:
        query = f"SELECT * FROM users WHERE id = {id}"  # SQL インジェクション
        user = db.execute(query)
        print(f"Found user: {user}")  # print デバッグ
        return user
    except:  # ベア except
        return None
```
