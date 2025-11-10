# 演習11: GitHub Copilot Instructions - カスタム指示による動作制御

## 目標

- GitHub Copilot Instructions の仕組みと効果を理解する
- プロジェクト固有のコーディング規約を Copilot に適用する方法を学ぶ
- Instructions の有無による Copilot の動作の違いを体験する
- チーム開発での Instructions の活用方法を習得する

## 所要時間

45分

## 前提条件

- 演習1-4を完了していること
- GitHub Copilot の基本操作に慣れていること
- Python と FastAPI の基礎知識

## Copilot Instructions とは

GitHub Copilot Instructions は、プロジェクトやワークスペース固有のコーディング規約、ベストプラクティス、制約条件を Copilot に指示するための機能です。

### Instructions の配置場所

1. **ワークスペースレベル**: `.github/copilot-instructions.md`
   - プロジェクト全体に適用される
   - チーム全体で共有
   - Git でバージョン管理可能

2. **ユーザーレベル**: VS Code の設定
   - 個人の好みやスタイル
   - すべてのプロジェクトに適用

3. **優先順位**: ワークスペース > ユーザー

### Instructions が有効なシーン

- ✅ 特定のライブラリやフレームワークの使用を強制
- ✅ セキュリティ要件の遵守
- ✅ コーディング規約の統一
- ✅ 特定のパターンやアンチパターンの指示
- ✅ ドキュメント形式の統一
- ✅ エラーハンドリングの標準化

## 演習内容

### パート A: Instructions なしの動作確認（10分）

#### タスク1: ベースラインの確立

Instructions ファイルが**存在しない**状態で、Copilot がどのようなコードを生成するか確認します。

1. **新しいプロジェクトディレクトリを作成**

```bash
mkdir exercises/11_copilot_instructions/demo-project
cd exercises/11_copilot_instructions/demo-project
```

2. **基本的な API エンドポイントを生成**

新しいファイル `app.py` を作成し、以下のコメントを追加：

```python
# FastAPI でユーザー管理 API を作成してください
# - ユーザー登録エンドポイント（POST /users）
# - ユーザー一覧取得（GET /users）
# - ユーザー詳細取得（GET /users/{user_id}）
# - エラーハンドリングを含める
```

Tab キーで Copilot の提案を受け入れ、生成されたコードを確認します。

3. **生成されたコードの特徴を記録**

以下の観点で生成されたコードを分析：

- [ ] 使用されているライブラリ（Pydantic、typing など）
- [ ] エラーハンドリングの方法
- [ ] バリデーションの有無と方法
- [ ] ドキュメント文字列の形式
- [ ] 命名規則（スネークケース、キャメルケースなど）
- [ ] 型ヒントの使用状況
- [ ] レスポンスモデルの定義方法

**結果を `observations_without_instructions.md` に記録してください。**

### パート B: 基本的な Instructions の作成と適用（15分）

#### タスク2: Instructions ファイルの作成

プロジェクトルートに `.github` ディレクトリを作成し、`copilot-instructions.md` を追加：

```bash
mkdir -p .github
```

`.github/copilot-instructions.md` を以下の内容で作成：

```markdown
# Copilot Instructions for Demo Project

## コーディング規約

### 必須要件

1. **型ヒント**: すべての関数とメソッドに型ヒントを必須とする
2. **Docstring**: Google スタイルの docstring を必須とする
3. **エラーハンドリング**: カスタム例外クラスを使用する
4. **ロギング**: すべての重要な操作でログを記録する
5. **バリデーション**: Pydantic V2 を使用する

### 禁止事項

1. `print()` でのデバッグ（ロギングを使用すること）
2. ベアの `except:` 句（具体的な例外を指定すること）
3. グローバル変数の使用
4. ハードコードされた設定値（環境変数を使用）

### 命名規則

- 関数・変数: スネークケース（`get_user_data`）
- クラス: パスカルケース（`UserService`）
- 定数: アッパースネークケース（`MAX_RETRY_COUNT`）
- プライベートメソッド: アンダースコアプレフィックス（`_validate_input`）

### ドキュメント形式

```python
def function_name(param1: str, param2: int) -> bool:
    """関数の簡単な説明。

    Args:
        param1: パラメータ1の説明
        param2: パラメータ2の説明

    Returns:
        戻り値の説明

    Raises:
        ValueError: 発生する可能性のある例外の説明
    """
```

### セキュリティ要件

1. パスワードは必ず bcrypt でハッシュ化
2. 入力値は必ず検証とサニタイゼーション
3. SQL クエリはパラメータ化クエリを使用
4. API キーや秘密情報は環境変数から取得

### パフォーマンス

1. データベースクエリは最小限に
2. 可能な限り非同期処理を使用
3. キャッシュ可能なデータはキャッシュ
```

#### タスク3: Instructions 適用後の動作確認

VS Code を再起動するか、Copilot をリロードします：

- コマンドパレット（Ctrl+Shift+P / Cmd+Shift+P）
- "Developer: Reload Window" を実行

新しいファイル `app_with_instructions.py` を作成し、**同じコメント**を追加：

```python
# FastAPI でユーザー管理 API を作成してください
# - ユーザー登録エンドポイント（POST /users）
# - ユーザー一覧取得（GET /users）
# - ユーザー詳細取得（GET /users/{user_id}）
# - エラーハンドリングを含める
```

Tab キーで Copilot の提案を受け入れます。

#### タスク4: 違いの分析と比較

生成された2つのコード（`app.py` と `app_with_instructions.py`）を比較：

**比較ポイント**:

1. **型ヒント**
   - Instructions なし: 
   - Instructions あり:

2. **Docstring**
   - Instructions なし:
   - Instructions あり:

3. **エラーハンドリング**
   - Instructions なし:
   - Instructions あり:

4. **ロギング**
   - Instructions なし:
   - Instructions あり:

5. **バリデーション**
   - Instructions なし:
   - Instructions あり:

**結果を `comparison_report.md` に記録してください。**

### パート C: 高度な Instructions の活用（20分）

#### タスク5: プロジェクト固有の Instructions

実際のプロジェクトのニーズに合わせた Instructions を作成します。

演習4のタスク管理アプリのディレクトリに移動し、`.github/copilot-instructions.md` を作成：

```markdown
# Task Management API - Copilot Instructions

## アーキテクチャ

このプロジェクトはクリーンアーキテクチャを採用しています：

- `domain/`: ビジネスロジックとエンティティ
- `application/`: ユースケース層
- `infrastructure/`: データベース、外部API
- `presentation/`: API エンドポイント

## 使用技術スタック

### 必須ライブラリ

- **Web フレームワーク**: FastAPI 0.104+
- **ORM**: SQLAlchemy 2.0+
- **バリデーション**: Pydantic V2
- **認証**: python-jose[cryptography]
- **パスワードハッシュ**: bcrypt
- **非同期処理**: asyncio

### 禁止ライブラリ

- Flask（FastAPI を使用）
- Django ORM（SQLAlchemy を使用）
- Pydantic V1（V2 を使用）

## データベース規約

### マイグレーション

- Alembic を使用してマイグレーションを管理
- すべてのモデル変更は必ずマイグレーションを作成

### クエリ

```python
# Good: 非同期クエリ
async def get_tasks(db: AsyncSession):
    result = await db.execute(select(Task))
    return result.scalars().all()

# Bad: 同期クエリ
def get_tasks(db: Session):
    return db.query(Task).all()
```

### N+1 問題の回避

```python
# Good: eager loading
tasks = await db.execute(
    select(Task).options(selectinload(Task.owner))
)

# Bad: lazy loading で N+1
tasks = await db.execute(select(Task))
for task in tasks:
    print(task.owner.name)  # N+1 クエリ発生
```

## API エンドポイント規約

### URL 設計

- RESTful な URL 構造
- 複数形を使用（`/tasks` not `/task`）
- リソースの階層構造を反映（`/users/{user_id}/tasks`）

### レスポンス形式

```python
# 成功レスポンス
{
    "success": true,
    "data": { ... },
    "message": "Operation completed successfully"
}

# エラーレスポンス
{
    "success": false,
    "error": {
        "code": "TASK_NOT_FOUND",
        "message": "Task with ID 123 not found",
        "details": { ... }
    }
}
```

### ステータスコード

- 200: 成功（GET、PUT）
- 201: 作成成功（POST）
- 204: 成功、レスポンスなし（DELETE）
- 400: バリデーションエラー
- 401: 認証エラー
- 403: 権限エラー
- 404: リソース未発見
- 500: サーバーエラー

## 認証・認可

### JWT トークン

```python
# トークン生成
def create_access_token(user_id: int) -> str:
    payload = {
        "sub": str(user_id),
        "exp": datetime.utcnow() + timedelta(hours=24)
    }
    return jwt.encode(payload, SECRET_KEY, algorithm="HS256")

# トークン検証
async def get_current_user(token: str = Depends(oauth2_scheme)) -> User:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        user_id = int(payload["sub"])
        return await get_user_by_id(user_id)
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")
```

### パーミッション

```python
# デコレータでパーミッションチェック
@require_permission("task:write")
async def create_task(task: TaskCreate, current_user: User = Depends(get_current_user)):
    ...
```

## テスト規約

### テスト構造

```
tests/
├── unit/           # ユニットテスト
├── integration/    # 統合テスト
└── e2e/           # E2Eテスト
```

### テストの命名

```python
def test_create_task_success():
    """正常系: タスクが正しく作成される"""
    ...

def test_create_task_invalid_title():
    """異常系: タイトルが不正な場合はエラー"""
    ...
```

### フィクスチャ

```python
@pytest.fixture
async def db_session():
    """テスト用データベースセッション"""
    ...

@pytest.fixture
def sample_user():
    """テスト用サンプルユーザー"""
    ...
```

## ログ規約

### ログレベル

- `DEBUG`: 開発時の詳細情報
- `INFO`: 重要な操作の記録
- `WARNING`: 警告（処理は続行）
- `ERROR`: エラー（処理失敗）
- `CRITICAL`: クリティカルエラー（システム停止）

### ログフォーマット

```python
import logging
from typing import Any

logger = logging.getLogger(__name__)

# Good: 構造化ログ
logger.info(
    "Task created",
    extra={
        "task_id": task.id,
        "user_id": user.id,
        "title": task.title
    }
)

# Bad: 文字列連結
logger.info(f"Task {task.id} created by user {user.id}")
```

## エラーハンドリング

### カスタム例外

```python
class TaskNotFoundError(Exception):
    """タスクが見つからない場合の例外"""
    def __init__(self, task_id: int):
        self.task_id = task_id
        super().__init__(f"Task with ID {task_id} not found")

class UnauthorizedError(Exception):
    """認証エラー"""
    pass
```

### 例外ハンドラ

```python
@app.exception_handler(TaskNotFoundError)
async def task_not_found_handler(request: Request, exc: TaskNotFoundError):
    return JSONResponse(
        status_code=404,
        content={
            "success": false,
            "error": {
                "code": "TASK_NOT_FOUND",
                "message": str(exc),
                "task_id": exc.task_id
            }
        }
    )
```

## パフォーマンス最適化

### キャッシング

```python
from functools import lru_cache

@lru_cache(maxsize=100)
def get_user_permissions(user_id: int) -> list[str]:
    """ユーザーの権限をキャッシュ"""
    ...
```

### 非同期処理

```python
# Good: 非同期
async def fetch_multiple_tasks(task_ids: list[int]) -> list[Task]:
    tasks = await asyncio.gather(*[
        get_task(task_id) for task_id in task_ids
    ])
    return tasks

# Bad: 同期ループ
def fetch_multiple_tasks(task_ids: list[int]) -> list[Task]:
    tasks = []
    for task_id in task_ids:
        tasks.append(get_task(task_id))  # 順次実行
    return tasks
```

## セキュリティチェックリスト

新しいコードを書く際は、以下を必ず確認：

- [ ] 入力値のバリデーション
- [ ] SQL インジェクション対策（パラメータ化クエリ）
- [ ] XSS 対策（出力のエスケープ）
- [ ] CSRF 対策（トークン検証）
- [ ] 認証・認可チェック
- [ ] レート制限の実装
- [ ] センシティブ情報のログ出力禁止
- [ ] パスワードの安全なハッシュ化

## コードレビュー基準

Pull Request を作成する前に確認：

- [ ] すべてのテストが合格
- [ ] カバレッジが 80% 以上
- [ ] Lint エラーがない（flake8、mypy）
- [ ] ドキュメントが更新されている
- [ ] マイグレーションが含まれている（必要な場合）
- [ ] セキュリティチェックリスト完了
```

#### タスク6: Instructions 適用の効果測定

新機能を追加して、Instructions の効果を確認：

```python
# 以下の機能を追加してください：
# - タスクへのコメント機能（POST /tasks/{task_id}/comments）
# - コメント一覧取得（GET /tasks/{task_id}/comments）
# - コメント削除（DELETE /comments/{comment_id}）
# - 権限チェック（自分のコメントのみ削除可能）
```

Copilot が生成したコードが Instructions に従っているか確認：

**チェック項目**:
- [ ] クリーンアーキテクチャの層分離
- [ ] 非同期クエリの使用
- [ ] Google スタイルの docstring
- [ ] カスタム例外クラス
- [ ] 構造化ログ
- [ ] JWT 認証
- [ ] パーミッションチェック
- [ ] RESTful な URL 設計
- [ ] 標準的なレスポンス形式

#### タスク7: Instructions のバージョン管理

`.github/copilot-instructions.md` を Git で管理：

```bash
git add .github/copilot-instructions.md
git commit -m "Add Copilot instructions for consistent code generation"
git push origin main
```

チームメンバーが同じ Instructions を使用できるようになります。

#### タスク8: Instructions の段階的な改善

実際の開発で気づいた問題を Instructions に反映：

**改善例**:

1. **問題**: Copilot が古いライブラリの使い方を提案
   ```markdown
   ## 使用技術スタック
   
   ### 禁止事項
   - SQLAlchemy 1.x の ORM パターン（2.0 スタイルを使用）
   ```

2. **問題**: セキュリティ上の懸念
   ```markdown
   ## セキュリティ要件
   
   - JWT トークンのシークレットキーは 32 文字以上
   - パスワードは最低 8 文字、大小英数字と記号を含む
   ```

3. **問題**: パフォーマンス問題
   ```markdown
   ## パフォーマンス
   
   - ページネーションは cursor-based を使用（offset-based は禁止）
   - N+1 問題を避けるため、selectinload または joinedload を使用
   ```

## チェックリスト

演習を完了するために、以下を確認してください：

### パート A: ベースライン確認
- [ ] Instructions なしで API コードを生成した
- [ ] 生成されたコードの特徴を記録した
- [ ] 観察結果を `observations_without_instructions.md` に記録した

### パート B: 基本的な Instructions
- [ ] `.github/copilot-instructions.md` を作成した
- [ ] Instructions 適用後に同じコードを生成した
- [ ] 2つのコードの違いを比較・分析した
- [ ] 比較レポートを `comparison_report.md` に作成した
- [ ] Instructions の効果を確認できた

### パート C: 高度な活用
- [ ] プロジェクト固有の Instructions を作成した
- [ ] 新機能を追加して Instructions の効果を確認した
- [ ] すべてのチェック項目を満たすコードが生成された
- [ ] Instructions を Git で管理した
- [ ] 実際の開発で得た知見を Instructions に反映した

## ヒント

### Instructions 作成のベストプラクティス

1. **具体的に書く**
   ```markdown
   # Bad: 曖昧
   - エラーハンドリングを適切に行う
   
   # Good: 具体的
   - すべての例外は CustomException を継承したクラスで定義
   - 例外メッセージには必ずエラーコードを含める
   - HTTPException には適切なステータスコードを設定
   ```

2. **コード例を含める**
   ```markdown
   ### エラーハンドリング
   
   ```python
   # Good example
   try:
       result = await process_data(data)
   except ValidationError as e:
       logger.error("Validation failed", extra={"error": str(e)})
       raise HTTPException(status_code=400, detail=str(e))
   ```
   ```

3. **禁止事項を明確に**
   ```markdown
   ### 禁止事項
   
   - ❌ `eval()` や `exec()` の使用
   - ❌ グローバル変数でのステート管理
   - ❌ 生のSQLクエリ（ORMを使用）
   ```

4. **優先順位を示す**
   ```markdown
   ### パフォーマンス最適化の優先順位
   
   1. データベースクエリの最適化（最優先）
   2. キャッシング戦略
   3. 非同期処理の活用
   4. コード最適化
   ```

### Instructions の効果を最大化

1. **定期的な更新**
   - 新しいベストプラクティスを追加
   - 非推奨パターンを明記
   - チームからのフィードバックを反映

2. **チーム内での共有**
   - Pull Request で Instructions の変更をレビュー
   - 変更理由をコミットメッセージに記載
   - ドキュメントとして README にリンク

3. **効果測定**
   - 生成されたコードの品質を定期的にレビュー
   - Instructions の有無でコード品質を比較
   - チームメンバーからフィードバックを収集

### トラブルシューティング

**問題**: Instructions が適用されていない

**解決策**:
```bash
# VS Code をリロード
Ctrl+Shift+P (Cmd+Shift+P) > "Developer: Reload Window"

# Copilot を再起動
Ctrl+Shift+P > "GitHub Copilot: Restart"

# ファイル名を確認
# 正: .github/copilot-instructions.md
# 誤: .github/copilot-instruction.md (s が抜けている)
```

**問題**: Instructions が部分的にしか適用されない

**解決策**:
- Instructions の内容が具体的か確認
- コード例を含めて明確に指示
- 矛盾する指示がないか確認

**問題**: Copilot が古いパターンを提案

**解決策**:
```markdown
## バージョン情報

このプロジェクトは以下のバージョンを使用：
- Python 3.11+
- FastAPI 0.104+
- SQLAlchemy 2.0+ （1.x パターンは使用しない）
- Pydantic V2 （V1 パターンは使用しない）

古いバージョンのパターンを提案しないでください。
```

## 拡張アイデア

### レベル1（実践）
- [ ] 複数のプロジェクトタイプ用の Instructions テンプレート作成
- [ ] チーム固有のコーディング規約を Instructions に反映
- [ ] Instructions と ESLint/Flake8 ルールの同期

### レベル2（高度）
- [ ] Instructions の効果を定量的に測定（コード品質メトリクス）
- [ ] 言語・フレームワーク別の Instructions ライブラリ
- [ ] CI/CD で Instructions の遵守を自動チェック

### レベル3（エキスパート）
- [ ] Instructions の自動生成（既存コードベースから学習）
- [ ] チーム全体でのベストプラクティスの自動収集と更新
- [ ] Instructions の A/B テスト（効果測定）
- [ ] 組織レベルの Instructions 標準化

## 参考資料

### GitHub Copilot
- [GitHub Copilot Documentation - Custom Instructions](https://docs.github.com/en/copilot/customizing-copilot/adding-custom-instructions-for-github-copilot)
- [Best Practices for Custom Instructions](https://github.blog/changelog/2024-03-25-custom-instructions-for-github-copilot/)

### コーディング規約
- [PEP 8 -- Style Guide for Python Code](https://peps.python.org/pep-0008/)
- [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html)
- [The Zen of Python](https://peps.python.org/pep-0020/)

### クリーンアーキテクチャ
- [Clean Architecture - Robert C. Martin](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html)
- [The Clean Code Blog](https://blog.cleancoder.com/)

### セキュリティ
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [OWASP API Security Top 10](https://owasp.org/www-project-api-security/)

## ベストプラクティス

### Instructions ファイルの構造

```markdown
# プロジェクト名 - Copilot Instructions

## 概要
プロジェクトの簡単な説明

## アーキテクチャ
使用しているアーキテクチャパターン

## 技術スタック
- 使用するライブラリとバージョン
- 禁止するライブラリ

## コーディング規約
- 命名規則
- ファイル構造
- インポート順序

## ベストプラクティス
- パフォーマンス
- セキュリティ
- エラーハンドリング

## コード例
具体的なコード例（Good / Bad）

## チェックリスト
コードレビュー時の確認事項
```

### チーム開発での活用

1. **オンボーディング**
   - 新メンバーは Instructions を読むだけでコーディング規約を理解
   - Copilot が自動的に規約に従ったコードを生成

2. **コードレビュー**
   - Instructions に基づいて一貫性をチェック
   - 規約違反を自動的に防止

3. **知識の共有**
   - ベストプラクティスを Instructions に蓄積
   - チーム全体で知見を共有

### Instructions の進化

```markdown
# Version History

## v1.0 (2025-01-01)
- 初版作成
- 基本的なコーディング規約

## v1.1 (2025-02-01)
- セキュリティ要件を追加
- パフォーマンス最適化ガイドライン追加

## v2.0 (2025-03-01)
- クリーンアーキテクチャパターンに移行
- 非同期処理のベストプラクティス追加
```

## 次のステップ

この演習を完了したら、以下を実践してみましょう：

1. **実プロジェクトでの適用**
   - 現在のプロジェクトに Instructions を作成
   - チームでレビューして改善
   - 効果を測定してフィードバック

2. **継続的な改善**
   - コードレビューで気づいた点を Instructions に反映
   - 新しいベストプラクティスを追加
   - 定期的に見直して更新

3. **組織レベルでの標準化**
   - 複数のプロジェクトで共通の Instructions を作成
   - 組織のコーディング規約と同期
   - ナレッジベースとして活用

4. **ツールとの統合**
   - Linter や Formatter と Instructions を統合
   - CI/CD で Instructions の遵守を自動チェック
   - IDE の設定と連携

## 参考資料

- 解答例: `../../solutions/11_copilot_instructions/`
