"""Tests for the Slime base class via JawSlime."""

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
from jaw_slime import JawSlime


def test_id_is_string(jaw_slime):
    assert isinstance(jaw_slime.slime_id, str)


def test_name_stored(jaw_slime):
    assert jaw_slime.name == "Chomper"


def test_size_stored(jaw_slime):
    assert jaw_slime.size == 3.5


def test_volatility_in_range(jaw_slime):
    assert 0 <= jaw_slime.volatility <= 10


def test_power_is_float(jaw_slime):
    assert isinstance(jaw_slime.power, float)


def test_invalid_name_defaults(jaw_slime):
    jaw_slime.name = 123
    assert jaw_slime.name == "Unknown"


def test_invalid_size_defaults(jaw_slime):
    jaw_slime.size = -5
    assert jaw_slime.size == 1.0


def test_calculate_power_returns_float(jaw_slime):
    result = jaw_slime.calculate_power()
    assert isinstance(result, float)


def test_calculate_power_rounded(jaw_slime):
    jaw_slime.calculate_power()
    assert jaw_slime.power == round(jaw_slime.power, 2)


def test_power_changes_after_calculation(jaw_slime):
    old_power = jaw_slime.power
    jaw_slime.calculate_power()
    assert jaw_slime.power != old_power


def test_str_contains_name(jaw_slime):
    assert "Chomper" in str(jaw_slime)


def test_str_contains_id(jaw_slime):
    assert jaw_slime.slime_id in str(jaw_slime)