import pytest

from calculator_scripts import CALCULATORS
from calculator_scripts.geometry.degrees_to_pitch_converter import (
    calculate_degrees_to_pitch,
)


def test_degrees_to_pitch_calculates_pitch_and_registers_calculator():
    result = calculate_degrees_to_pitch({"theta": 45}, {})

    assert result["results"]["theta_rad"] == pytest.approx(0.7853981634)
    assert result["results"]["s"] == pytest.approx(1)
    assert result["results"]["p"] == pytest.approx(12)
    assert "Degrees to Pitch Converter" in CALCULATORS


@pytest.mark.parametrize("theta", [-90, 90])
def test_degrees_to_pitch_rejects_vertical_angles(theta):
    with pytest.raises(ValueError, match="strictly between"):
        calculate_degrees_to_pitch({"theta": theta}, {})
