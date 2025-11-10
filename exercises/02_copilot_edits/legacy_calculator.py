# 計算機のレガシーコード

def add(a, b):
    result = a + b
    return result


def subtract(a, b):
    result = a - b
    return result


def multiply(a, b):
    result = a * b
    return result


def divide(a, b):
    result = a / b
    return result


def Power(base, exponent):
    result = base ** exponent
    return result


def SquareRoot(number):
    result = number ** 0.5
    return result


def Percentage(number, percent):
    result = number * percent / 100
    return result


def calculate_circle_area(radius):
    pi = 3.14159
    area = pi * radius * radius
    return area


def calculate_circle_circumference(radius):
    pi = 3.14159
    circumference = 2 * pi * radius
    return circumference


def calculate_rectangle_area(width, height):
    area = width * height
    return area


def calculate_rectangle_perimeter(width, height):
    perimeter = 2 * width + 2 * height
    return perimeter


if __name__ == "__main__":
    print("加算: 10 + 5 =", add(10, 5))
    print("減算: 10 - 5 =", subtract(10, 5))
    print("乗算: 10 * 5 =", multiply(10, 5))
    print("除算: 10 / 5 =", divide(10, 5))
    print("累乗: 2 ** 3 =", Power(2, 3))
    print("平方根: √16 =", SquareRoot(16))
    print("パーセント: 200の15% =", Percentage(200, 15))
    print("円の面積 (半径5):", calculate_circle_area(5))
    print("円の円周 (半径5):", calculate_circle_circumference(5))
    print("長方形の面積 (幅4, 高さ6):", calculate_rectangle_area(4, 6))
    print("長方形の周囲 (幅4, 高さ6):", calculate_rectangle_perimeter(4, 6))
