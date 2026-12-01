
import pytest

from main import convert_temperature, validate_temperature


def test_celsius_to_fahrenheit():
    result = convert_temperature(0, "C")
    assert result["Fahrenheit"] == 32.0


def test_celsius_to_kelvin():
    result = convert_temperature(0, "C")
    assert result["Kelvin"] == 273.15


def test_fahrenheit_to_celsius():
    result = convert_temperature(32, "F")
    assert result["Celsius"] == 0.0


def test_kelvin_to_celsius():
    result = convert_temperature(273.15, "K")
    assert result["Celsius"] == 0.0


def test_kelvin_to_fahrenheit():
    result = convert_temperature(300, "K")
    assert result["Fahrenheit"] == 80.33


def test_invalid_unit():
    with pytest.raises(ValueError):
        convert_temperature(100, "X")


def test_below_absolute_zero_celsius():
    with pytest.raises(ValueError):
        convert_temperature(-300, "C")


def test_below_absolute_zero_fahrenheit():
    with pytest.raises(ValueError):
        convert_temperature(-500, "F")


def test_below_absolute_zero_kelvin():
    with pytest.raises(ValueError):
        convert_temperature(-1, "K")
