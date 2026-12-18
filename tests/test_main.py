from src.main import calculate_average, calculate_sum


def test_calculate_average():
    assert calculate_average([10, 20, 30]) == 20


def test_calculate_sum():
    assert calculate_sum([10, 20, 30]) == 60