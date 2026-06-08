

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
from void_slime import VoidSlime
from black_hole import BlackHole


def test_initial_power_is_seven():
    # void slime should start with power 7.0
    bh = BlackHole(5.0, 3.0)
    v = VoidSlime("Test", 1.0, 2.0, True, bh)
    assert v.power == 7.0


def test_void_energy_stored(void_slime):
    assert void_slime.void_energy == 2.5


def test_is_consuming_stored(void_slime):
    assert void_slime.is_consuming == True


def test_black_hole_stored(void_slime):
    # check the black hole is attached to the void slime
    assert void_slime.black_hole is not None


def test_invalid_void_energy_defaults():
    bh = BlackHole(5.0, 3.0)
    v = VoidSlime("Test", 1.0, -5.0, True, bh)
    assert v.void_energy == 1.0


def test_invalid_is_consuming_defaults():
    bh = BlackHole(5.0, 3.0)
    v = VoidSlime("Test", 1.0, 2.0, "yes", bh)
    assert v.is_consuming == False


def test_feed_black_hole_when_consuming(void_slime):
    # feeding should increase black hole mass
    initial_mass = void_slime.black_hole.mass
    void_slime.feed_black_hole()
    assert void_slime.black_hole.mass == initial_mass + void_slime.void_energy


def test_feed_black_hole_returns_energy(void_slime):
    result = void_slime.feed_black_hole()
    assert result == 2.5


def test_feed_black_hole_when_dormant():
    # dormant void slime should not feed black hole
    bh = BlackHole(5.0, 3.0)
    v = VoidSlime("Test", 1.0, 2.0, False, bh)
    result = v.feed_black_hole()
    assert result == 0.0


def test_total_power_includes_crush(void_slime):
    # total power should be more than just slime power
    void_slime.calculate_power()
    assert void_slime.total_power() > void_slime.power


def test_describe_contains_name(void_slime):
    assert "Voidus" in void_slime.describe()


def test_describe_consuming(void_slime):
    assert "consuming" in void_slime.describe()


def test_describe_dormant():
    bh = BlackHole(5.0, 3.0)
    v = VoidSlime("Test", 1.0, 2.0, False, bh)
    assert "dormant" in v.describe()