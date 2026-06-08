"""Shared fixtures for the Slimepocalypse test suite."""

import pytest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))


@pytest.fixture
def jaw_slime():
    from jaw_slime import JawSlime
    return JawSlime("Chomper", 3.5, 8.0, 4.0, True)


@pytest.fixture
def black_hole():
    from black_hole import BlackHole
    return BlackHole(5.0, 3.0)


@pytest.fixture
def void_slime():
    from black_hole import BlackHole
    from void_slime import VoidSlime
    bh = BlackHole(5.0, 3.0)
    return VoidSlime("Voidus", 4.0, 2.5, True, bh)


@pytest.fixture
def laboratory():
    from laboratory import Laboratory
    return Laboratory("Test Lab")