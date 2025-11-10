"""
リファクタリングされた計算機モジュール

このモジュールは、クリーンで保守性の高い計算機機能を提供します。
PEP 8 スタイルガイドに準拠し、適切なエラーハンドリングと
ドキュメント文字列を含みます。
"""

import math
from typing import Union

# 定数
PI = math.pi


def add(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """
    2つの数値を加算します。
    
    Args:
        a: 第1の数値
        b: 第2の数値
    
    Returns:
        2つの数値の合計
    
    Examples:
        >>> add(5, 3)
        8
        >>> add(2.5, 1.5)
        4.0
    """
    return a + b


def subtract(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """
    2つの数値を減算します。
    
    Args:
        a: 被減数
        b: 減数
    
    Returns:
        a から b を引いた結果
    
    Examples:
        >>> subtract(10, 3)
        7
    """
    return a - b


def multiply(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """
    2つの数値を乗算します。
    
    Args:
        a: 第1の数値
        b: 第2の数値
    
    Returns:
        2つの数値の積
    
    Examples:
        >>> multiply(4, 5)
        20
    """
    return a * b


def divide(a: Union[int, float], b: Union[int, float]) -> float:
    """
    2つの数値を除算します。
    
    Args:
        a: 被除数
        b: 除数
    
    Returns:
        a を b で割った結果
    
    Raises:
        ValueError: b が 0 の場合
        TypeError: 引数が数値でない場合
    
    Examples:
        >>> divide(10, 2)
        5.0
        >>> divide(10, 0)
        Traceback (most recent call last):
        ...
        ValueError: ゼロで割ることはできません
    """
    try:
        if b == 0:
            raise ValueError("ゼロで割ることはできません")
        return a / b
    except TypeError as e:
        raise TypeError(f"引数は数値である必要があります: {e}")


def power(base: Union[int, float], exponent: Union[int, float]) -> Union[int, float]:
    """
    べき乗を計算します。
    
    Args:
        base: 底
        exponent: 指数
    
    Returns:
        base の exponent 乗
    
    Examples:
        >>> power(2, 3)
        8
        >>> power(4, 0.5)
        2.0
    """
    try:
        return base ** exponent
    except (ValueError, OverflowError) as e:
        raise ValueError(f"べき乗の計算中にエラーが発生しました: {e}")


def square_root(number: Union[int, float]) -> float:
    """
    平方根を計算します。
    
    Args:
        number: 平方根を求める数値
    
    Returns:
        number の平方根
    
    Raises:
        ValueError: number が負の数の場合
    
    Examples:
        >>> square_root(16)
        4.0
        >>> square_root(-1)
        Traceback (most recent call last):
        ...
        ValueError: 負の数の平方根は計算できません
    """
    if number < 0:
        raise ValueError("負の数の平方根は計算できません")
    return math.sqrt(number)


def percentage(number: Union[int, float], percent: Union[int, float]) -> float:
    """
    パーセンテージを計算します。
    
    Args:
        number: 基準となる数値
        percent: パーセンテージ
    
    Returns:
        number の percent パーセント
    
    Examples:
        >>> percentage(200, 15)
        30.0
    """
    return number * percent / 100


def calculate_circle_area(radius: Union[int, float]) -> float:
    """
    円の面積を計算します。
    
    Args:
        radius: 円の半径
    
    Returns:
        円の面積
    
    Raises:
        ValueError: radius が負の数の場合
    
    Examples:
        >>> round(calculate_circle_area(5), 2)
        78.54
    """
    if radius < 0:
        raise ValueError("半径は正の数である必要があります")
    return PI * radius * radius


def calculate_circle_circumference(radius: Union[int, float]) -> float:
    """
    円の円周を計算します。
    
    Args:
        radius: 円の半径
    
    Returns:
        円の円周
    
    Raises:
        ValueError: radius が負の数の場合
    
    Examples:
        >>> round(calculate_circle_circumference(5), 2)
        31.42
    """
    if radius < 0:
        raise ValueError("半径は正の数である必要があります")
    return 2 * PI * radius


def calculate_rectangle_area(width: Union[int, float], height: Union[int, float]) -> Union[int, float]:
    """
    長方形の面積を計算します。
    
    Args:
        width: 長方形の幅
        height: 長方形の高さ
    
    Returns:
        長方形の面積
    
    Raises:
        ValueError: width または height が負の数の場合
    
    Examples:
        >>> calculate_rectangle_area(4, 6)
        24
    """
    if width < 0 or height < 0:
        raise ValueError("幅と高さは正の数である必要があります")
    return width * height


def calculate_rectangle_perimeter(width: Union[int, float], height: Union[int, float]) -> Union[int, float]:
    """
    長方形の周囲を計算します。
    
    Args:
        width: 長方形の幅
        height: 長方形の高さ
    
    Returns:
        長方形の周囲
    
    Raises:
        ValueError: width または height が負の数の場合
    
    Examples:
        >>> calculate_rectangle_perimeter(4, 6)
        20
    """
    if width < 0 or height < 0:
        raise ValueError("幅と高さは正の数である必要があります")
    return 2 * (width + height)


if __name__ == "__main__":
    print("=== リファクタリングされた計算機 ===\n")
    
    try:
        print("基本的な演算:")
        print(f"加算: 10 + 5 = {add(10, 5)}")
        print(f"減算: 10 - 5 = {subtract(10, 5)}")
        print(f"乗算: 10 * 5 = {multiply(10, 5)}")
        print(f"除算: 10 / 5 = {divide(10, 5)}")
        
        print("\n高度な演算:")
        print(f"累乗: 2 ** 3 = {power(2, 3)}")
        print(f"平方根: √16 = {square_root(16)}")
        print(f"パーセント: 200の15% = {percentage(200, 15)}")
        
        print("\n図形の計算:")
        radius = 5
        print(f"円の面積 (半径{radius}): {calculate_circle_area(radius):.2f}")
        print(f"円の円周 (半径{radius}): {calculate_circle_circumference(radius):.2f}")
        
        width, height = 4, 6
        print(f"長方形の面積 (幅{width}, 高さ{height}): {calculate_rectangle_area(width, height)}")
        print(f"長方形の周囲 (幅{width}, 高さ{height}): {calculate_rectangle_perimeter(width, height)}")
        
        print("\nエラーハンドリングのテスト:")
        try:
            divide(10, 0)
        except ValueError as e:
            print(f"✓ ゼロ除算エラーが正しく処理されました: {e}")
        
        try:
            square_root(-1)
        except ValueError as e:
            print(f"✓ 負の平方根エラーが正しく処理されました: {e}")
        
    except Exception as e:
        print(f"予期しないエラー: {e}")
    
    print("\n=== テスト完了 ===")
