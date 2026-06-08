
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
from jaw_slime import JawSlime


def test_initial_power_is_six():
    # jaw slime should start with power 6.0
    j = JawSlime("Test", 1.0, 2.0, 1.0, True)
    assert j.power == 6.0


def test_bite_strength_stored(jaw_slime):
    assert jaw_slime.bite_strength == 8.0


def test_jaw_size_stored(jaw_slime):
    assert jaw_slime.jaw_size == 4.0


def test_is_aggressive_stored(jaw_slime):
    assert jaw_slime.is_aggressive == True


def test_invalid_bite_strength_defaults():
    j = JawSlime("Test", 1.0, -5.0, 1.0, True)
    assert j.bite_strength == 1.0


def test_invalid_jaw_size_defaults():
    j = JawSlime("Test", 1.0, 2.0, -1.0, True)
    assert j.jaw_size == 1.0


def test_invalid_is_aggressive_defaults():
    j = JawSlime("Test", 1.0, 2.0, 1.0, "yes")
    assert j.is_aggressive == False


def test_describe_contains_name(jaw_slime):
    assert "Chomper" in jaw_slime.describe()


def test_describe_aggressive(jaw_slime):
    assert "aggressive" in jaw_slime.describe()


def test_describe_calm():
    j = JawSlime("Calmly", 1.0, 2.0, 1.0, False)
    assert "calm" in j.describe()


def test_numeric_attributes_length(jaw_slime):
    # should return size, bite_strength and jaw_size
    assert len(jaw_slime._get_numeric_attributes()) == 3


def test_boolean_doubles_power():
    # aggressive true should double power vs false
    j_true = JawSlime("A", 0.001, 0.001, 0.001, True)
    j_false = JawSlime("A", 0.001, 0.001, 0.001, False)
    j_true.calculate_power()
    j_false.calculate_power()
    assert j_true.power > j_false.power