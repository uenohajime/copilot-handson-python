"""
バグのある計算機コード（PR レビューのテスト用）
"""

def divide(a, b):
    """除算を行う（ゼロ除算のチェックなし）"""
    return a / b  # ゼロ除算のチェックなし

def calculate_average(numbers):
    """数値リストの平均を計算する（オフバイワンエラー）"""
    total = 0
    for i in range(len(numbers) + 1):  # オフバイワンエラー
        total += numbers[i]
    return total / len(numbers)

def process_user_data(data):
    """ユーザーデータを処理する（型チェックなし）"""
    # 型チェックなし、エラーハンドリングなし
    return data['name'] + str(data['age'])

# ドキュメント文字列がない
def calculate_tax(amount, rate):
    return amount * rate / 100

# セキュリティ問題: SQL インジェクションの可能性
def get_user(username):
    query = f"SELECT * FROM users WHERE username = '{username}'"
    # データベース実行（例）
    return query
