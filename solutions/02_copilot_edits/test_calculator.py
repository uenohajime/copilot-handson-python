"""
リファクタリングされた計算機モジュールのテスト

pytest を使用した包括的なユニットテストを提供します。
正常系と異常系の両方をテストします。
"""

import pytest
import math
from refactored_code import (
    add, subtract, multiply, divide, power, square_root,
    percentage, calculate_circle_area, calculate_circle_circumference,
    calculate_rectangle_area, calculate_rectangle_perimeter, PI
)


class TestBasicOperations:
    """基本的な算術演算のテスト"""
    
    def test_add_positive_numbers(self):
        """正の数の加算"""
        assert add(5, 3) == 8
        assert add(10, 20) == 30
    
    def test_add_negative_numbers(self):
        """負の数の加算"""
        assert add(-5, -3) == -8
        assert add(-10, 5) == -5
    
    def test_add_floats(self):
        """浮動小数点数の加算"""
        assert add(2.5, 1.5) == 4.0
        assert add(0.1, 0.2) == pytest.approx(0.3)
    
    def test_subtract_positive_numbers(self):
        """正の数の減算"""
        assert subtract(10, 3) == 7
        assert subtract(20, 5) == 15
    
    def test_subtract_negative_numbers(self):
        """負の数の減算"""
        assert subtract(-5, -3) == -2
        assert subtract(5, -3) == 8
    
    def test_multiply_positive_numbers(self):
        """正の数の乗算"""
        assert multiply(4, 5) == 20
        assert multiply(3, 7) == 21
    
    def test_multiply_by_zero(self):
        """ゼロとの乗算"""
        assert multiply(5, 0) == 0
        assert multiply(0, 10) == 0
    
    def test_multiply_negative_numbers(self):
        """負の数の乗算"""
        assert multiply(-4, 5) == -20
        assert multiply(-3, -7) == 21
    
    def test_divide_positive_numbers(self):
        """正の数の除算"""
        assert divide(10, 2) == 5.0
        assert divide(15, 3) == 5.0
    
    def test_divide_with_remainder(self):
        """余りのある除算"""
        assert divide(10, 3) == pytest.approx(3.333333, rel=1e-5)
    
    def test_divide_by_zero(self):
        """ゼロ除算のエラー"""
        with pytest.raises(ValueError, match="ゼロで割ることはできません"):
            divide(10, 0)
    
    def test_divide_negative_numbers(self):
        """負の数の除算"""
        assert divide(-10, 2) == -5.0
        assert divide(10, -2) == -5.0


class TestAdvancedOperations:
    """高度な算術演算のテスト"""
    
    def test_power_positive_exponent(self):
        """正の指数のべき乗"""
        assert power(2, 3) == 8
        assert power(5, 2) == 25
    
    def test_power_zero_exponent(self):
        """指数がゼロのべき乗"""
        assert power(10, 0) == 1
        assert power(0, 0) == 1
    
    def test_power_negative_exponent(self):
        """負の指数のべき乗"""
        assert power(2, -1) == 0.5
        assert power(10, -2) == 0.01
    
    def test_power_fractional_exponent(self):
        """小数の指数のべき乗（平方根など）"""
        assert power(4, 0.5) == 2.0
        assert power(27, 1/3) == pytest.approx(3.0, rel=1e-5)
    
    def test_square_root_positive_number(self):
        """正の数の平方根"""
        assert square_root(16) == 4.0
        assert square_root(25) == 5.0
        assert square_root(2) == pytest.approx(math.sqrt(2))
    
    def test_square_root_zero(self):
        """ゼロの平方根"""
        assert square_root(0) == 0.0
    
    def test_square_root_negative_number(self):
        """負の数の平方根（エラー）"""
        with pytest.raises(ValueError, match="負の数の平方根は計算できません"):
            square_root(-1)
    
    def test_percentage_basic(self):
        """基本的なパーセンテージ計算"""
        assert percentage(200, 15) == 30.0
        assert percentage(100, 50) == 50.0
    
    def test_percentage_over_hundred(self):
        """100%を超えるパーセンテージ"""
        assert percentage(100, 150) == 150.0
    
    def test_percentage_fractional(self):
        """小数のパーセンテージ"""
        assert percentage(200, 12.5) == 25.0


class TestCircleCalculations:
    """円の計算のテスト"""
    
    def test_circle_area_positive_radius(self):
        """正の半径の円の面積"""
        assert calculate_circle_area(5) == pytest.approx(PI * 25, rel=1e-5)
        assert calculate_circle_area(10) == pytest.approx(PI * 100, rel=1e-5)
    
    def test_circle_area_zero_radius(self):
        """半径ゼロの円の面積"""
        assert calculate_circle_area(0) == 0
    
    def test_circle_area_negative_radius(self):
        """負の半径（エラー）"""
        with pytest.raises(ValueError, match="半径は正の数である必要があります"):
            calculate_circle_area(-5)
    
    def test_circle_circumference_positive_radius(self):
        """正の半径の円の円周"""
        assert calculate_circle_circumference(5) == pytest.approx(2 * PI * 5, rel=1e-5)
        assert calculate_circle_circumference(10) == pytest.approx(2 * PI * 10, rel=1e-5)
    
    def test_circle_circumference_zero_radius(self):
        """半径ゼロの円の円周"""
        assert calculate_circle_circumference(0) == 0
    
    def test_circle_circumference_negative_radius(self):
        """負の半径（エラー）"""
        with pytest.raises(ValueError, match="半径は正の数である必要があります"):
            calculate_circle_circumference(-5)


class TestRectangleCalculations:
    """長方形の計算のテスト"""
    
    def test_rectangle_area_positive_dimensions(self):
        """正の寸法の長方形の面積"""
        assert calculate_rectangle_area(4, 6) == 24
        assert calculate_rectangle_area(5, 5) == 25
    
    def test_rectangle_area_zero_dimension(self):
        """寸法がゼロの長方形の面積"""
        assert calculate_rectangle_area(0, 5) == 0
        assert calculate_rectangle_area(5, 0) == 0
    
    def test_rectangle_area_negative_dimension(self):
        """負の寸法（エラー）"""
        with pytest.raises(ValueError, match="幅と高さは正の数である必要があります"):
            calculate_rectangle_area(-4, 6)
        with pytest.raises(ValueError, match="幅と高さは正の数である必要があります"):
            calculate_rectangle_area(4, -6)
    
    def test_rectangle_perimeter_positive_dimensions(self):
        """正の寸法の長方形の周囲"""
        assert calculate_rectangle_perimeter(4, 6) == 20
        assert calculate_rectangle_perimeter(5, 5) == 20
    
    def test_rectangle_perimeter_zero_dimension(self):
        """寸法がゼロの長方形の周囲"""
        assert calculate_rectangle_perimeter(0, 5) == 10
        assert calculate_rectangle_perimeter(5, 0) == 10
    
    def test_rectangle_perimeter_negative_dimension(self):
        """負の寸法（エラー）"""
        with pytest.raises(ValueError, match="幅と高さは正の数である必要があります"):
            calculate_rectangle_perimeter(-4, 6)
        with pytest.raises(ValueError, match="幅と高さは正の数である必要があります"):
            calculate_rectangle_perimeter(4, -6)


class TestEdgeCases:
    """エッジケースのテスト"""
    
    def test_large_numbers(self):
        """非常に大きい数値の計算"""
        large_num = 10**10
        assert add(large_num, large_num) == 2 * large_num
        assert multiply(large_num, 2) == 2 * large_num
    
    def test_very_small_numbers(self):
        """非常に小さい数値の計算"""
        small_num = 10**-10
        assert add(small_num, small_num) == pytest.approx(2 * small_num)
    
    def test_floating_point_precision(self):
        """浮動小数点数の精度"""
        # 浮動小数点数の精度問題をテスト
        result = add(0.1, 0.2)
        assert result == pytest.approx(0.3, rel=1e-9)


if __name__ == "__main__":
    # pytest を実行
    pytest.main([__file__, "-v", "--tb=short"])
