from calculator.operations import add, subtract, multiply, divide

def test_add_positive_numbers():
    assert add(5, 3) == 8

def test_add_negative_numbers():
    assert add(-5, -3) == -8

def test_add_positive_and_negative_numbers():
    assert add(5, -3) == 2

def test_add_zero():
    assert add(5, 0) == 5
    assert add(0, 5) == 5
    assert add(0, 0) == 0

def test_add_decimal_numbers():
    assert add(5.5, 2.3) == 7.8
    assert add(5.5, -2.3) == 3.2

def test_subtract_positive_numbers():
    assert subtract(8, 3) == 5

def test_subtract_negative_numbers():
    assert subtract(-8, -3) == -5

def test_subtract_positive_and_negative_numbers():
    assert subtract(8, -3) == 11

def test_subtract_from_zero():
    assert subtract(0, 5) == -5

def test_multiply_positive_numbers():
    assert multiply(4, 5) == 20

def test_multiply_negative_numbers():
    assert multiply(-4, -5) == 20

def test_multiply_positive_and_negative_numbers():
    assert multiply(4, -5) == -20

def test_multiply_by_zero():
    assert multiply(10, 0) == 0

def test_multiply_decimal_numbers():
    assert multiply(3.5, 2) == 7.0

def test_divide_positive_numbers():
    assert divide(10, 2) == 5

def test_divide_negative_numbers():
    assert divide(-10, -2) == 5

def test_divide_by_negative_number():
    assert divide(10, -2) == -5

def test_divide_decimal_numbers():
    assert divide(5, 2) == 2.5

def test_divide_by_zero_raises_error():
    import pytest
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)
