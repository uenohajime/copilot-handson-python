# 演習9: Advanced Agent Mode - エンタープライズアプリケーション開発

## 目標

- Agent モードの高度な活用方法を習得する
- 複雑なマルチレイヤーアーキテクチャの設計と実装を経験する
- Agent モードを使用したリファクタリングとコード品質改善を実践する
- 大規模プロジェクトでの Agent モードの効果的な活用方法を学ぶ

## 所要時間

90分

## 前提条件

- 演習1-8を完了していること
- GitHub Copilot の基本機能に精通していること
- Python、FastAPI、データベース設計の実務経験
- Docker と Kubernetes の基礎知識

## 演習内容

### パート A: エンタープライズレベルのマルチテナントアプリケーション構築（40分）

#### タスク1: アーキテクチャの設計

Agent モードに以下の複雑な要件を提示：

```
@workspace エンタープライズグレードのマルチテナント SaaS プラットフォームを設計・実装してください。

アーキテクチャ要件：
1. クリーンアーキテクチャ / ヘキサゴナルアーキテクチャ採用
   - Domain Layer（ビジネスロジック、エンティティ）
   - Application Layer（ユースケース、DTOs）
   - Infrastructure Layer（データベース、外部API）
   - Presentation Layer（API、WebSocket）

2. マルチテナント設計：
   - テナント分離戦略（Database per Tenant または Schema per Tenant）
   - テナントごとのリソース制限
   - テナント識別ミドルウェア
   - 動的データソーススイッチング

3. セキュリティ：
   - OAuth2 + JWT + リフレッシュトークン
   - RBAC（Role-Based Access Control）
   - API レート制限（テナント/ユーザー単位）
   - 入力検証とサニタイゼーション
   - SQL インジェクション対策
   - CORS とセキュリティヘッダー

4. 観測性（Observability）：
   - 構造化ログ（JSON 形式）
   - 分散トレーシング（OpenTelemetry）
   - メトリクス収集（Prometheus）
   - ヘルスチェックエンドポイント
   - APM 統合

5. パフォーマンス：
   - Redis キャッシング戦略
   - データベースクエリ最適化
   - N+1 問題の回避
   - バックグラウンドジョブ（Celery）
   - コネクションプーリング

6. データモデル：
   - User（ユーザー）
   - Tenant（テナント）
   - Organization（組織）
   - Project（プロジェクト）
   - Task（タスク）
   - Comment（コメント）
   - Audit Log（監査ログ）
   - Notification（通知）

7. API 設計：
   - RESTful API（HATEOAS 対応）
   - GraphQL エンドポイント（オプション）
   - WebSocket（リアルタイム通知）
   - Webhook 配信機能
   - API バージョニング（URL ベース）
   - ペイジネーション（cursor-based）
   - フィルタリング、ソート、検索

8. インフラストラクチャ：
   - Docker マルチステージビルド
   - Kubernetes マニフェスト（Deployment, Service, ConfigMap, Secret, Ingress）
   - Helm Chart
   - CI/CD パイプライン（GitHub Actions）
   - データベースマイグレーション（Alembic）

9. テスト戦略：
   - ユニットテスト（pytest、カバレッジ 80%以上）
   - 統合テスト（TestClient）
   - コントラクトテスト（Pact）
   - E2E テスト（Playwright）
   - パフォーマンステスト（Locust）
   - セキュリティテスト

10. ドキュメント：
    - OpenAPI 3.0 スペック
    - アーキテクチャ決定記録（ADR）
    - データベース ER 図
    - シーケンス図
    - デプロイメント図
    - 開発者ガイド
    - 運用ガイド
```

#### タスク2: Agent の実行と監視

Agent が以下を自律的に実行することを確認：

- [ ] プロジェクト構造の作成（レイヤー分離）
- [ ] ドメインモデルとエンティティの定義
- [ ] リポジトリパターンの実装
- [ ] ユースケース層の実装
- [ ] API エンドポイントの実装
- [ ] 認証・認可ミドルウェア
- [ ] データベーススキーマとマイグレーション
- [ ] キャッシング層の実装
- [ ] ログとトレーシングの設定
- [ ] Docker と Kubernetes の設定
- [ ] CI/CD パイプラインの設定
- [ ] 包括的なテストスイート

#### タスク3: 生成されたコードの検証

```bash
# 依存関係のインストール
cd exercises/09_advanced_agent_mode/enterprise-app
pip install -r requirements.txt
pip install -r requirements-dev.txt

# データベースのセットアップ
alembic upgrade head

# テストの実行
pytest --cov=app --cov-report=html --cov-report=term

# 静的解析
flake8 app/
mypy app/
black --check app/
isort --check app/

# セキュリティスキャン
bandit -r app/
safety check

# アプリケーションの起動
uvicorn app.main:app --reload

# 別ターミナルで Celery ワーカー起動
celery -A app.celery worker --loglevel=info

# 別ターミナルで Celery Beat 起動
celery -A app.celery beat --loglevel=info

# API ドキュメント確認
# http://localhost:8000/docs
# http://localhost:8000/redoc

# メトリクス確認
# http://localhost:8000/metrics
```

### パート B: レガシーコードのリファクタリングと modernization（30分）

#### タスク4: レガシーコードの分析とリファクタリング

演習2で作成したレガシー計算機コードを Agent に分析させ、エンタープライズレベルにリファクタリング：

```
@workspace exercises/02_copilot_edits/legacy_calculator.py を分析し、以下の改善を実施してください：

1. デザインパターンの適用：
   - Strategy Pattern（演算戦略）
   - Factory Pattern（計算機生成）
   - Command Pattern（操作履歴）
   - Observer Pattern（結果通知）

2. SOLID 原則の適用：
   - 単一責任原則（SRP）
   - オープン・クローズド原則（OCP）
   - リスコフの置換原則（LSP）
   - インターフェース分離原則（ISP）
   - 依存性逆転原則（DIP）

3. 高度な機能追加：
   - 計算履歴の永続化
   - 複雑な数式のパース（Shunting Yard アルゴリズム）
   - 変数のサポート
   - カスタム関数の定義
   - マクロ機能
   - プラグインシステム

4. エラーハンドリング：
   - カスタム例外階層
   - エラーリカバリー戦略
   - 詳細なエラーメッセージ
   - ロギング統合

5. パフォーマンス最適化：
   - メモ化（キャッシング）
   - 並列計算のサポート
   - 遅延評価

6. テスタビリティ：
   - 依存性注入（DI）
   - モック可能な設計
   - テストダブルの活用
   - プロパティベーステスト

7. ドキュメント：
   - 包括的な docstring
   - 使用例
   - アーキテクチャ説明
   - API リファレンス
```

#### タスク5: マイクロサービスへの分割

タスク管理アプリケーションをマイクロサービスアーキテクチャに分割：

```
@workspace 演習4の Web アプリケーションをマイクロサービスに分割してください：

マイクロサービス構成：
1. Auth Service（認証サービス）
   - ユーザー登録・ログイン
   - トークン管理
   - パスワードリセット

2. User Service（ユーザーサービス）
   - ユーザープロファイル管理
   - チーム管理
   - 権限管理

3. Task Service（タスクサービス）
   - タスク CRUD
   - タスク割り当て
   - タスクステータス管理

4. Notification Service（通知サービス）
   - メール通知
   - Webhook 配信
   - リアルタイム通知（WebSocket）

5. Analytics Service（分析サービス）
   - タスク統計
   - レポート生成
   - ダッシュボードデータ

6. API Gateway
   - ルーティング
   - 認証・認可
   - レート制限
   - リクエスト/レスポンス変換

サービス間通信：
- 同期通信：gRPC または REST
- 非同期通信：RabbitMQ または Kafka
- サービスディスカバリー：Consul または Kubernetes Service
- サーキットブレーカー：Resilience4j パターン
- 分散トレーシング：Jaeger

各サービスに必要なもの：
- Dockerfile
- Kubernetes マニフェスト
- Helm Chart
- OpenAPI スペック
- ユニット/統合テスト
- ヘルスチェック
- メトリクスエンドポイント
```

### パート C: パフォーマンスチューニングとスケーラビリティ（20分）

#### タスク6: パフォーマンス最適化

```
@workspace パート A で作成したアプリケーションのパフォーマンス最適化を実施してください：

1. データベース最適化：
   - インデックス戦略の見直し
   - クエリ最適化（EXPLAIN ANALYZE）
   - N+1 問題の解決
   - パーティショニング戦略
   - レプリケーション設定

2. キャッシング戦略：
   - Redis によるクエリキャッシング
   - セッションキャッシュ
   - アプリケーションレベルキャッシュ
   - CDN 統合
   - キャッシュ無効化戦略

3. 非同期処理：
   - Celery タスクキューの最適化
   - バッチ処理の実装
   - ストリーミング処理
   - バックプレッシャー対策

4. API 最適化：
   - レスポンス圧縮
   - フィールド選択（Sparse Fieldsets）
   - バッチリクエスト
   - GraphQL DataLoader パターン

5. 負荷テストと分析：
   - Locust でのシナリオテスト
   - ボトルネックの特定
   - パフォーマンスプロファイリング
   - メモリリーク検出

6. スケーリング戦略：
   - 水平スケーリング設定（HPA）
   - データベース読み取りレプリカ
   - シャーディング戦略
   - ステートレス設計の徹底
```

#### タスク7: 監視とアラートの設定

```
@workspace 本番環境向けの包括的な監視とアラート設定を追加してください：

1. メトリクス収集：
   - Prometheus メトリクス
   - ビジネスメトリクス（カスタムメトリクス）
   - SLI/SLO 定義
   - ゴールデンシグナル（レイテンシ、トラフィック、エラー、飽和度）

2. ログ管理：
   - 構造化ログ（JSON）
   - ログレベルの動的変更
   - ログ集約（ELK Stack）
   - ログローテーション

3. トレーシング：
   - OpenTelemetry 統合
   - スパンとトレースの設計
   - サービス依存関係マップ

4. アラート設定：
   - Prometheus AlertManager 設定
   - アラートルール定義
   - エスカレーションポリシー
   - インシデント対応手順

5. ダッシュボード：
   - Grafana ダッシュボード
   - サービスメトリクス
   - インフラメトリクス
   - ビジネスメトリクス
```

## チェックリスト

演習を完了するために、以下を確認してください：

### パート A: エンタープライズアプリケーション
- [ ] クリーンアーキテクチャが正しく実装されている
- [ ] マルチテナント機能が動作する
- [ ] 認証・認可が正しく機能する
- [ ] テストカバレッジが 80% 以上
- [ ] Docker/Kubernetes で起動できる
- [ ] メトリクスとログが収集できる
- [ ] API ドキュメントが自動生成されている
- [ ] CI/CD パイプラインが設定されている

### パート B: リファクタリングとマイクロサービス
- [ ] レガシーコードがデザインパターンで改善されている
- [ ] SOLID 原則が適用されている
- [ ] マイクロサービスが独立して動作する
- [ ] サービス間通信が正しく機能する
- [ ] 各サービスにテストが存在する
- [ ] API Gateway が正しくルーティングする

### パート C: パフォーマンスと監視
- [ ] データベースクエリが最適化されている
- [ ] キャッシング戦略が実装されている
- [ ] 負荷テストでボトルネックを特定できた
- [ ] Prometheus メトリクスが収集されている
- [ ] 構造化ログが出力されている
- [ ] 分散トレーシングが機能する
- [ ] Grafana ダッシュボードが表示できる
- [ ] アラートルールが設定されている

## 評価基準

### Agent モードの活用度（30点）
- プロンプトの明確さと詳細度（10点）
- Agent への指示の段階的な洗練（10点）
- Agent の提案に対する適切なフィードバック（10点）

### アーキテクチャ設計（25点）
- レイヤー分離の適切性（8点）
- デザインパターンの適用（8点）
- SOLID 原則の遵守（9点）

### コード品質（25点）
- テストカバレッジと品質（10点）
- 静的解析の結果（5点）
- セキュリティベストプラクティス（10点）

### 運用性（20点）
- 監視とログの充実度（8点）
- ドキュメントの完全性（7点）
- CI/CD パイプラインの実装（5点）

## ヒント

### Agent モードの効果的な活用
- **段階的な要件提示**: 一度にすべてを要求せず、コアから段階的に拡張
- **フィードバックループ**: Agent の出力を確認し、改善点を具体的に指示
- **コンテキストの活用**: @workspace を活用して既存コードとの整合性を保つ
- **反復的改善**: 最初の実装をベースに、繰り返し改善を依頼

### エンタープライズ開発のポイント
- **セキュリティファースト**: 最初からセキュリティを組み込む
- **テスタビリティ**: DI や抽象化でテストしやすい設計
- **観測性**: ログ、メトリクス、トレースを最初から組み込む
- **ドキュメント**: コードと並行してドキュメントを整備

### パフォーマンス最適化
- **計測してから最適化**: プロファイリングでボトルネックを特定
- **キャッシュ戦略**: キャッシュの粒度と無効化戦略を慎重に設計
- **非同期処理**: 重い処理は非同期で実行
- **データベース**: インデックス、クエリ最適化、コネクションプーリング

### マイクロサービス設計
- **ドメイン駆動設計**: ビジネスドメインでサービスを分割
- **独立性**: 各サービスが独立してデプロイ・スケール可能
- **障害分離**: サーキットブレーカーで障害の伝播を防ぐ
- **データ整合性**: Saga パターンで分散トランザクションを管理

## 拡張アイデア

### レベル1（上級）
- [ ] イベントソーシング・CQRS パターンの実装
- [ ] サーバーレスアーキテクチャへの移行（AWS Lambda/Azure Functions）
- [ ] GraphQL サブスクリプションの実装
- [ ] フルテキスト検索（Elasticsearch）の統合

### レベル2（エキスパート）
- [ ] マルチリージョン展開の設計
- [ ] データセンター間レプリケーション
- [ ] カオスエンジニアリングの実装（Chaos Monkey）
- [ ] ゼロダウンタイムデプロイメント戦略
- [ ] A/B テストフレームワーク
- [ ] 機械学習モデルの統合（推薦システム、異常検知）

### レベル3（マスター）
- [ ] 完全なオブザーバビリティスタック（Observability Stack）の構築
- [ ] GitOps による宣言的インフラ管理（ArgoCD）
- [ ] サービスメッシュの導入（Istio/Linkerd）
- [ ] マルチクラウド戦略の実装
- [ ] コンプライアンス自動化（GDPR、SOC2）
- [ ] FinOps - クラウドコスト最適化の自動化

## 参考資料

### アーキテクチャとデザインパターン
- [Clean Architecture - Robert C. Martin](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html)
- [Domain-Driven Design](https://martinfowler.com/bliki/DomainDrivenDesign.html)
- [Microservices Patterns - Chris Richardson](https://microservices.io/patterns/)
- [12 Factor App](https://12factor.net/)

### セキュリティ
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [OWASP API Security Top 10](https://owasp.org/www-project-api-security/)
- [OAuth 2.0 Security Best Practices](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics)

### パフォーマンスと運用
- [Site Reliability Engineering - Google](https://sre.google/books/)
- [Database Reliability Engineering](https://www.oreilly.com/library/view/database-reliability-engineering/9781491925935/)
- [Prometheus Best Practices](https://prometheus.io/docs/practices/)
- [OpenTelemetry Documentation](https://opentelemetry.io/docs/)

### Kubernetes とクラウドネイティブ
- [Kubernetes Patterns](https://www.redhat.com/en/resources/oreilly-kubernetes-patterns-cloud-native-apps)
- [Kubernetes Best Practices](https://kubernetes.io/docs/concepts/configuration/overview/)
- [CNCF Cloud Native Landscape](https://landscape.cncf.io/)

### テストとCI/CD
- [Test Pyramid - Martin Fowler](https://martinfowler.com/articles/practical-test-pyramid.html)
- [Continuous Delivery](https://continuousdelivery.com/)
- [GitHub Actions Documentation](https://docs.github.com/en/actions)

### 参考リポジトリ
- [FastAPI Best Practices](https://github.com/zhanymkanov/fastapi-best-practices)
- [Awesome Microservices](https://github.com/mfornos/awesome-microservices)
- [Awesome SRE](https://github.com/dastergon/awesome-sre)

## トラブルシューティング

### Agent が要件を理解しない

**原因**: プロンプトが曖昧または複雑すぎる

**解決策**:
1. 要件を小さな単位に分割
2. 具体的な例を提示
3. 既存のコードパターンを参照させる
4. 段階的に複雑さを追加

### 生成されたコードの品質が低い

**原因**: コンテキスト不足、要件の不明確さ

**解決策**:
1. @workspace でプロジェクト全体のコンテキストを提供
2. コーディング規約を明示
3. 既存のコードスタイルを参照
4. レビューと改善を繰り返す

### テストが失敗する

**原因**: 環境設定、依存関係の問題

**解決策**:
```bash
# 仮想環境のクリーンアップ
rm -rf venv/
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 依存関係の再インストール
pip install --upgrade pip
pip install -r requirements.txt
pip install -r requirements-dev.txt

# データベースのリセット
alembic downgrade base
alembic upgrade head

# キャッシュのクリア
pytest --cache-clear
```

### Docker ビルドが失敗する

**原因**: マルチステージビルドの設定ミス

**解決策**:
```bash
# ビルドログを詳細表示
docker build --progress=plain --no-cache -t myapp .

# 特定のステージまでビルド
docker build --target builder -t myapp-builder .

# イメージレイヤーの確認
docker history myapp
```

### Kubernetes デプロイメントが失敗する

**原因**: リソース不足、設定ミス

**解決策**:
```bash
# Pod のステータス確認
kubectl get pods -n myapp
kubectl describe pod <pod-name> -n myapp

# ログ確認
kubectl logs <pod-name> -n myapp --previous

# イベント確認
kubectl get events -n myapp --sort-by='.lastTimestamp'

# リソース使用状況確認
kubectl top pods -n myapp
kubectl top nodes
```

### パフォーマンス問題

**原因**: クエリ非効率、キャッシュ未使用

**解決策**:
```python
# データベースクエリのプロファイリング
import logging
logging.basicConfig()
logging.getLogger('sqlalchemy.engine').setLevel(logging.INFO)

# スロークエリの特定
# PostgreSQL
SELECT query, calls, total_time, mean_time 
FROM pg_stat_statements 
ORDER BY mean_time DESC 
LIMIT 10;

# パフォーマンステスト
locust -f locustfile.py --host=http://localhost:8000
```

## 次のステップ

この演習を完了したら、以下のステップに進むことをお勧めします：

1. **本番環境への適用**
   - 実際のプロジェクトで Agent モードを活用
   - チームでのベストプラクティスを確立

2. **継続的な学習**
   - 最新のアーキテクチャパターンを学習
   - クラウドネイティブ技術の習得
   - SRE プラクティスの実践

3. **コミュニティへの貢献**
   - オープンソースプロジェクトへの貢献
   - ブログやカンファレンスでの知見共有
   - メンタリングとナレッジシェア

4. **専門性の深化**
   - 特定領域（セキュリティ、パフォーマンス、アーキテクチャ）の専門化
   - 認定資格の取得（AWS/Azure/GCP、Kubernetes）
   - エンタープライズプロジェクトのリード

## 参考資料

- 解答例: `../../solutions/09_advanced_agent_mode/`
