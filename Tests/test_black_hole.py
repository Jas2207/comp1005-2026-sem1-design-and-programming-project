
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
from black_hole import BlackHole


def test_mass_stored(black_hole):
    assert black_hole.mass == 5.0


def test_pull_strength_stored(black_hole):
    assert black_hole.pull_strength == 3.0


def test_is_active_when_mass_positive(black_hole):
    # black hole should be active when it has mass
    assert black_hole.is_active == True


def test_inactive_when_mass_zero():
    # black hole should be inactive when mass is zero
    bh = BlackHole(0.0, 3.0)
    assert bh.is_active == False


def test_invalid_mass_defaults():
    bh = BlackHole(-5.0, 3.0)
    assert bh.mass == 1.0


def test_invalid_pull_defaults():
    bh = BlackHole(5.0, -1.0)
    assert bh.pull_strength == 1.0


def test_grow_increases_mass(black_hole):
    black_hole.grow(2.0)
    assert black_hole.mass == 7.0


def test_grow_negative_does_nothing(black_hole):
    # negative grow should not change mass
    black_hole.grow(-1.0)
    assert black_hole.mass == 5.0


def test_crush_rating_correct(black_hole):
    # crush rating should be mass times pull strength
    assert black_hole.crush_rating() == 15.0


def test_crush_rating_rounded():
    bh = BlackHole(3.0, 1.5)
    assert bh.crush_rating() == round(bh.crush_rating(), 2)


def test_str_contains_active(black_hole):
    assert "ACTIVE" in str(black_hole)


def test_str_contains_inactive():
    bh = BlackHole(0.0, 3.0)
    assert "INACTIVE" in str(bh)