import pytest
from hypothesis import given, settings, strategies as st
from hypothesis import HealthCheck


def square(x):
    """Функция, возвращающая квадрат числа"""
    return x**2


@given(
    x1=st.floats(min_value=0, max_value=1e150, allow_infinity=False),
    x2=st.floats(min_value=0, max_value=1e150, allow_infinity=False),
)
@settings(max_examples=100, deadline=None, suppress_health_check=[HealthCheck.too_slow])
def test_square_monotonicity(x1, x2):
    """
    Проверка, что функция f(x) = x^2 монотонно возрастает при x ≥ 0.
    """
    # Проверка, что x1 < x2
    x1, x2 = sorted([x1, x2])

    # Проверка условия монотонного возрастания
    assert square(x1) <= square(
        x2
    ), f"Функция не монотонна: {x1}² = {square(x1)}, {x2}² = {square(x2)}"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
