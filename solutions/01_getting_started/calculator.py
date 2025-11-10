"""
四則演算を行う計算機モジュール

このモジュールは、基本的な算術演算を実行する関数を提供します。
"""


def add(a: float, b: float) -> float:
    """
    2つの数値を加算する関数
    
    Args:
        a: 第1の数値
        b: 第2の数値
    
    Returns:
        2つの数値の合計
    """
    return a + b


def subtract(a: float, b: float) -> float:
    """
    2つの数値を減算する関数
    
    Args:
        a: 第1の数値
        b: 第2の数値
    
    Returns:
        a から b を引いた結果
    """
    return a - b


def multiply(a: float, b: float) -> float:
    """
    2つの数値を乗算する関数
    
    Args:
        a: 第1の数値
        b: 第2の数値
    
    Returns:
        2つの数値の積
    """
    return a * b


def divide(a: float, b: float) -> float:
    """
    2つの数値を除算する関数（ゼロ除算のチェック付き）
    
    Args:
        a: 第1の数値（被除数）
        b: 第2の数値（除数）
    
    Returns:
        a を b で割った結果
    
    Raises:
        ValueError: b が 0 の場合
    """
    if b == 0:
        raise ValueError("ゼロで割ることはできません")
    return a / b


# メイン処理：各関数をテストする
if __name__ == "__main__":
    print("=== 計算機テスト ===")
    
    # 加算のテスト
    result_add = add(10, 5)
    print(f"加算: 10 + 5 = {result_add}")
    
    # 減算のテスト
    result_subtract = subtract(10, 5)
    print(f"減算: 10 - 5 = {result_subtract}")
    
    # 乗算のテスト
    result_multiply = multiply(10, 5)
    print(f"乗算: 10 * 5 = {result_multiply}")
    
    # 除算のテスト
    result_divide = divide(10, 5)
    print(f"除算: 10 / 5 = {result_divide}")
    
    # ゼロ除算のテスト
    print("\nゼロ除算のテスト:")
    try:
        divide(10, 0)
    except ValueError as e:
        print(f"エラーが正しく処理されました: {e}")
    
    print("\n=== テスト完了 ===")
