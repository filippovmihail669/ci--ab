from calculator import add_numbers, subtract_numbers, multiply_numbers, divide_numbers

def test_addition():
    assert add_numbers(1, 1) == 2

def test_subtraction():
    assert subtract_numbers(5, 3) == 2

def test_multiplication():
    assert multiply_numbers(3, 4) == 12

def test_division():
    assert divide_numbers(10, 2) == 5
